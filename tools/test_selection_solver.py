"""Sum-product selection: exact rationals, float log-space, the 60-pair band, finite time.

Run: python3 -m pytest -q tools/test_selection_solver.py
     python3 -m unittest tools.test_selection_solver
"""
from __future__ import annotations

import math
import os
import sys
import unittest
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import selection_solver as S  # noqa: E402


def _assert_close_hist(test, a, b, tol=1e-12):
    keys = set(a) | set(b)
    for k in keys:
        x, y = a.get(k, 0.0), b.get(k, 0.0)
        scale = max(1.0, abs(x), abs(y))
        test.assertLess(abs(x - y) / scale, tol, f"cost {k}: {x} vs {y}")


class MatchingAgreement(unittest.TestCase):
    def test_matching4_exact_agrees_with_brute_force(self):
        factors = S.matching(4)
        ve, br = S.solve(factors, "ln2"), S.brute(factors, "ln2")
        self.assertEqual(ve.total_weight(), br.total_weight())
        self.assertEqual(ve.total_weight(), F(3, 4) ** 4)
        self.assertEqual(ve.odds("B", "A"), br.odds("B", "A"))
        self.assertEqual(ve.odds(), F(1, 2))
        self.assertEqual(ve.mean_cost(), br.mean_cost())
        self.assertEqual(ve.mean_cost(), F(4, 3))
        self.assertEqual(ve.cost_weights(), br.cost_weights())
        self.assertEqual(ve.cost_weights("A"), br.cost_weights("A"))
        self.assertEqual(ve.cost_weights("B"), br.cost_weights("B"))
        # Chain factors are 1, so the histogram is the binomial weight, split 2:1.
        for k in range(5):
            piece = F(math.comb(4, k), 2 ** (4 + k))
            self.assertEqual(ve.cost_weights()[k], piece)
            self.assertEqual(ve.cost_weights("A")[k], F(2, 3) * piece)
            self.assertEqual(ve.cost_weights("B")[k], F(1, 3) * piece)

    def test_matching4_float_logspace_agrees_with_brute_force(self):
        factors = S.matching(4)
        beta = math.log(2)
        ve, br = S.solve(factors, beta), S.brute(factors, beta)
        self.assertTrue(ve.log and br.log)
        self.assertAlmostEqual(ve.total_weight(), br.total_weight(), delta=1e-12)
        self.assertAlmostEqual(ve.odds(), br.odds(), delta=1e-12)
        self.assertAlmostEqual(ve.mean_cost(), br.mean_cost(), delta=1e-12)
        _assert_close_hist(self, ve.cost_weights(), br.cost_weights())
        _assert_close_hist(self, ve.cost_weights("A"), br.cost_weights("A"))
        # Float log-space also matches the exact histogram well inside 1e-12 relative.
        exact = S.solve(factors, "ln2")
        _assert_close_hist(self, ve.cost_weights(), {c: float(w) for c, w in exact.cost_weights().items()})
        self.assertAlmostEqual(ve.total_weight(), float(F(3, 4) ** 4), delta=1e-12)

    def test_coupled_pair_exact_and_float(self):
        # Overlapping costs, so a missed convolution cannot hide behind a factor of 1.
        factors = [
            S.Factor(("x", "y"), {
                (0, 0): (0, F(1, 2)),
                (0, 1): (2, F(1, 3)),
                (1, 0): (3, F(1, 3)),
                (1, 1): (4, F(1, 6)),
            }),
            S.Factor(("a",), {("A",): (1, F(1, 4)), ("B",): (0, F(3, 4))}),
        ]
        for beta in ("ln2", math.log(2)):
            ve, br = S.solve(factors, beta), S.brute(factors, beta)
            if beta == "ln2":
                self.assertEqual(ve.cost_weights(), br.cost_weights())
                self.assertEqual(ve.odds(), br.odds())
                self.assertEqual(ve.total_weight(), br.total_weight())
            else:
                _assert_close_hist(self, ve.cost_weights(), br.cost_weights())
                self.assertAlmostEqual(ve.odds(), br.odds(), delta=1e-12)

    def test_dominated_cells_are_kept(self):
        # design_solver.prune would drop every cost-2 row. The population must not.
        ve = S.solve(S.reversal(), "ln2")
        self.assertEqual(ve.odds(), F(2))
        self.assertEqual(set(ve.cost_weights("B")), {2})
        self.assertGreater(ve.cost_weights("B")[2], 0)


class Reversal(unittest.TestCase):
    def test_exact_odds_at_ln2_ln4_ln8(self):
        factors = S.reversal()
        expect = {1: F(2), 2: F(1), 3: F(1, 2)}
        for k, want in expect.items():
            got = S.solve(factors, ("ln2", k)).odds()
            self.assertEqual(got, want)
            beta = k * math.log(2)
            floated = S.solve(factors, beta)
            self.assertLess(abs(math.log(floated.odds()) - (math.log(4) - beta)), 1e-12)
            # log(odds) = log(M_B/M_A) - beta * (J*_B - J*_A) = log 4 - beta.
            self.assertLess(abs(math.log(float(got)) - (math.log(4) - beta)), 1e-12)
        # At k = 2, log(M_B/M_A) = beta * Delta. Minimum free energy permits the tie.
        tied = S.solve(factors, ("ln2", 2))
        self.assertEqual(tied.odds(), F(1))
        self.assertAlmostEqual(tied.free_energy("A"), tied.free_energy("B"), delta=1e-12)

    def test_mu_scale_cancels_in_the_ratio(self):
        scaled = S.Factor(("a", "s"), {
            ("A", 0): (1, F(7, 5)),
            **{("B", s): (2, F(7, 5)) for s in range(4)},
        })
        plain = S.solve(S.reversal(), "ln2")
        moved = S.solve([scaled], "ln2")
        self.assertEqual(moved.odds(), plain.odds())
        self.assertEqual(moved.odds(), F(2))
        self.assertEqual(moved.total_weight(), 7 * plain.total_weight())

    def test_free_energy_odds(self):
        result = S.solve(S.reversal(), "ln2")
        gap = result.free_energy("B") - result.free_energy("A")
        self.assertAlmostEqual(math.exp(-result.beta * gap), float(result.odds()), delta=1e-12)


class SixtyPairs(unittest.TestCase):
    def test_weight_odds_mean_old_band_and_coverage(self):
        result = S.solve(S.matching(60), "ln2")
        self.assertEqual(result.total_weight(), F(3, 4) ** 60)
        self.assertEqual(result.odds(), F(1, 2))
        self.assertEqual(result.mean_cost(), 20)
        # Independent binomial check: weight of cost k is C(60,k) / 2^(60+k).
        weights = result.cost_weights()
        self.assertEqual(set(weights), set(range(61)))
        for k in (0, 1, 14, 20, 29, 60):
            self.assertEqual(weights[k], F(math.comb(60, k), 2 ** (60 + k)))
        mass = result.mass_at_most(14)
        # Binomial(60, 1/3) cdf at 14. 10/ln 2 = 14.426..., so integer costs <= 14
        # are the old absolute band when beta = ln 2 and the minimum cost is 0.
        num = sum(math.comb(60, k) * 2 ** (60 - k) for k in range(15))
        self.assertEqual(mass, F(num, 3 ** 60))
        self.assertEqual(round(100 * float(mass), 3), 6.296)
        self.assertEqual(result.band(F(99, 100)), 29)
        self.assertEqual(result.band(), 29)  # default quantile 0.99
        self.assertLess(result.mass_at_most(28), F(99, 100))
        self.assertGreaterEqual(result.mass_at_most(29), F(99, 100))


class WorseClass(unittest.TestCase):
    def test_two_to_the_20_outside_the_old_band(self):
        result = S.solve(S.worse_class_multiplicity(), beta=1.0)
        odds = result.odds()
        self.assertAlmostEqual(odds, (2 ** 20) * math.exp(-11), delta=1e-8)
        mass = odds / (1.0 + odds)
        self.assertEqual(round(100 * mass, 3), 94.598)
        # Every worse-class state sits at excess 11 > 10, outside the old 10/beta band.
        self.assertEqual(result.band(0.99), 11)
        self.assertLess(result.mass_at_most(10), 0.06)
        self.assertAlmostEqual(result.mass_at_most(10), 1.0 / (1.0 + (2 ** 20) * math.exp(-11)), delta=1e-12)
        gap = result.free_energy("B") - result.free_energy("A")
        self.assertAlmostEqual(math.exp(-gap), odds, delta=1e-8)
        # log(M_B/M_A) = 20 ln 2 > 11 = beta * Delta, so the worse class wins.
        self.assertGreater(20 * math.log(2), 11)


class Uniformization(unittest.TestCase):
    def test_two_state_closed_form(self):
        Q = [[-2.0, 2.0], [1.0, -1.0]]
        v = S.uniformize(Q, 1.0, [1.0, 0.0])
        closed = 2.0 * (1.0 - math.exp(-3.0)) / 3.0
        self.assertLess(abs(v[1] - closed), 1e-12)
        self.assertLess(abs(sum(v) - 1.0), 1e-12)
        # Stationary distribution (1/3, 2/3) is invariant.
        held = S.uniformize(Q, 1.0, [1.0 / 3.0, 2.0 / 3.0])
        self.assertLess(abs(held[0] - 1.0 / 3.0), 1e-12)
        self.assertLess(abs(held[1] - 2.0 / 3.0), 1e-12)

    def test_deadline_odds_are_not_the_stationary_odds(self):
        Q = [[-2.0, 2.0], [1.0, -1.0]]
        records = [("A", 0), ("B", 1)]
        law = S.deadline_law(records, Q, 1.0, [1.0, 0.0])
        closed = 2.0 * (1.0 - math.exp(-3.0)) / 3.0
        self.assertLess(abs(law["occupation"][1] - closed), 1e-12)
        p_a = 1.0 - closed
        self.assertLess(abs(law["odds"] - closed / p_a), 1e-12)
        self.assertNotAlmostEqual(law["odds"], 2.0, delta=1e-3)  # stationary odds would be 2
        self.assertEqual(law["band"], 1)  # P(B) is about 0.63, so the 0.99 band reaches cost 1


class AuditFixes(unittest.TestCase):
    def test_band_is_excess_and_invariant_under_cost_shift(self):
        # P(cost = 1) = 1/(1+e^{-3}) ≈ 0.953 < 0.99, so the 0.99 excess is 3, not the absolute cost 4.
        low = S.solve([S.Factor(("a",), {("A",): (1, 1), ("B",): (4, 1)})], beta=1.0)
        high = S.solve([S.Factor(("a",), {("A",): (6, 1), ("B",): (9, 1)})], beta=1.0)
        self.assertEqual(low.band(), 3)
        self.assertEqual(high.band(), low.band())
        self.assertEqual(low.band(0.5), 0)  # the cheaper state already holds more than half the mass

        def menu(shift):
            return [S.Factor(("a",), {("A",): (shift, F(1, 2)), ("B",): (shift + 3, F(1, 2))})]

        base = S.solve(menu(0), "ln2")
        moved = S.solve(menu(5), "ln2")
        self.assertEqual(base.band(), 3)
        self.assertEqual(moved.band(), base.band())
        self.assertEqual(moved.mean_cost() - base.mean_cost(), 5)

    def test_float_band_matches_exact_at_full_coverage_and_cost_shift(self):
        # Same beta = ln 2. Exact band(1) is the whole support, 60. Float used to
        # report 0: the tail 2^{-60} is positive but smaller than an ulp of the sum.
        def gap(shift):
            return [S.Factor(("a",), {("A",): (shift, 1), ("B",): (shift + 60, 1)})]

        exact = S.solve(gap(0), "ln2")
        floated = S.solve(gap(0), math.log(2))
        self.assertEqual(exact.band(1), 60)
        self.assertEqual(floated.band(1), 60)
        self.assertEqual(S.solve(gap(1000), math.log(2)).band(1), 60)
        # Sixty pairs at the same beta: float full coverage used to stop at 51.
        pairs_e = S.solve(S.matching(60), "ln2")
        pairs_f = S.solve(S.matching(60), math.log(2))
        self.assertEqual(pairs_e.band(1), 60)
        self.assertEqual(pairs_f.band(1), 60)

    def test_float_gibbs_is_shift_invariant(self):
        beta = 1.0
        base = S.accessibility_gibbs({0: 1, 1: 1}, {0: 0, 1: 1}, beta)
        shifted = S.accessibility_gibbs({0: 1, 1: 1}, {0: 1000, 1: 1001}, beta)
        self.assertAlmostEqual(base[0], shifted[0], delta=1e-12)
        self.assertAlmostEqual(base[1], shifted[1], delta=1e-12)
        self.assertAlmostEqual(base[0], 1.0 / (1.0 + math.exp(-1.0)), delta=1e-12)
        # A representable tail stays put under +1000 as well.
        tail = S.accessibility_gibbs({"A": 1, "B": 1}, {"A": 0, "B": 60}, math.log(2))
        tail_shift = S.accessibility_gibbs({"A": 1, "B": 1}, {"A": 1000, "B": 1060}, math.log(2))
        self.assertAlmostEqual(tail["B"], tail_shift["B"], delta=1e-18)
        self.assertGreater(tail["B"], 0.0)

    def test_float_large_costs_do_not_underflow(self):
        result = S.solve([S.Factor(("a",), {("A",): (1200, 1), ("B",): (1201, 1)})], beta=1.0)
        self.assertAlmostEqual(result.odds(), math.exp(-1.0), delta=1e-12)
        self.assertEqual(result.band(), 1)
        share = math.exp(-1.0) / (1.0 + math.exp(-1.0))
        self.assertAlmostEqual(result.mean_cost(), 1200.0 + share, delta=1e-9)
        self.assertAlmostEqual(result.mass_at_most(1200), 1.0 - share, delta=1e-12)

    def test_uniformize_long_horizon(self):
        Q = [[-2.0, 2.0], [1.0, -1.0]]
        v = S.uniformize(Q, 400.0, [1.0, 0.0])
        self.assertAlmostEqual(v[0], 1.0 / 3.0, delta=1e-9)
        self.assertAlmostEqual(v[1], 2.0 / 3.0, delta=1e-9)
        self.assertGreater(sum(v), 0.5)

    def test_exact_fractional_costs_are_not_truncated(self):
        # int(1/2) == 0 and int(3/2) == 1 would keep the gap, but the mean would become 1/3.
        # The rational weights are 2^{-1/2} and 2^{-3/2}; their ratio is 1/2 and the mean is 5/6.
        result = S.solve([S.Factor(("a", "s"), {
            ("A", 0): (F(1, 2), 1),
            ("B", 0): (F(3, 2), 1),
        })], "ln2")
        brute = S.brute([S.Factor(("a", "s"), {
            ("A", 0): (F(1, 2), 1),
            ("B", 0): (F(3, 2), 1),
        })], "ln2")
        self.assertEqual(result.odds(), F(1, 2))
        self.assertEqual(brute.odds(), F(1, 2))
        self.assertEqual(result.mean_cost(), F(5, 6))
        self.assertEqual(result.band(), 1)
        self.assertEqual(result.band(), brute.band())
        # Exponent difference 1/6 is not an integer, so 2 to that power is irrational.
        with self.assertRaises(ValueError) as caught:
            S.solve([S.Factor(("a",), {("A",): (F(1, 3), 1), ("B",): (F(1, 2), 1)})], "ln2").odds()
        self.assertIn("irrational", str(caught.exception))


class Nonreversible(unittest.TestCase):
    def test_tree_formula_breaks_gibbs_form(self):
        # N = 2, alpha = ln 2, costs (0, 0, 1). Proposal rates 3 along 0→1→2→0
        # and 1 on the reverse edges. The proposal is a circulation: no mu has
        # detailed balance (3*3*3 != 1*1*1). Fixation at N = 2 is r_j / (r_i + r_j).
        rates = {
            (0, 1): F(3, 2),
            (0, 2): F(1, 3),
            (1, 0): F(1, 2),
            (1, 2): F(1, 1),
            (2, 0): F(2, 1),
            (2, 1): F(2, 3),
        }
        tree = S.stationary_tree(rates)
        balance = S.stationary_balance(rates)
        self.assertEqual(tree, balance)
        self.assertEqual(tree, {0: F(15, 43), 1: F(19, 43), 2: F(9, 43)})
        # Neutral stationary is uniform. Reweighting it by exp(-ln2 * J) is not the chain.
        neutral = S.stationary_balance({
            (0, 1): 3, (0, 2): 1, (1, 2): 3, (1, 0): 1, (2, 0): 3, (2, 1): 1,
        })
        self.assertEqual(neutral, {0: F(1, 3), 1: F(1, 3), 2: F(1, 3)})
        gibbs = S.accessibility_gibbs(neutral, {0: 0, 1: 0, 2: 1}, "ln2")
        self.assertEqual(gibbs, {0: F(2, 5), 1: F(2, 5), 2: F(1, 5)})
        self.assertNotEqual(tree, gibbs)


if __name__ == "__main__":
    unittest.main()
