"""Tests for tools/deadline.py: same game, different clocks; a bad start stays bad; envelopes; long run."""
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import deadline as dl  # noqa: E402
import obedient_lp as ol  # noqa: E402


def _agree():
    """Both pay 1 for disagreement, 0 for agreement (CORE.md:114; ITEM_03_dynamic.md steering vs settling)."""
    return ol.game(["A", "B"], {"A": ["0", "1"], "B": ["0", "1"]},
                   J=lambda a: int(a["A"] != a["B"]), K=lambda a: {i: int(a["A"] != a["B"]) for i in "AB"})


def test_clock_decides_settling():
    g = _agree()
    start = {("0", "1"): 1}
    sync = dl.by_deadline(g, dl.kernel(g, "sync_best"), start, 6)
    asyn = dl.by_deadline(g, dl.kernel(g, "async_best"), start, 6)
    assert sync["expected_total_J"] == 6                     # alternates 01, 10, 01, ... forever
    assert asyn["expected_total_J"] == 1                     # agrees after one update
    assert not dl.has_improvement_cycle(g)                   # the game itself has the improvement property
    classes = dl.long_run(dl.kernel(g, "sync_best"), start)
    cyc = [c for c in classes if c["prob_from_start"] == 1][0]
    assert set(cyc["class"]) == {("0", "1"), ("1", "0")} and set(cyc["stationary"].values()) == {F(1, 2)}


def test_bad_start_stays():
    """Aligned costs 2 and 1 on the diagonals, 3 off: the cost-2 corner is a strict Nash point; best-reply
    play started there never leaves, although cost 1 is available (ITEM_01_transfer.md:72-81)."""
    J = {("0", "0"): 2, ("1", "1"): 1, ("0", "1"): 3, ("1", "0"): 3}
    g = ol.game(["A", "B"], {"A": ["0", "1"], "B": ["0", "1"]},
                J=lambda a: J[(a["A"], a["B"])], K=lambda a: {i: J[(a["A"], a["B"])] for i in "AB"})
    out = dl.by_deadline(g, dl.kernel(g, "async_best"), {("0", "0"): 1}, 10)
    assert out["expected_total_J"] == 20
    out = dl.by_deadline(g, dl.kernel(g, "async_best"), {("0", "1"): 1}, 3)
    assert out["last"] in ({("0", "0"): F(1, 2), ("1", "1"): F(1, 2)},)


def test_matching_pennies_long_run_and_ruin():
    MP = {("0", "0"): (1, -1), ("0", "1"): (-1, 1), ("1", "0"): (-1, 1), ("1", "1"): (1, -1)}
    g = ol.game(["R", "C"], {"R": ["0", "1"], "C": ["0", "1"]}, J=lambda a: 0,
                K=lambda a: {"R": -MP[(a["R"], a["C"])][0], "C": -MP[(a["R"], a["C"])][1]},
                r=lambda a: F(1, 10) if (a["R"], a["C"]) == ("0", "0") else 0)
    assert dl.has_improvement_cycle(g)
    T = dl.kernel(g, "async_best")
    (c,) = dl.long_run(T, {("0", "0"): 1})
    assert len(c["class"]) == 4 and all(v == F(1, 4) for v in c["stationary"].values())
    out = dl.by_deadline(g, T, {("0", "0"): 1}, 2)
    # round 0 at 00 (ruin 1/10); then R or C moves (prob 1/2 each); C moving -> 01, R moving -> 00 stays? no:
    # at 00 R wins (cost -1), so R stays and C moves with prob 1/2; otherwise 00 again
    assert out["survival"] == F(9, 10) * (F(1, 2) * F(9, 10) + F(1, 2))


def test_regret_envelopes_differ():
    """Row A,B,C with own costs (0,2),(2,0),(1,1) against L,R; column indifferent; team score 1{(C,L)}:
    CE range [0,1/2], CCE range [0,2/3] (Astra run of 9 Dec 2026; checked here by exact LP)."""
    K = {"A": (0, 2), "B": (2, 0), "C": (1, 1)}
    g = ol.game(["row", "col"], {"row": ["A", "B", "C"], "col": ["L", "R"]},
                J=lambda a: int((a["row"], a["col"]) == ("C", "L")),
                K=lambda a: {"row": K[a["row"]][0 if a["col"] == "L" else 1], "col": 0})
    assert dl.regret_envelope(g, "CE") == (0, F(1, 2))
    assert dl.regret_envelope(g, "CCE") == (0, F(2, 3))
    # the CE minimum agrees with the obedience program
    assert ol.solve(dict(g, strategic=["row", "col"]))["value"] == 0


def test_clocks_move_finite_strength_masses():
    """SETTLE_MISMATCH.md section 6 landscape J=((0,10),(1,1/10)), c=(1,3), Metropolis rates
    clock_i * exp(-lam c_i (dJ)+). At lam = 10 log(101/100), clocks (1,1) vs (1,100): TV 0.066888."""
    import math
    import numpy as np
    J = {(0, 0): 0.0, (0, 1): 10.0, (1, 0): 1.0, (1, 1): 0.1}; c = (1, 3); S = list(J)

    def pi(clk, lam):
        Q = np.zeros((4, 4))
        for a, x in enumerate(S):
            for i in (0, 1):
                y = list(x); y[i] = 1 - y[i]; b = S.index(tuple(y))
                Q[a, b] = clk[i] * math.exp(-lam * c[i] * max(J[tuple(y)] - J[x], 0))
            Q[a, a] = -Q[a].sum()
        A = Q.T.copy(); A[3] = 1
        return np.linalg.solve(A, np.array([0, 0, 0, 1.0]))
    lam = 10 * math.log(1.01)
    tv = 0.5 * abs(pi((1, 1), lam) - pi((1, 100), lam)).sum()
    assert 0.066887 < tv < 0.066888
    assert 0.5 * abs(pi((1, 1), 10) - pi((1, 100), 10)).sum() < 1e-15
