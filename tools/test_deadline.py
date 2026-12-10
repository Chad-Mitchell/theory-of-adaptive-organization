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
    clock_i * exp(-lam c_i (dJ)+). At lam = 10 log(101/100) every rate is (100/101)^n with n an integer,
    so the stationary distributions are exact rationals: clocks (1,1) vs (1,100) give TV 0.066888 (to six
    places). Proportional clocks, e.g. (1,1) vs (2,2), give the same stationary distribution."""
    J10 = {(0, 0): 0, (0, 1): 100, (1, 0): 10, (1, 1): 1}       # 10 * J, integers
    c = (1, 3); S = list(J10)

    def pi(clk):
        Q = [[F(0)] * 4 for _ in S]
        for a, x in enumerate(S):
            for i in (0, 1):
                y = list(x); y[i] = 1 - y[i]; b = S.index(tuple(y))
                Q[a][b] = clk[i] * F(100, 101) ** (c[i] * max(J10[tuple(y)] - J10[x], 0))
            Q[a][a] = -sum(Q[a])
        A = [[Q[b][a] for b in range(4)] for a in range(3)] + [[F(1)] * 4]
        return dl._solve_linear(A, [0, 0, 0, 1])
    p11, p1100 = pi((1, 1)), pi((1, 100))
    tv = sum(abs(u - v) for u, v in zip(p11, p1100)) / 2
    assert F(668875, 10**7) <= tv < F(668885, 10**7)
    assert pi((2, 2)) == p11


def test_exact_inputs_and_boundaries():
    import pytest
    # a dense 0/1 integer kernel stays exact
    T = {0: {0: 0, 1: 1, 2: 0}, 1: {0: 0, 1: 0, 2: 1}, 2: {0: 1, 1: 0, 2: 0}}
    (c,) = dl.long_run(T, {0: 1})
    assert all(v == F(1, 3) and isinstance(v, F) for v in c["stationary"].values())
    # string costs compare as numbers, not as text
    g = {"players": ["A"], "actions": {"A": ["x", "y"]},
         "profiles": [{"a": {"A": "x"}, "J": "0", "r": "0", "K": {"A": "2"}},
                      {"a": {"A": "y"}, "J": "0", "r": "0", "K": {"A": "10"}}]}
    assert dl.kernel(g, "async_best")[("y",)] == {("x",): 1}
    # improvement edges compare numbers too ("9" < "10" as numbers, not as text)
    g2 = {"players": ["A"], "actions": {"A": ["x", "y"]},
          "profiles": [{"a": {"A": "x"}, "J": "0", "r": "0", "K": {"A": "9"}},
                       {"a": {"A": "y"}, "J": "0", "r": "0", "K": {"A": "10"}}]}
    assert dl.improvement_edges(g2) == {("x",): [], ("y",): [("x",)]}
    with pytest.raises(ValueError):
        dl.by_deadline(g, dl.kernel(g, "async_best"), {("x",): 1}, 0)
    with pytest.raises(ValueError):
        dl.long_run({0: {0: 1}}, {99: 1})


def test_survival_is_a_hazard_model():
    """Per-round ruin 1/2 at the only profile: survival through two rounds is 1/4 under the stated
    hazard model; the cost total counts both rounds, the before-ruin total 1 + 1/2."""
    g = {"players": ["A"], "actions": {"A": ["x"]},
         "profiles": [{"a": {"A": "x"}, "J": 1, "r": F(1, 2), "K": {"A": 0}}]}
    out = dl.by_deadline(g, dl.kernel(g, "async_best"), {("x",): 1}, 2)
    assert out["survival"] == F(1, 4) and out["expected_total_J"] == 2 and out["expected_J_before_ruin"] == F(3, 2)


def test_long_acyclic_chain_and_bad_hazard():
    """A strictly improving chain of 1010 profiles is acyclic and must not overflow the stack; a ruin
    probability outside [0, 1] is refused."""
    import pytest
    n = 1010
    game = {"players": ["A"], "actions": {"A": [str(i) for i in range(n)]},
            "profiles": [{"a": {"A": str(i)}, "J": 0, "r": 0, "K": {"A": n - i}} for i in range(n)]}
    assert dl.has_improvement_cycle(game) is False
    bad = {"players": ["A"], "actions": {"A": ["0"]}, "profiles": [{"a": {"A": "0"}, "J": 0, "r": 2, "K": {"A": 0}}]}
    with pytest.raises(ValueError):
        dl.by_deadline(bad, {("0",): F(1)}, {("0",): F(1)}, 2)
