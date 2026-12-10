"""Acceptance test 2 (two-way compilation) for tools/design_solver.py, in its declared input format.

Soundness: every emitted plan is legal (one action from the declared menu per information set, nothing
else) and replaying it OUTSIDE the optimizer, with tools/design_solver.evaluate on every completion of
the sets it leaves open, gives exactly its row; every emitted lottery is a public draw with weights in
[0, 1] summing to 1 whose replayed mixture meets each cap and has the reported value.
Completeness: every complete deterministic legal plan is weakly dominated (charge, loss and risk per
task) by an emitted row, so every legal plan and every public lottery over legal plans has a
representative that is no worse. The proof is theory/acceptance-2026-12-10/COMPILATION.md; this test
checks it on seeded random trees with repeated information labels (including a set met twice on one
path), zero-probability branches, exact ties, infeasible caps and lotteries that straddle a cap, plus the
boundary: a fresh private coin at a set met twice on one path beats every plan in the declared class."""
import os
import random
import sys
from fractions import Fraction as F
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import design_solver as ds  # noqa: E402


def _tree(rng, depth, names, zero_ok=True):
    if depth == 0 or rng.random() < 0.15:
        # coarse values make exact ties common
        return ds.leaf(F(rng.randint(0, 2), 2), F(rng.randint(0, 2), 2), rng.random() < 0.3)
    if rng.random() < 0.4:
        k = rng.randint(2, 3)
        ws = [rng.randint(0 if zero_ok else 1, 3) for _ in range(k)]
        if sum(ws) == 0:
            ws[0] = 1
        return ds.chance([(F(x, sum(ws)), _tree(rng, depth - 1, names)) for x in ws])
    I = rng.choice(names)
    return ds.decide(I, {a: _tree(rng, depth - 1, names) for a in ("a", "b")})


def _completions(root, wit):
    sets = ds.infosets(root)
    pol = dict(wit)
    open_sets = sorted((I for I in sets if I not in pol), key=str)
    for combo in product(*[sorted(sets[I][0]["actions"]) for I in open_sets]):
        full = dict(pol); full.update(zip(open_sets, combo))
        yield full


def _legal(root, wit):
    sets = ds.infosets(root)
    names = [I for I, _ in wit]
    assert len(names) == len(set(names)), f"information set assigned twice: {wit}"
    for I, a in wit:
        assert I in sets and a in sets[I][0]["actions"], f"illegal entry {(I, a)}"


def _has_zero_branch(n):
    if "chance" in n:
        return any(p == 0 or _has_zero_branch(c) for p, c in n["chance"])
    if "decide" in n:
        return any(_has_zero_branch(c) for c in n["actions"].values())
    return False


def _dominated(v, rows):
    return any(all(x <= y for x, y in zip(u, v)) for u, _ in rows)


def _check_tree(tree, w, caps):
    root = ds.normalize(tree)
    rows, _ = ds.all_rows(root)
    for v, wit in rows:                                   # soundness of every row
        _legal(root, wit)
        for full in _completions(root, wit):
            assert ds.evaluate(root, full) == v
    for v, _ in ds.brute_rows(root):                      # completeness: brute keeps one per vector ...
        assert _dominated(v, rows)
    sets = ds.infosets(root)
    names = sorted(sets, key=str)
    allv = [ds.evaluate(root, dict(zip(names, c)))         # ... so also check every complete plan
            for c in product(*[sorted(sets[I][0]["actions"]) for I in names])]
    assert all(_dominated(v, rows) for v in allv)
    for cap in caps:
        det = ds.solve({"stake": w, "cap": cap, "lottery": False, "tree": tree})
        best = min([v[0] + w * v[1] for v in allv if v[2] <= cap], default=None)
        assert det["value"] == best
        if best is None:
            assert det["infeasible"]["least_risk"] > cap and all(v[2] > cap for v in allv)
        else:
            _, v, wit = det["deterministic"]
            _legal(root, wit)
            for full in _completions(root, wit):
                rv = ds.evaluate(root, full)
                assert rv[2] <= cap and rv[0] + w * rv[1] == best
        lot = ds.solve({"stake": w, "cap": cap, "lottery": True, "tree": tree})
        if lot["value"] is None:
            assert best is None
            assert min(v[2] for v in allv) > cap
            continue
        qs = [q for q, _ in lot["mix"]]
        assert all(0 <= q <= 1 for q in qs) and sum(qs) == 1 and len(qs) <= 2
        J = R = F(0)
        for q, (v, wit) in lot["mix"]:
            _legal(root, wit)
            full = next(_completions(root, wit))
            rv = ds.evaluate(root, full)
            assert rv == v
            J += q * (rv[0] + w * rv[1]); R += q * rv[2]
        assert R <= cap and J == lot["value"]
        assert best is None or lot["value"] <= best
        # optimality over ALL public lotteries of complete plans: the reported price certifies it
        lam = lot["lambda"]
        assert all(v[0] + w * v[1] + lam * (v[2] - cap) >= lot["value"] for v in allv)
    return rows


def test_two_way_on_random_trees():
    rng = random.Random(20261210)
    seen = {"absent_minded": 0, "zero_branch": 0, "tie": 0, "infeasible": 0, "straddle": 0, "recall_break": 0}
    checked = 0
    while checked < 120:
        names = [f"I{i}" for i in range(rng.randint(1, 4))]
        tree = _tree(rng, 4, names)
        if "decide" not in str(tree):
            continue
        root = ds.normalize(tree)
        if len(ds.infosets(root)) > 7:
            continue
        caps = (F(0), F(1, 4), F(1, 2))
        rows = _check_tree(tree, F(3, 2), caps)
        seen["recall_break"] += bool(ds.plan_enumeration(root))
        seen["zero_branch"] += _has_zero_branch(root)
        sets = ds.infosets(root)
        names_all = sorted(sets, key=str)
        vecs = [ds.evaluate(root, dict(zip(names_all, c)))
                for c in product(*[sorted(sets[I][0]["actions"]) for I in names_all])]
        seen["tie"] += len(vecs) > len(set(vecs))
        seen["infeasible"] += min(v[2] for v in vecs) > 0
        straddles = []
        for cap in caps:
            lot = ds.solve({"stake": F(3, 2), "cap": cap, "lottery": True, "tree": tree})
            straddles.append(lot["value"] is not None and len(lot["mix"]) == 2)
        seen["straddle"] += any(straddles)

        def on_own_path(n, path=()):
            if "decide" in n:
                if n["decide"] in path:
                    return True
                return any(on_own_path(c, path + (n["decide"],)) for c in n["actions"].values())
            if "chance" in n:
                return any(on_own_path(c, path) for _, c in n["chance"])
            return False
        seen["absent_minded"] += on_own_path(root)
        checked += 1
    assert all(v >= 5 for v in seen.values()), seen


def _family_oracle(allv, w, caps, base):
    """Independent exact LP over ALL complete plans (not the solver's pruned rows):
    min z s.t. sum_u q_u (j_t(u) - base_t) <= z, sum_u q_u r_t(u) <= cap_t, q in the simplex."""
    N, T = len(allv), len(caps)
    # variables q_1..q_N, z+, z-, cost slacks s_t, risk slacks u_t
    A, b = [[F(1)] * N + [F(0)] * (2 + 2 * T)], [F(1)]
    for t in range(T):
        row = [v[3 * t] + w * v[3 * t + 1] - base[t] for v in allv] + [F(-1), F(1)] + [F(0)] * (2 * T)
        row[N + 2 + t] = F(1)
        A.append(row); b.append(F(0))
        row = [v[3 * t + 2] for v in allv] + [F(0), F(0)] + [F(0)] * (2 * T)
        row[N + 2 + T + t] = F(1)
        A.append(row); b.append(caps[t])
    big = 1 + max(abs(v[3 * t] + w * v[3 * t + 1] - base[t]) for v in allv for t in range(T))
    A.append([F(0)] * (N + 1) + [F(1)] + [F(0)] * (2 * T) + [F(1)]); b.append(big)
    for row in A[:-1]:
        row.append(F(0))
    c = [F(0)] * N + [F(1), F(-1)] + [F(0)] * (2 * T + 1)
    res = ds.lp_min(c, A, b)
    return None if res is None else res[0]


def test_task_family_two_way():
    rng = random.Random(7)
    checked = feasible_lot = infeasible_lot = regret_checked = 0
    while checked < 40:
        names = [f"I{i}" for i in range(rng.randint(1, 3))]
        subs = [_tree(rng, 3, names) for _ in range(2)]
        tree = ds.tasks([("s", subs[0]), ("t", subs[1])])
        root = ds.normalize(tree)
        sets = ds.infosets(root)
        if not sets or len(sets) > 6:
            continue
        rows, _ = ds.all_rows(root)
        names_all = sorted(sets, key=str)
        allv = [ds.evaluate(root, dict(zip(names_all, c)))
                for c in product(*[sorted(sets[I][0]["actions"]) for I in names_all])]
        assert all(_dominated(v, rows) for v in allv)
        for v, wit in rows:
            _legal(root, wit)
            for full in _completions(root, wit):
                assert ds.evaluate(root, full) == v
        for cap in (F(0), F(1, 2)):
            for objective in ("worst_cost", "worst_regret"):
                base = [F(0), F(0)]
                if objective == "worst_regret":
                    try:
                        base = [ds.solve({"stake": 1, "cap": cap, "lottery": lot, "tree": sub})["value"]
                                for sub in subs for lot in [True]]
                    except ValueError:
                        continue
                    if None in base:
                        continue
                    regret_checked += 1
                # deterministic: exact equality with brute force over every complete plan, both directions
                det_base = base if objective == "worst_cost" else \
                    [ds.solve({"stake": 1, "cap": cap, "lottery": False, "tree": sub})["value"] for sub in subs]
                if None in det_base:
                    det_base = None
                if det_base is not None:
                    det = ds.solve({"stake": 1, "cap": cap, "lottery": False, "objective": objective, "tree": tree})
                    feas = [max(v[0] + v[1] - det_base[0], v[3] + v[4] - det_base[1]) for v in allv
                            if v[2] <= cap and v[5] <= cap]
                    assert det["value"] == (min(feas) if feas else None)
                # lottery: equality with the independent LP over all complete plans, both directions
                lot = ds.solve({"stake": 1, "cap": cap, "lottery": True, "objective": objective, "tree": tree})
                want = _family_oracle(allv, F(1), [cap, cap], base)
                assert lot["value"] == want
                if want is None:
                    infeasible_lot += 1
                    continue
                feasible_lot += 1
                qs = [q for q, _ in lot["mix"]]
                assert all(q >= 0 for q in qs) and sum(qs) == 1
                vs = [(q, ds.evaluate(root, next(_completions(root, wit)))) for q, (v, wit) in lot["mix"]]
                for t in range(2):
                    assert sum(q * v[3 * t + 2] for q, v in vs) <= cap
                assert max(sum(q * (v[3 * t] + v[3 * t + 1]) for q, v in vs) - base[t] for t in range(2)) \
                    == lot["value"]
        checked += 1
    assert feasible_lot >= 10 and infeasible_lot >= 3 and regret_checked >= 10, \
        (feasible_lot, infeasible_lot, regret_checked)


def test_declared_format_refusals():
    """Inputs outside the declared format are refused, not reinterpreted."""
    import pytest
    for bad in (0.9, F(1, 2), 1.5, "1"):
        with pytest.raises(ValueError):
            ds.normalize({"leaf": {"ruin": bad}})
    with pytest.raises(ValueError):
        ds.normalize(ds.tasks([("t", ds.leaf(0, 0, 1)), ("t", ds.leaf(0, 0, 0))]))
    with pytest.raises(ValueError):
        ds.solve({"stake": 1, "cap": 1, "objective": "worst_regret", "tree": ds.leaf(0)})
    assert ds.solve({"stake": 1, "cap": 1, "objective": "worst_regret",
                     "tree": ds.tasks([("only", ds.leaf(0))])})["value"] == 0


def test_public_lottery_can_beat_independent_coins_without_recall():
    """No set is met twice on a path, but Y cannot see X: the public lottery 1/2 (L,A) + 1/2 (R,B) costs 1 at
    cap 1/2; every pair of independent coins meeting the cap costs at least 2 (grok-4.7 review of #380)."""
    t = ds.decide("X", {"L": ds.decide("Y", {"A": ds.leaf(0, 0, 1), "B": ds.leaf(100, 0, 1)}),
                        "R": ds.decide("Y", {"A": ds.leaf(100, 0, 1), "B": ds.leaf(2, 0, 0)})})
    assert ds.solve({"stake": 1, "cap": F(1, 2), "lottery": True, "tree": t})["value"] == 1
    best = None
    for i in range(101):
        for k in range(101):
            p, q = F(i, 100), F(k, 100)              # P(L), P(A)
            risk = 1 - (1 - p) * (1 - q)
            cost = p * (1 - q) * 100 + (1 - p) * q * 100 + (1 - p) * (1 - q) * 2
            if risk <= F(1, 2):
                best = cost if best is None else min(best, cost)
    assert best == 2


def test_fresh_coin_at_a_revisited_set_is_outside_the_declared_class():
    """Boundary of completeness (Piccione and Rubinstein 1997, in cost form): one information set met twice
    on one path. Exit at the first visit costs 4, exit at the second costs 0, never exiting costs 3. Every
    deterministic plan and every public lottery costs at least 3; continuing with probability 2/3 afresh at
    each visit costs 4/3 + 0 + (4/9)3 = 8/3. The solver reports 3, correctly for its declared class
    (design_solver.py:29); a fresh coin per visit is not in that class."""
    t = ds.decide("X", {"exit": ds.leaf(0, 4), "go": ds.decide("X", {"exit": ds.leaf(0, 0), "go": ds.leaf(0, 3)})})
    spec = {"stake": 1, "cap": 1, "tree": t}
    assert ds.solve(dict(spec, lottery=False))["value"] == 3
    assert ds.solve(dict(spec, lottery=True))["value"] == 3
    p = F(2, 3)
    assert (1 - p) * 4 + p * (1 - p) * 0 + p * p * 3 == F(8, 3)
