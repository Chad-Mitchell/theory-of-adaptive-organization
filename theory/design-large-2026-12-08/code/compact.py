"""Binary installation choices, additive setup and mutually exclusive service tests.

Usage: python3 -B compact.py input.json [--width K] [--risk-weight P]
PROVED-IN-CLASS: see the accompanying NOTE.md for the input contract and bounds.
"""
import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product
import json
from math import lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] /
                       "design-solver-2026-12-08/code/scaling"))
from width import oracle, public_opt

ZERO = (F(0), F(0))


def fraction(x):
    if type(x) not in (int, str, F):
        raise ValueError(f"expected an exact rational, got {x!r}")
    return F(x)


def index(scope, x):
    k = 0
    for i in scope:
        k = 2*k + x[i]
    return k


@dataclass(frozen=True)
class Model:
    n: int
    cap: F
    public: bool
    tables: tuple   # (scope, tuple of already weighted (J,r) entries)
    order: tuple | None
    incumbent: tuple | None

    def replay(self, x):
        j, r = ZERO
        for s, t in self.tables:
            c, h = t[index(s, x)]
            j += c
            r += h
        return j, r


def load(spec):
    if set(spec) - {"n", "cap", "lottery", "stake", "setup", "tests", "order", "incumbent"}:
        raise ValueError("unknown field")
    n = spec["n"]
    cap, stake = (fraction(spec.get(k, 1)) for k in ("cap", "stake"))
    public = spec.get("lottery", False)
    if type(n) is not int or n < 1 or not 0 <= cap <= 1 or stake < 0 or type(public) is not bool:
        raise ValueError("invalid design parameters")
    tables, mass = [], F(0)
    for group in ("setup", "tests"):
        for factor in spec.get(group, ()):
            fields = {"scope", "rows"} | ({"mass"} if group == "tests" else set())
            if set(factor) != fields:
                raise ValueError("invalid factor fields")
            s, rows = tuple(factor["scope"]), factor["rows"]
            if (any(type(i) is not int or not 0 <= i < n for i in s)
                    or len(set(s)) != len(s) or len(rows) != 1 << len(s)):
                raise ValueError("invalid scope or table size")
            if group == "setup":
                t = [(fraction(c), F(0)) for c in rows]
            else:
                p = fraction(factor["mass"])
                mass += p
                if p < 0 or mass > 1:
                    raise ValueError("invalid service masses")
                t = []
                for row in rows:
                    c, d, h = map(fraction, row)
                    if d < 0 or not 0 <= h <= 1:
                        raise ValueError("invalid loss or hit probability")
                    t.append((p*(c + stake*d), p*h))
            tables.append((s, tuple(t)))
    order = spec.get("order")
    if order is not None:
        order = tuple(order)
        if any(type(i) is not int for i in order) or sorted(order) != list(range(n)):
            raise ValueError("order must permute all sites")
    x = spec.get("incumbent")
    if x is not None:
        x = tuple(x)
        if len(x) != n or any(type(i) is not int or i not in (0, 1) for i in x):
            raise ValueError("invalid incumbent")
    return Model(n, cap, public, tuple(tables), order, x)


def differences(model):
    """Canonical coefficients in J(x), r(x) on products of unshifted bits."""
    out = {}
    for s, rows in model.tables:
        t = list(rows)
        for k in range(len(s)):
            bit = 1 << k
            for m in range(len(t)):
                if m & bit:
                    a, b = t[m]
                    c, d = t[m ^ bit]
                    t[m] = a-c, b-d
        for m, (a, b) in enumerate(t):
            if a or b:
                term = tuple(sorted(v for i, v in enumerate(reversed(s)) if m & (1 << i)))
                c, d = out.get(term, ZERO)
                out[term] = c+a, d+b
    return {s: pair for s, pair in out.items() if pair != ZERO}


def learn_pairs(n, probe):
    """Exact (J,r) interventions; valid only with an independent degree <= 2 promise."""
    out = {}
    for k in range(3):
        for s in combinations(range(n), k):
            a, b = map(fraction, probe(s))  # ones precisely on s
            for j in range(k):
                for sub in combinations(s, j):
                    c, d = out.get(sub, ZERO)
                    a, b = a-c, b-d
            if a or b:
                out[s] = a, b
    return out


def ordering(n, scopes, limit, given=None):
    """Filled neighbor sets are a checkable upper bound, not a width estimate."""
    graph = {i: set() for i in range(n)}
    for s in scopes:
        for i, j in combinations(s, 2):
            graph[i].add(j)
            graph[j].add(i)
    order, bags = [], []
    for step in range(n):
        i = given[step] if given is not None else min(graph, key=lambda v: (len(graph[v]), v))
        nb = graph.pop(i)
        if len(nb) > limit:
            return None
        order.append(i)
        bags.append(tuple(sorted(nb)))
        for j in nb:
            graph[j].discard(i)
        for j, k in combinations(nb, 2):
            graph[j].add(k)
            graph[k].add(j)
    return tuple(order), tuple(bags)


def decompose(model, coeff, limit, weight):
    def check(scopes):
        if model.order is not None:
            ok = ordering(model.n, scopes, limit, model.order)
            if ok is not None:
                return ok
        return ordering(model.n, scopes, limit)

    full = check(coeff)
    if full is not None:
        return set(coeff), full
    kept = {s for s in coeff if len(s) < 2}
    ranked = sorted((s for s in coeff if 2 <= len(s) <= limit + 1),
                    key=lambda s: (-(abs(coeff[s][0]) + weight*abs(coeff[s][1])), s))
    if limit == 1:                       # strongest forest for this residual budget
        parent = list(range(model.n))

        def root(i):
            while i != parent[i]:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        for s in ranked:
            a, b = map(root, s)
            if a != b:
                parent[a] = b
                kept.add(s)
    else:
        for s in ranked:
            if check(kept | {s}) is not None:
                kept.add(s)
    return kept, check(kept)


def dense(coeff, scopes):
    return [(s, {k: coeff[s] if all(k) else ZERO for k in product((0, 1), repeat=len(s))})
            for s in sorted(scopes)]


def budget_min(order, terms, cap):
    """One pure build. Bucket tables map integer risk to (cost, interior witness mask)."""
    scale = lcm(*(r.denominator for _, t in terms for _, r in t.values()))
    floors = [min(r for _, r in t.values()) for _, t in terms]
    budget = (cap - sum(floors))*scale
    B = budget.numerator // budget.denominator
    if B < 0:
        return ()
    rank = {v: i for i, v in enumerate(order)}
    buckets = [[] for _ in range(len(order)+1)]

    def put(s, t):
        buckets[min((rank[v] for v in s), default=len(order))].append((s, t))

    for (s, t), floor in zip(terms, floors):
        put(s, {k: {int((r-floor)*scale): (c, 0)} for k, (c, r) in t.items()})

    def join(bucket, x):
        cur = {0: (F(0), 0)}
        for s, t in bucket:
            nxt = {}
            for h, (a, u) in cur.items():
                for g, (b, v) in t[tuple(x[i] for i in s)].items():
                    if h+g <= B:
                        opt = (a+b, u | v)
                        if h+g not in nxt or opt < nxt[h+g]:
                            nxt[h+g] = opt
            cur = nxt
        return cur

    for v, bucket in zip(order, buckets):
        sep = tuple(sorted({i for s, _ in bucket for i in s if i != v}))
        msg = {}
        for key in product((0, 1), repeat=len(sep)):
            ans = {}
            x = dict(zip(sep, key))
            for bit in (0, 1):
                x[v] = bit
                for h, (c, mask) in join(bucket, x).items():
                    opt = c, mask | (bit << v)
                    if h not in ans or opt < ans[h]:
                        ans[h] = opt
            msg[key] = ans
        put(sep, msg)
    totals = join(buckets[-1], {})
    if not totals:
        return ()
    _, mask = min(totals.values())
    return ((F(1), tuple((mask >> v) & 1 for v in range(len(order)))),)


def optimum(n, order, terms, cap, public):
    """Return (mix, public support price); signed surrogate risk is not a probability."""
    def singleton(x):
        return ((F(1), tuple(x[i] for i in range(n))),)

    floors = [min(r for _, r in t.values()) for _, t in terms]
    bottom = sum(floors, F(0))
    top = sum((max(r for _, r in t.values()) for _, t in terms), F(0))
    if cap < bottom:
        return (), None
    if cap >= top:
        return singleton(oracle(order, terms)[1]), F(0) if public else None
    if not public:
        return budget_min(order, terms, cap), None
    span = top-bottom
    scaled = [(s, {k: (c, (r-floor)/span) for k, (c, r) in t.items()})
              for (s, t), floor in zip(terms, floors)]
    mix, p = public_opt(order, scaled, (cap-bottom)/span)
    return tuple((w, tuple(x[i] for i in range(n))) for w, x in mix), None if p is None else p/span


def best_replay(model, builds):
    """Use only original scores. In public mode also intersect crossing pairs with the cap."""
    rows = [(x, *model.replay(x)) for x in sorted(set(builds))]
    options = [(j, ((F(1), x),)) for x, j, r in rows if r <= model.cap]
    if model.public:
        for x, j, r in rows:
            for y, k, h in rows:
                if r < model.cap < h:
                    w = (h-model.cap)/(h-r)
                    options.append((w*j+(1-w)*k, ((w, x), (1-w, y))))
    return min(options) if options else (None, ())


def design(model, limit, risk_weight=F(1)):
    risk_weight = fraction(risk_weight)
    if type(limit) is not int or limit < 0 or risk_weight < 0:
        raise ValueError("expected nonnegative width and risk weight")
    coeff = differences(model)
    kept, (order, bags) = decompose(model, coeff, limit, risk_weight)
    cut = sorted(coeff.keys() - kept)
    terms = dense(coeff, kept)
    lo_j, lo_r = (sum((min(0, coeff[s][i]) for s in cut), F(0)) for i in (0, 1))
    hi_j, hi_r = (sum((max(0, coeff[s][i]) for s in cut), F(0)) for i in (0, 1))
    report = dict(order=order, separators=bags, cut=cut, width=max(map(len, bags)),
                  residual=((lo_j, hi_j), (lo_r, hi_r)))
    relaxed, price = optimum(model.n, order, terms, model.cap-lo_r, model.public)
    if not relaxed:
        # A lower bound on every original risk; valid also for public averages.
        rt = [(s, {k: (r, F(0)) for k, (_, r) in t.items()}) for s, t in terms]
        lower_risk = oracle(order, rt)[0] + lo_r
        assert lower_risk > model.cap
        return dict(report, status="infeasible", lower_risk=lower_risk, L=None, U=None, mix=())
    lower = lo_j + sum(w*sum((t[tuple(x[i] for i in s)][0] for s, t in terms), F(0))
                       for w, x in relaxed)
    safe = (optimum(model.n, order, terms, model.cap-hi_r, model.public)[0]
            if hi_r != lo_r else relaxed)
    builds = [x for _, x in (*relaxed, *safe)]
    if model.incumbent is not None:
        builds.append(model.incumbent)
    upper, mix = best_replay(model, builds)
    assert upper is None or lower <= upper
    return dict(report, status=("no upper witness" if upper is None else
                                "exact" if lower == upper else "bounded"),
                L=lower, U=upper, mix=mix, lower_price=price)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--width", type=int, default=2)
    parser.add_argument("--risk-weight", type=fraction, default=F(1))
    args = parser.parse_args()
    model = load(json.loads(args.input.read_text()))
    print(json.dumps(design(model, args.width, args.risk_weight), default=str, indent=2))


if __name__ == "__main__":
    main()
