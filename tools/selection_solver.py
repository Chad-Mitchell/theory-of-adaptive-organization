#!/usr/bin/env python3
"""Sum-product selection on a factored population (beside strategic_design.py).

design_solver.py drops dominated rows. That is right for one designer: a worse
(cost, loss, risk) row cannot win a nonnegative linear score or a risk cap.
It is wrong for a population. An inferior heritable microstate still carries
stationary mass. This module keeps every cell.

A factor is a table on a scope of discrete variables. Each cell is a pair
(cost, neutral_weight). Costs add across factors. Neutral weights multiply.
With selection strength beta the unnormalized weight of a cell is

    mu * exp(-beta * cost).

The architecture label is the variable 'a'. It is not summed out. The marginal
on 'a' is the architecture weight W(a) = sum_{i in a} mu_i exp(-beta J_i),
and the odds are W(B) / W(A).

Two arithmetics:

  * exact, when beta = k * ln 2 for a positive integer k and every cost is an
    integer or a rational. The weight is mu * 2^(-k*cost). That factor is a
    rational precisely when the exponents being added differ by an integer;
    otherwise the call raises, and it never truncates a fraction with int().
    The default exact call is beta = ln 2 (k = 1), passed as "ln2" or
    ("ln2", k).
  * float log-space otherwise. Products add log-weights. Sums and normalized
    costs stay in log-sum-exp, shifted by the largest log-weight, so a large
    cost cannot underflow to a zero partition function.

Variable elimination is exact on the factor graph (any elimination order). The
order used here is min-degree among variables other than those in `keep`, so a
path of pairs stays linear. brute() enumerates the same cells and is the check
on small graphs. Neither path calls design_solver.prune.

Coverage. band(c) is the excess over J*, the smallest t >= 0 with stationary
mass on {J <= J* + t} at least c (default 0.99). Shifting every cost by the
same constant does not change it. It is not a fixed multiple of 1/beta.

Deadline. uniformize() is truncated uniformization of a finite continuous-time
chain. Long horizons are split so the Poisson weight cannot underflow to zero.
The Poisson tail on each piece bounds the L1 error. deadline_law() pushes that
occupation through architecture labels and costs. That is the finite-time
distribution, not the Gibbs stationary weight. It is the right object when the
horizon is shorter than mixing.
"""
from __future__ import annotations

import math
from fractions import Fraction
from itertools import product


def _logaddexp(x, y):
    """Natural log of exp(x) + exp(y), stable when the two logs differ."""
    if x == float("-inf"):
        return y
    if y == float("-inf"):
        return x
    if x > y:
        x, y = y, x
    return y + math.log1p(math.exp(x - y))


class ExactWeight:
    """A weight ``coeff * 2**exp`` with ``coeff`` and ``exp`` rational.

    Adding two such weights is exact when their exponents differ by an integer.
    A non-integer power of two is irrational, and this class raises rather than
    truncating the exponent.
    """

    def __init__(self, coeff, exp=0):
        self.coeff = Fraction(coeff)
        self.exp = Fraction(exp)

    def __repr__(self):
        return f"ExactWeight({self.coeff}, {self.exp})"

    def __mul__(self, other):
        if isinstance(other, ExactWeight):
            return ExactWeight(self.coeff * other.coeff, self.exp + other.exp)
        return ExactWeight(self.coeff * Fraction(other), self.exp)

    def __rmul__(self, other):
        return self.__mul__(other)

    def __add__(self, other):
        if not isinstance(other, ExactWeight):
            other = ExactWeight(other, 0)
        if self.coeff == 0:
            return other
        if other.coeff == 0:
            return self
        if self.exp < other.exp:
            return other + self
        delta = self.exp - other.exp
        if delta.denominator != 1:
            raise ValueError(
                "2^(%s) is irrational; exact mode will not truncate a fractional cost" % delta
            )
        return ExactWeight(self.coeff * (1 << int(delta.numerator)) + other.coeff, other.exp)

    def as_fraction(self):
        """Fold an integer power of two into ``coeff``. Raise if ``exp`` is not an integer."""
        if self.coeff == 0:
            return Fraction(0)
        if self.exp.denominator != 1:
            raise ValueError(
                "2^(%s) is irrational; exact mode will not truncate a fractional cost" % self.exp
            )
        e = self.exp.numerator
        if e >= 0:
            return self.coeff * (1 << e)
        return self.coeff / (1 << -e)

    def log_value(self):
        """Natural log, including a non-integer power of two."""
        if self.coeff <= 0:
            return float("-inf")
        return math.log(float(self.coeff)) + float(self.exp) * math.log(2)


# ---------------------------------------------------------------- factors
class Factor:
    """scope: variable names. cells: assignment tuple -> (cost, neutral weight)."""

    def __init__(self, scope, cells):
        self.scope = tuple(scope)
        if len(set(self.scope)) != len(self.scope):
            raise ValueError(f"repeated variable in scope {self.scope}")
        self.cells = {}
        for key, val in cells.items():
            if not isinstance(key, tuple):
                key = (key,)
            if len(key) != len(self.scope):
                raise ValueError(f"assignment {key} does not match scope {self.scope}")
            if len(val) != 2:
                raise ValueError("a cell is (cost, neutral_weight)")
            cost, mu = val
            self.cells[key] = (cost, mu)


class Poly:
    """Cost -> weight. In log mode the stored value is a natural log-weight."""

    def __init__(self, terms=None, log=False):
        self.log = log
        self.terms = {}
        for c, w in (terms or {}).items():
            self.add(c, w)

    def add(self, cost, weight):
        if self.log:
            if cost in self.terms:
                self.terms[cost] = _logaddexp(self.terms[cost], weight)
            else:
                self.terms[cost] = weight
        else:
            if isinstance(weight, ExactWeight) and weight.coeff == 0:
                return
            if weight == 0:
                return
            if cost in self.terms:
                self.terms[cost] = self.terms[cost] + weight
            else:
                self.terms[cost] = weight

    def copy(self):
        return Poly(self.terms, log=self.log)


def _mode(beta):
    """(exact_k or None, float beta or None). exact_k means beta = exact_k * ln 2."""
    if beta == "ln2":
        return 1, None
    if isinstance(beta, tuple) and len(beta) == 2 and beta[0] == "ln2":
        k = beta[1]
        if type(k) is not int or k <= 0:  # noqa: E721 — bool is an int; reject it
            raise ValueError("('ln2', k) needs a positive integer k")
        return k, None
    try:
        value = float(beta)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"beta must be 'ln2', ('ln2', k), or a float, got {beta!r}") from exc
    if not math.isfinite(value):
        raise ValueError("beta must be finite")
    return None, value


def _as_fraction(x):
    if isinstance(x, Fraction):
        return x
    if isinstance(x, bool) or not isinstance(x, (int, str)):
        if isinstance(x, int):
            return Fraction(x)
        raise TypeError(f"exact weight needs an int, Fraction or fraction string, got {x!r}")
    return Fraction(x)


def _as_cost(cost):
    """Rational cost. Floats keep their exact dyadic value; they are not truncated to int."""
    if isinstance(cost, bool) or cost is None:
        raise TypeError(f"cost must be rational, got {cost!r}")
    if isinstance(cost, int):
        return Fraction(cost)
    if isinstance(cost, Fraction):
        return cost
    if isinstance(cost, str):
        return Fraction(cost)
    if isinstance(cost, float):
        if not math.isfinite(cost):
            raise ValueError(f"cost must be finite, got {cost!r}")
        return Fraction(cost)
    raise TypeError(f"cost must be rational, got {cost!r}")


def _monomial(cost, mu, exact_k, beta):
    if exact_k is not None:
        mu_e = _as_fraction(mu)
        if mu_e < 0:
            raise ValueError("neutral weight must be nonnegative")
        cost_e = _as_cost(cost)
        # mu * 2^(-k * cost). The exponent stays rational; addition raises if it is not integral.
        return Poly({cost_e: ExactWeight(mu_e, -exact_k * cost_e)}, log=False)
    mu_f = float(mu)
    if mu_f < 0 or not math.isfinite(mu_f):
        raise ValueError("neutral weight must be nonnegative and finite")
    if mu_f == 0:
        return Poly({}, log=True)
    return Poly({cost: math.log(mu_f) - beta * float(cost)}, log=True)


def _convolve(p, q):
    if p.log != q.log:
        raise ValueError("mixed exact and float polynomials")
    out = Poly(log=p.log)
    for c1, w1 in p.terms.items():
        for c2, w2 in q.terms.items():
            if p.log:
                out.add(c1 + c2, w1 + w2)
            else:
                out.add(c1 + c2, w1 * w2)
    return out


def _add_poly(p, q):
    out = p.copy()
    for c, w in q.terms.items():
        out.add(c, w)
    return out


def _compile(factors, exact_k, beta):
    compiled = []
    for f in factors:
        cells = {}
        for key, (cost, mu) in f.cells.items():
            cells[key] = _monomial(cost, mu, exact_k, beta)
        compiled.append((f.scope, cells))
    return compiled


def _union_scope(s1, s2):
    return tuple(s1) + tuple(v for v in s2 if v not in s1)


def _merge(scope1, a1, scope2, a2):
    got = dict(zip(scope1, a1))
    for v, x in zip(scope2, a2):
        if v in got and got[v] != x:
            return None
        got[v] = x
    scope = _union_scope(scope1, scope2)
    return scope, tuple(got[v] for v in scope)


def _multiply(f1, f2):
    scope1, cells1 = f1
    scope2, cells2 = f2
    out = {}
    for a1, p1 in cells1.items():
        for a2, p2 in cells2.items():
            merged = _merge(scope1, a1, scope2, a2)
            if merged is None:
                continue
            scope, key = merged
            poly = _convolve(p1, p2)
            if key in out:
                out[key] = _add_poly(out[key], poly)
            else:
                out[key] = poly
    return scope, out


def _sum_out(factor, var):
    scope, cells = factor
    idx = scope.index(var)
    new_scope = scope[:idx] + scope[idx + 1:]
    out = {}
    for assign, poly in cells.items():
        key = assign[:idx] + assign[idx + 1:]
        if key in out:
            out[key] = _add_poly(out[key], poly)
        else:
            out[key] = poly.copy()
    return new_scope, out


def _degree(factors, var):
    nb = set()
    for scope, _ in factors:
        if var in scope:
            nb.update(scope)
    nb.discard(var)
    return len(nb)


def _eliminate(factors, keep):
    keep = tuple(keep)
    alive0 = []
    seen0 = set()
    for scope, _ in factors:
        for v in scope:
            if v not in keep and v not in seen0:
                seen0.add(v)
                alive0.append(v)
    # One variable leaves per pass. The cap is only a guard against a logic error.
    guard_cap = len(alive0) + 2
    guard = 0
    while True:
        alive = []
        seen = set()
        for scope, _ in factors:
            for v in scope:
                if v not in keep and v not in seen:
                    seen.add(v)
                    alive.append(v)
        if not alive:
            break
        guard += 1
        if guard > guard_cap:
            raise RuntimeError("elimination did not shrink")
        var = min(alive, key=lambda v: (_degree(factors, v), str(v)))
        use, rest = [], []
        for f in factors:
            (use if var in f[0] else rest).append(f)
        acc = use[0]
        for f in use[1:]:
            acc = _multiply(acc, f)
        rest.append(_sum_out(acc, var))
        factors = rest
    if not factors:
        raise ValueError("no factors")
    acc = factors[0]
    for f in factors[1:]:
        acc = _multiply(acc, f)
    # Reorder each assignment to the requested keep order. A variable in `keep`
    # that no factor mentions is an error; one that is free would have no cells.
    scope, cells = acc
    missing = [v for v in keep if v not in scope]
    extra = [v for v in scope if v not in keep]
    if missing or extra:
        raise ValueError(f"elimination left scope {scope}, keep is {keep}")
    if scope == keep:
        return cells
    index = [scope.index(v) for v in keep]
    out = {}
    for assign, poly in cells.items():
        out[tuple(assign[i] for i in index)] = poly
    return out


class Result:
    """Marginal on the kept variables. Each cell holds a polynomial in total cost."""

    def __init__(self, cells, log, beta_float):
        self.cells = cells
        self.log = log
        self.beta = beta_float

    def architectures(self):
        return {key[0] for key in self.cells}

    def _poly(self, arch):
        key = (arch,) if not isinstance(arch, tuple) else arch
        try:
            return self.cells[key]
        except KeyError as exc:
            raise KeyError(f"no cell {key}") from exc

    def _logZ(self, poly):
        logs = list(poly.terms.values())
        if not logs:
            return float("-inf")
        z = logs[0]
        for w in logs[1:]:
            z = _logaddexp(z, w)
        return z

    def _polys(self, arch=None):
        if arch is None:
            return list(self.cells.values())
        return [self._poly(arch)]

    def _merged_exact(self, arch=None):
        merged = {}
        for poly in self._polys(arch):
            for cost, weight in poly.terms.items():
                if cost in merged:
                    merged[cost] = merged[cost] + weight
                else:
                    merged[cost] = weight
        return merged

    def _exact_total(self, arch=None):
        total = ExactWeight(0, 0)
        for weight in self._merged_exact(arch).values():
            total = total + weight
        return total

    def _positive_weights(self, arch=None):
        """Weights proportional to mu exp(-beta J), shifted so the largest is finite and positive.

        Exact mode shifts the power of two to the lowest exponent and returns
        rationals. Float mode subtracts the largest log-weight before exp, so
        a cost of thousands cannot underflow the whole partition function to 0.
        """
        if self.log:
            logs = {}
            for poly in self._polys(arch):
                for cost, log_w in poly.terms.items():
                    if cost in logs:
                        logs[cost] = _logaddexp(logs[cost], log_w)
                    else:
                        logs[cost] = log_w
            if not logs:
                raise ValueError("empty population")
            pivot = max(logs.values())
            return {cost: math.exp(log_w - pivot) for cost, log_w in logs.items()}
        merged = self._merged_exact(arch)
        live = {cost: weight for cost, weight in merged.items() if weight.coeff != 0}
        if not live:
            raise ValueError("empty population")
        emin = min(weight.exp for weight in live.values())
        return {cost: ExactWeight(weight.coeff, weight.exp - emin).as_fraction()
                for cost, weight in live.items()}

    def weight(self, arch):
        poly = self._poly(arch)
        if self.log:
            return math.exp(self._logZ(poly))
        return self._exact_total(arch).as_fraction()

    def total_weight(self):
        if self.log:
            z = float("-inf")
            for poly in self.cells.values():
                z = _logaddexp(z, self._logZ(poly))
            return math.exp(z)
        return self._exact_total().as_fraction()

    def odds(self, num="B", den="A"):
        """W(num) / W(den) = P(num) / P(den). Neutral-weight scale cancels."""
        if self.log:
            return math.exp(self._logZ(self._poly(num)) - self._logZ(self._poly(den)))
        got = self._exact_total(num)
        base = self._exact_total(den)
        if base.coeff == 0:
            raise ZeroDivisionError("architecture %s has no mass" % den)
        return ExactWeight(got.coeff / base.coeff, got.exp - base.exp).as_fraction()

    def cost_weights(self, arch=None):
        """Unnormalized weight of each total cost. arch=None sums architectures.

        Integer exact costs come back as absolute rationals. A float population
        whose absolute weights underflow returns the same masses scaled by one
        positive constant (the shift by the largest log-weight).
        """
        if self.log:
            logs = {}
            for poly in self._polys(arch):
                for cost, log_w in poly.terms.items():
                    if cost in logs:
                        logs[cost] = _logaddexp(logs[cost], log_w)
                    else:
                        logs[cost] = log_w
            if not logs:
                return {}
            pivot = max(logs.values())
            if pivot < -700:
                return {cost: math.exp(log_w - pivot) for cost, log_w in logs.items()}
            return {cost: math.exp(log_w) for cost, log_w in logs.items()}
        out = {}
        for cost, weight in self._merged_exact(arch).items():
            out[cost] = weight.as_fraction()
        return out

    def mean_cost(self):
        weights = self._positive_weights()
        z = sum(weights.values())
        return sum(cost * weight for cost, weight in weights.items()) / z

    def mass_at_most(self, t):
        """Stationary probability of total cost <= t. ``t`` is absolute cost, not excess."""
        weights = self._positive_weights()
        z = sum(weights.values())
        return sum(weight for cost, weight in weights.items() if cost <= t) / z

    def band(self, c=0.99):
        """Excess over J*: smallest t >= 0 with P(J <= J* + t) >= c. Default c = 0.99.

        A common shift of every cost leaves the value unchanged. Coverage 1 is the
        whole positive support. A float running sum reaches 1 while a positive tail
        is still smaller than an ulp of the partial sum, and that comparison would
        stop early (0, or 51, where the exact band on the same beta is 60).
        """
        if self.log:
            level = float(c)
        else:
            level = c if isinstance(c, Fraction) else Fraction(c).limit_denominator(10**6)
        weights = {cost: weight for cost, weight in self._positive_weights().items() if weight > 0}
        if not weights:
            raise ValueError("empty population")
        j_star = min(weights)
        if level >= 1:
            return max(weights) - j_star
        z = sum(weights.values())
        acc = 0
        last = None
        for cost in sorted(weights):
            acc += weights[cost]
            last = cost
            if acc / z >= level:
                return cost - j_star
        return last - j_star

    def free_energy(self, arch):
        """F_beta(a) = J*_a - (1/beta) log M_a = - (1/beta) log W(a).

        The two writings agree because M_a = W(a) * exp(beta * J*_a). The
        float value is returned even in exact mode (the odds themselves stay
        rational). beta is k*ln 2 in exact mode.
        """
        if self.beta == 0:
            raise ValueError("free energy needs beta != 0")
        poly = self._poly(arch)
        if not poly.terms:
            raise ValueError(f"architecture {arch} has no mass")
        j_star = min(poly.terms)
        if self.log:
            log_w = self._logZ(poly)
        else:
            log_w = self._exact_total(arch).log_value()
        # F = -log(W) / beta, and also J* - log(M) / beta with M = W * exp(beta J*).
        return float(j_star) - (log_w + self.beta * float(j_star)) / self.beta


def solve(factors, beta, keep=("a",)):
    """Sum-product elimination. `keep` defaults to the architecture variable."""
    if not factors:
        raise ValueError("no factors")
    exact_k, beta_f = _mode(beta)
    compiled = _compile(factors, exact_k, beta_f)
    cells = _eliminate(compiled, keep)
    beta_float = (exact_k * math.log(2)) if exact_k is not None else beta_f
    return Result(cells, log=(exact_k is None), beta_float=beta_float)


def brute(factors, beta, keep=("a",), limit=1 << 20):
    """Enumerate every assignment of every variable that appears. Same weights as solve."""
    exact_k, beta_f = _mode(beta)
    domains = {}
    for f in factors:
        for i, v in enumerate(f.scope):
            domains.setdefault(v, set())
            for key in f.cells:
                domains[v].add(key[i])
    names = list(domains)
    size = 1
    for v in names:
        size *= max(1, len(domains[v]))
        if size > limit:
            raise ValueError(f"brute force would visit more than {limit} assignments")
    compiled = []
    for f in factors:
        compiled.append((f.scope, {key: _monomial(cost, mu, exact_k, beta_f)
                                   for key, (cost, mu) in f.cells.items()}))
    one = _monomial(0, 1, exact_k, beta_f)
    # drop the cost-0 unit if we only want a pure weight: monomial(0, 1) is weight 1 at cost 0. Right.
    acc = {}
    keep = tuple(keep)
    for assignment in product(*[sorted(domains[v], key=repr) for v in names]):
        env = dict(zip(names, assignment))
        poly = one.copy()
        dead = False
        for scope, cells in compiled:
            key = tuple(env[v] for v in scope)
            cell = cells.get(key)
            if cell is None or not cell.terms:
                dead = True
                break
            poly = _convolve(poly, cell)
        if dead:
            continue
        key = tuple(env[v] for v in keep)
        if key in acc:
            acc[key] = _add_poly(acc[key], poly)
        else:
            acc[key] = poly
    beta_float = (exact_k * math.log(2)) if exact_k is not None else beta_f
    return Result(acc, log=(exact_k is None), beta_float=beta_float)


# ---------------------------------------------------------------- benchmarks
def matching(n, chain=True):
    """n binary pairs, plus the architecture label 'a'.

    Pair i is a variable x{i} in {0, 1}. Neutral weight 1/2 on each state.
    Cost 0 on state 0 and cost 1 on state 1. At beta = ln 2 the pair's
    partition weight is 1/2 + 1/4 = 3/4, the population weight is (3/4)^n,
    and the cost is Binomial(n, 1/3).

    Architecture A has neutral weight 2/3 and B has 1/3, both at cost 0, so
    P(B)/P(A) = 1/2 at every n. The ratio is M_B/M_A; scaling every neutral
    weight by the same positive constant does not change it.

    chain=True multiplies a neutral cost-0 factor on each consecutive pair.
    Those factors are identically 1, so the weight is unchanged, and the
    graph is a path: elimination is not a product of isolated scalars.
    """
    if n < 1:
        raise ValueError("n >= 1")
    factors = [Factor(("a",), {("A",): (0, Fraction(2, 3)), ("B",): (0, Fraction(1, 3))})]
    for i in range(n):
        factors.append(Factor((f"x{i}",), {(0,): (0, Fraction(1, 2)), (1,): (1, Fraction(1, 2))}))
    if chain and n >= 2:
        for i in range(n - 1):
            factors.append(Factor((f"x{i}", f"x{i+1}"), {
                (0, 0): (0, 1), (0, 1): (0, 1), (1, 0): (0, 1), (1, 1): (0, 1),
            }))
    return factors


def reversal():
    """One optimal microstate in A at cost 1, four inferior microstates in B at cost 2.

    Neutral weight 1/5 on each of the five states (uniform on the labeled set).
    Odds P(B)/P(A) = 4 exp(-beta). At beta = ln 2, ln 4, ln 8 that is 2, 1, 1/2.
    """
    cells = {("A", 0): (1, Fraction(1, 5))}
    for s in range(4):
        cells[("B", s)] = (2, Fraction(1, 5))
    return [Factor(("a", "s"), cells)]


def worse_class_multiplicity():
    """The 2^20 counterexample, aggregated at equal cost inside each class.

    One microstate in A at cost 0 with neutral weight 1. 2^20 microstates in B
    at cost 11, each of neutral weight 1, written as one cell of weight 2^20
    because they share a cost. At beta = 1 the gap is 11/beta and the worse
    class holds 2^20 e^{-11} / (1 + 2^20 e^{-11}) of the mass.
    """
    return [Factor(("a", "s"), {("A", 0): (0, 1), ("B", 0): (11, 2 ** 20)})]


# ---------------------------------------------------------------- finite time
def uniformize(Q, T, p0, tol=1e-15, max_terms=1_000_000):
    """Truncated uniformization of p0 * exp(Q T).

    lam is the largest exit rate. P = I + Q/lam is row-stochastic when Q is a
    rate matrix. The partial sum of e^{-lam h} (lam h)^k / k!  P^k  through K
    misses at most the Poisson tail in L1, because each P^k preserves the L1
    mass of a nonnegative row. A long horizon is split into steps whose Poisson
    mean stays moderate, so the k = 0 weight e^{-lam h} cannot underflow to 0
    and take the whole vector with it. The returned vector is not renormalized:
    its deficit against sum(p0) is at most the sum of the step tails (plus
    ordinary roundoff).
    """
    n = len(Q)
    if n == 0 or any(len(row) != n for row in Q):
        raise ValueError("Q must be square")
    if len(p0) != n:
        raise ValueError("p0 does not match Q")
    if T < 0:
        raise ValueError("T >= 0")
    p0 = [float(x) for x in p0]
    if T == 0:
        return p0
    exits = [-float(Q[i][i]) for i in range(n)]
    lam = max(exits)
    if lam < 0:
        raise ValueError("a diagonal of Q is positive")
    if lam == 0:
        return p0
    # e^{-16} is about 1e-7, well above underflow. Larger means are split.
    max_mean = 16.0
    if lam * float(T) > max_mean:
        nsteps = int(math.ceil((lam * float(T)) / max_mean))
        h = float(T) / nsteps
        # Each step's truncation is at least a few ulps. Chasing a smaller tail
        # just walks into underflow after the Poisson mass has already been summed.
        step_tol = max(tol / nsteps, 1e-15)
        v = p0
        for _ in range(nsteps):
            v = _uniformize_step(Q, h, v, step_tol, max_terms, lam)
        return v
    return _uniformize_step(Q, float(T), p0, tol, max_terms, lam)


def _uniformize_step(Q, T, p0, tol, max_terms, lam):
    n = len(Q)
    P = [[(1.0 if i == j else 0.0) + float(Q[i][j]) / lam for j in range(n)] for i in range(n)]
    v = list(p0)
    acc = [0.0] * n
    mean = lam * T
    pois = math.exp(-mean)
    if pois == 0.0 and mean > 0.0:
        raise RuntimeError("Poisson weight underflow; uniformize step is too long")
    for i in range(n):
        acc[i] += pois * v[i]
    tail = 1.0 - pois
    k = 0
    while tail > tol:
        k += 1
        if k > max_terms:
            raise RuntimeError(f"uniformization did not meet tol={tol} in {max_terms} terms")
        v = [sum(v[i] * P[i][j] for i in range(n)) for j in range(n)]
        pois *= mean / k
        # Past the mode, a vanished weight means the remaining tail is smaller
        # than a double can hold. The k = 0 weight is guarded above.
        if pois == 0.0:
            if k <= mean:
                raise RuntimeError("Poisson weight underflow during uniformization")
            break
        for i in range(n):
            acc[i] += pois * v[i]
        tail -= pois
    return acc


def _band_from_map(weights, c):
    """Excess over the smallest occupied cost, at level c."""
    z = sum(weights.values())
    if z <= 0:
        raise ValueError("no mass")
    level = float(c)
    j_star = min(weights)
    acc = 0.0
    last = None
    for cost in sorted(weights):
        acc += weights[cost]
        last = cost
        if acc / z >= level:
            return cost - j_star
    return last - j_star


def deadline_law(records, Q, T, p0, c=0.99, tol=1e-15):
    """Occupation at a finite deadline, then architecture odds and a cost band.

    records[i] is (architecture, cost) for chain state i. The odds are
    occupation(B) / occupation(A) under the truncated law, not the stationary
    Gibbs odds. band is the c-quantile of cost under that same occupation.
    """
    if len(records) != len(Q):
        raise ValueError("records and Q differ in length")
    occ = uniformize(Q, T, p0, tol=tol)
    by_arch = {}
    by_cost = {}
    for p, (arch, cost) in zip(occ, records):
        by_arch[arch] = by_arch.get(arch, 0.0) + p
        by_cost[cost] = by_cost.get(cost, 0.0) + p
    if "A" not in by_arch or "B" not in by_arch:
        odds = None
    else:
        odds = by_arch["B"] / by_arch["A"]
    return {"occupation": occ, "by_arch": by_arch, "by_cost": by_cost,
            "odds": odds, "band": _band_from_map(by_cost, c)}


# ---------------------------------------------------------------- non-reversible proposals
def stationary_tree(rates):
    """Markov chain tree formula for a finite rate matrix given as {(i, j): rate}.

    pi(root) is proportional to the sum, over spanning arborescences directed
    toward root, of the product of the transition rates along the arborescence.
    Enumeration is capped at 7 states. This is the stationary weight when the
    neutral proposal is not reversible. It is not, in general, mu_i exp(-beta J_i).
    """
    states = sorted({s for edge in rates for s in edge}, key=repr)
    n = len(states)
    if n == 0:
        return {}
    if n > 7:
        raise ValueError("stationary_tree enumerates arborescences and caps at 7 states")
    if n == 1:
        return {states[0]: Fraction(1)}

    def into(root):
        others = [s for s in states if s != root]
        total = Fraction(0)
        for choice in product(states, repeat=len(others)):
            succ = dict(zip(others, choice))
            if any(s == succ[s] for s in others):
                continue
            def reaches(s, seen):
                if s == root:
                    return True
                if s in seen or s not in succ:
                    return False
                return reaches(succ[s], seen | {s})
            if not all(reaches(s, frozenset()) for s in others):
                continue
            w = Fraction(1)
            ok = True
            for s in others:
                rate = rates.get((s, succ[s]), 0)
                if rate == 0:
                    ok = False
                    break
                w *= Fraction(rate)
            if ok:
                total += w
        return total

    tau = {s: into(s) for s in states}
    z = sum(tau.values(), Fraction(0))
    if z == 0:
        raise ValueError("every arborescence has rate 0; the chain is not irreducible on these edges")
    return {s: tau[s] / z for s in states}


def stationary_balance(rates):
    """Solve pi Q = 0, sum pi = 1, in exact rationals. Independent of the tree formula."""
    states = sorted({s for edge in rates for s in edge}, key=repr)
    n = len(states)
    index = {s: i for i, s in enumerate(states)}
    # A[j][i] = Q_{i j}, so row j of A is the j-th balance equation (pi Q)_j = 0.
    A = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for i, si in enumerate(states):
        exit_rate = Fraction(0)
        for sj in states:
            if sj == si:
                continue
            rate = Fraction(rates.get((si, sj), 0))
            A[index[sj]][i] += rate
            exit_rate += rate
        A[i][i] -= exit_rate
    A[-1] = [Fraction(1)] * n
    b = [Fraction(0)] * (n - 1) + [Fraction(1)]
    return {s: x for s, x in zip(states, _solve(A, b))}


def _solve(A, b):
    """Gaussian elimination over Fraction. A is mutated."""
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(M[r][col]))
        if M[pivot][col] == 0:
            raise ValueError("singular balance equations")
        M[col], M[pivot] = M[pivot], M[col]
        div = M[col][col]
        for j in range(col, n + 1):
            M[col][j] /= div
        for r in range(n):
            if r == col:
                continue
            factor = M[r][col]
            if factor == 0:
                continue
            for j in range(col, n + 1):
                M[r][j] -= factor * M[col][j]
    return [M[i][n] for i in range(n)]


def accessibility_gibbs(mu, cost, beta):
    """pi_i proportional to mu_i exp(-beta cost_i). The reversible-proposal weight.

    beta may be a float or ('ln2', k). This does not check reversibility of a
    proposal kernel. A non-reversible proposal has no such mu from detailed
    balance, and reweighting the neutral stationary distribution by exp(-beta J)
    is a different, generally false, formula. Use stationary_tree for that case.

    Float mode is log-sum-exp, shifted by the largest log-weight (equivalently,
    a min-cost shift when the neutral weights agree). Adding the same constant
    to every cost leaves the probabilities unchanged, including a shift of
    +1000 that would otherwise underflow every Boltzmann factor to zero.
    """
    exact_k, beta_f = _mode(beta)
    if exact_k is not None:
        weights = {}
        for i in mu:
            weights[i] = ExactWeight(_as_fraction(mu[i]), -exact_k * _as_cost(cost[i]))
        emin = min(weight.exp for weight in weights.values())
        rel = {i: ExactWeight(weight.coeff, weight.exp - emin).as_fraction() for i, weight in weights.items()}
        z = sum(rel.values())
        if z == 0:
            raise ValueError("empty population")
        return {i: rel[i] / z for i in rel}
    logs = {}
    for i in mu:
        m = float(mu[i])
        if m < 0 or not math.isfinite(m):
            raise ValueError("neutral weight must be nonnegative and finite")
        c = float(cost[i])
        if not math.isfinite(c):
            raise ValueError("cost must be finite")
        logs[i] = float("-inf") if m == 0 else math.log(m) - beta_f * c
    finite = [lw for lw in logs.values() if lw != float("-inf")]
    if not finite:
        raise ValueError("empty population")
    pivot = max(finite)
    rel = {i: (0.0 if logs[i] == float("-inf") else math.exp(logs[i] - pivot)) for i in logs}
    z = sum(rel.values())
    return {i: rel[i] / z for i in rel}
