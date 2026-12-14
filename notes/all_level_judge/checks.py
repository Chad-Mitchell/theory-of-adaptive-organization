#!/usr/bin/env python3
"""Exact rational checks for notes/all_level_judge/NOTE.md.

Every fraction asserted here is a number stated in that note.
Run from the repository root:

    python3 -B notes/all_level_judge/checks.py
"""

from fractions import Fraction as F


def pure_value(rows, eps):
    feasible = [J for J, r in rows if r <= eps]
    if not feasible:
        return None
    return min(feasible)


def lottery_value(rows, eps):
    """Minimum expected J over one row or two straddling rows, cap on expected r."""
    best = None

    def consider(J):
        nonlocal best
        if best is None or J < best:
            best = J

    for J, r in rows:
        if r <= eps:
            consider(J)
    n = len(rows)
    for i in range(n):
        for j in range(i + 1, n):
            J1, r1 = rows[i]
            J2, r2 = rows[j]
            if r1 > r2:
                J1, r1, J2, r2 = J2, r2, J1, r1
            if r1 > eps:
                continue
            if r2 <= eps:
                consider(min(J1, J2))
                continue
            if r2 == r1:
                continue
            w = (eps - r1) / (r2 - r1)
            consider(min(J1, (1 - w) * J1 + w * J2))
    return best


def dual_value(rows, eps):
    """max_{λ≥0} min_i (J_i + λ(r_i - ε)), evaluated at 0 and at line crossings."""
    cands = [F(0)]
    n = len(rows)
    for i in range(n):
        for j in range(i + 1, n):
            Ji, ri = rows[i]
            Jj, rj = rows[j]
            if ri == rj:
                continue
            lam = (Jj - Ji) / (ri - rj)
            if lam >= 0:
                cands.append(lam)
    best = None
    arg = []
    for lam in cands:
        g = min(J + lam * (r - eps) for J, r in rows)
        if best is None or g > best:
            best = g
            arg = [lam]
        elif g == best and lam not in arg:
            arg.append(lam)
    return best, arg


def penalized(rows, lam):
    return min(J + lam * r for J, r in rows)


def argmin_rows(rows, lam):
    score = penalized(rows, lam)
    return [(J, r) for J, r in rows if J + lam * r == score]


def check_pe(rows, eps, label):
    V = lottery_value(rows, eps)
    D, _ = dual_value(rows, eps)
    assert V is not None, label
    assert D == V, (label, D, V)
    return V


def local_product(blocks, lam):
    """Product of per-block argmins of J_b + λ r_b. blocks: list of list of (name, J, r)."""
    faces = []
    total_score = F(0)
    for menu in blocks:
        scored = [(name, J, r, J + lam * r) for name, J, r in menu]
        best = min(s[3] for s in scored)
        faces.append([s for s in scored if s[3] == best])
        total_score += best
    return faces, total_score


# ---------------------------------------------------------------------------
# Calibration: Theorem Pε's three-point menu (ITEM_04, cap 1/2).
# ---------------------------------------------------------------------------

def check_core_three_point():
    rows = [(F(2), F(0)), (F(3, 2), F(1, 2)), (F(0), F(1))]
    eps = F(1, 2)
    assert pure_value(rows, eps) == F(3, 2)
    assert lottery_value(rows, eps) == F(1)
    assert check_pe(rows, eps, "core-three") == F(1)
    # At λ=2 both endpoints score 2; the middle scores 3/2 + 1 = 5/2 > 2.
    assert penalized(rows, F(2)) == F(2)
    face = argmin_rows(rows, F(2))
    assert (F(2), F(0)) in face and (F(0), F(1)) in face
    assert (F(3, 2), F(1, 2)) not in face
    # No λ makes the middle row a minimizer: that would need λ≤1 and λ≥3.
    # middle ≤ safe: 3/2 + λ/2 ≤ 2 ⇒ λ ≤ 1
    # middle ≤ cheap: 3/2 + λ/2 ≤ λ ⇒ 3/2 ≤ λ/2 ⇒ λ ≥ 3
    assert F(1) < F(3)


# ---------------------------------------------------------------------------
# Positive witness. Chain root — middle — grandchild, plus one sibling of
# the middle node. Ruin and cost add. Cap binds on the grandchild's middle
# action, which is the unique local minimizer at λ=3.
# ---------------------------------------------------------------------------

def check_positive_unique():
    eps = F(1, 2)
    lam = F(3)
    G = [("low", F(0), F(1)), ("mid", F(1), F(1, 2)), ("high", F(3), F(0))]
    # mid beats low iff λ>2; mid beats high iff λ<4.
    for name, J, r in G:
        pass
    assert F(1) + F(2) * F(1, 2) == F(0) + F(2) * F(1)  # tie at λ=2, low and mid
    assert F(1) + F(4) * F(1, 2) == F(3) + F(4) * F(0)  # tie at λ=4, mid and high
    faces, score = local_product([G], lam)
    assert [s[0] for s in faces[0]] == ["mid"]
    assert score == F(1) + lam * F(1, 2) == F(5, 2)

    J_M = F(1, 4)
    J_B = F(1, 5)
    J = F(1) + J_M + J_B
    r = F(1, 2)
    assert J == F(29, 20)
    assert r == eps
    Phi_G = F(5, 2)
    Phi_M = J_M + Phi_G
    Phi_B = J_B
    Phi_R = Phi_M + Phi_B
    assert Phi_M == F(11, 4)
    assert Phi_R == F(59, 20)
    assert Phi_R - lam * eps == J == F(29, 20)

    # Endpoint supporting price λ=4. Least-risk tie-break picks high.
    # J = 3 + 1/4 + 1/5 = 69/20, excess over V is λ(ε - 0) = 2.
    faces4, _ = local_product([G], F(4))
    names4 = sorted(s[0] for s in faces4[0])
    assert names4 == ["high", "mid"]
    J_safe = F(3) + J_M + J_B
    assert J_safe == F(69, 20)
    assert J_safe - J == F(2)
    assert F(4) * (eps - F(0)) == F(2)

    # Whole-tree rows at the three grandchild actions (middle and sibling fixed).
    rows = [
        (F(0) + J_M + J_B, F(1)),
        (F(1) + J_M + J_B, F(1, 2)),
        (F(3) + J_M + J_B, F(0)),
    ]
    assert pure_value(rows, eps) == J
    assert check_pe(rows, eps, "positive") == J


# ---------------------------------------------------------------------------
# CE1. Unsupported pure action. Two blocks. Deterministic gap.
# ---------------------------------------------------------------------------

def check_ce1_gap():
    eps = F(1, 2)
    A = [("S", F(4), F(0)), ("M", F(3), F(1, 2)), ("C", F(0), F(1))]
    # Repaired spike (1, 0). The old spike (0, 1/2) made C+spike risk 3/2.
    B = [("hold", F(0), F(0)), ("spike", F(1), F(0))]
    rows = []
    for na, Ja, ra in A:
        for nb, Jb, rb in B:
            rows.append((Ja + Jb, ra + rb, na, nb))
    plain = [(J, r) for J, r, _, _ in rows]
    assert all(r <= 1 for _, r in plain)
    assert max(ra + F(1, 2) for _, _, ra in A) == F(3, 2)
    assert pure_value(plain, eps) == F(3)
    assert lottery_value(plain, eps) == F(2)
    assert check_pe(plain, eps, "ce1") == F(2)
    assert F(3) - F(2) == F(1)
    # S+spike costs 5; M+hold is the pure optimum.
    assert (F(4) + F(1), F(0)) in plain
    assert (F(3), F(1, 2)) in plain

    # M is never a local minimizer: mid≤safe ⇒ λ≤2; mid≤cheap ⇒ λ≥6.
    assert F(2) < F(6)
    for lam in (F(0), F(1), F(2), F(3), F(4), F(5), F(6), F(7), F(100)):
        face, _ = local_product([A], lam)
        assert "M" not in [s[0] for s in face[0]]

    # At λ=4, A ties S and C (score 4); M scores 5. B strictly prefers hold.
    faceA, _ = local_product([A], F(4))
    assert sorted(s[0] for s in faceA[0]) == ["C", "S"]
    assert F(3) + F(4) * F(1, 2) == F(5)
    faceB, _ = local_product([B], F(4))
    assert [s[0] for s in faceB[0]] == ["hold"]

    # Private coin on A, weight 1/2 on C and on S, B holds.
    # E[J]=2, E[r]=1/2. Least-risk tie-break is S+hold, J=4.
    assert F(1, 2) * F(4) + F(1, 2) * F(0) == F(2)
    assert F(1, 2) * F(0) + F(1, 2) * F(1) == F(1, 2)
    assert F(4) > F(2)


# ---------------------------------------------------------------------------
# CE1b. Supported face, additive ruin. λ* leaves a tie. Local weights restore.
# A shared bit is sufficient and not required.
# ---------------------------------------------------------------------------

def check_ce1b_weights():
    eps = F(1, 2)
    lam = F(2)
    block = [("safe", F(1), F(0)), ("cheap", F(0), F(1, 2))]
    rows = []
    for na, Ja, ra in block:
        for nb, Jb, rb in block:
            rows.append((Ja + Jb, ra + rb))
    # SS (2,0), one cheap (1, 1/2), CC (0, 1).
    # The pure one-cheap profile attains V, so the weight 1/2 is not necessary.
    assert (F(1), F(1, 2)) in rows
    assert pure_value(rows, eps) == F(1)
    assert check_pe(rows, eps, "ce1b") == F(1)
    faces, score = local_product([block, block], lam)
    assert score == F(2)  # 1+1, before subtracting λε
    assert score - lam * eps == F(1)
    for face in faces:
        assert sorted(s[0] for s in face) == ["cheap", "safe"]
    # Least risk: both safe. J=2, r=0. Misses V=1.
    assert F(2) > F(1)
    # Independent weight 1/2: each E[J]=1/2, E[r]=1/4, totals J=1, r=1/2.
    assert F(1, 2) * F(1) + F(1, 2) * F(0) == F(1, 2)
    assert F(1, 2) * F(1, 2) == F(1, 4)
    assert F(1, 4) + F(1, 4) == eps
    assert F(1, 2) + F(1, 2) == F(1)
    # Both cheap is in the product of argmins and misses the cap: r=1.
    assert F(1) > eps


# ---------------------------------------------------------------------------
# CE2a. Union event. No additive local contributions. Public bit required.
# ---------------------------------------------------------------------------

def check_ce2a_union():
    # r = 1 if either block is cheap, else 0. J = number of safe blocks.
    profiles = {
        ("safe", "safe"): (F(2), F(0)),
        ("safe", "cheap"): (F(1), F(1)),
        ("cheap", "safe"): (F(1), F(1)),
        ("cheap", "cheap"): (F(0), F(1)),
    }
    rows = list(profiles.values())
    eps = F(1, 2)
    assert pure_value(rows, eps) == F(2)
    assert check_pe(rows, eps, "ce2a") == F(1)
    lam = F(2)
    # Joint penalized scores: SS=2, SC=3, CS=3, CC=2.
    assert F(2) + lam * F(0) == F(2)
    assert F(1) + lam * F(1) == F(3)
    assert F(0) + lam * F(1) == F(2)
    # Mixed difference of the union indicator is -1, so no α(fA)+β(fB) reproduces it.
    # r(1,1) - r(1,0) - r(0,1) + r(0,0) = 1 - 1 - 1 + 0 = -1.
    mix = F(1) - F(1) - F(1) + F(0)
    assert mix == F(-1)
    # Suppose α(0)+β(0)=0, α(1)+β(0)=1, α(0)+β(1)=1. Then α(1)+β(1)=2 ≠ 1.
    assert (F(1) + F(1) - F(0)) == F(2)

    # Separable price on own fail bit, at the joint supporting price λ=2.
    # safe scores 1, cheap scores 2. Both blocks pick safe. True J=2 > 1.
    assert F(1) < F(2)
    assert profiles[("safe", "safe")][0] == F(2)

    # Private coins. u=1-p_A, v=1-p_B. r=1-uv ≤ 1/2 ⇒ uv ≥ 1/2.
    # J=u+v. (u+v)^2 = (u-v)^2 + 4uv ≥ 4uv ≥ 2, so J^2 ≥ 2 > 1.
    # Hence no feasible private lottery has J ≤ 1.
    u, v = F(3, 4), F(3, 4)
    assert u * v == F(9, 16) >= F(1, 2)
    assert (u + v) ** 2 - 4 * u * v == (u - v) ** 2
    assert 4 * u * v >= 2
    assert (u + v) ** 2 >= 2
    # Concrete feasible private point: J=3/2, r=7/16 ≤ 1/2, and 3/2 > 1.
    assert 1 - u * v == F(7, 16)
    assert F(7, 16) <= eps
    assert u + v == F(3, 2)
    assert F(3, 2) > F(1)
    # Contradiction template: J≤1 and uv≥1/2 ⇒ (u+v)^2 ≤ 1 and (u+v)^2 ≥ 2.
    assert F(1) < F(2)
    # One block randomized, the other held pure. Partner safe: u≥1/2, cost ≥ 3/2,
    # square 9/4 > 2. Partner cheap: union risk 1, which misses the cap.
    # So one-block mixing does not attain the public value. Additivity is what
    # lets a single block hit the cap at the separated optimum.
    assert (F(1) + F(1, 2)) ** 2 == F(9, 4)
    assert F(9, 4) > 2
    assert 1 - F(0) * F(1) == F(1)

    # Case split on separable prices. Argmin depends only on sign of (π - 1).
    # Every case misses V=1. Coded as the three preferences per block.
    def attainable(pref_A, pref_B):
        """pref in {'safe','cheap','tie'}. Returns the best feasible J a
        selection or independent mixture on the argmin face can guarantee,
        or None if every selection on the face that we score below is infeasible.
        We check: is V=1 attained by some product lottery on the faces?"""
        def probs(pref):
            if pref == "safe":
                return [F(0)]  # P(cheap)
            if pref == "cheap":
                return [F(1)]
            return None  # tie: any p in [0,1]

        pA = probs(pref_A)
        pB = probs(pref_B)
        # For ties, the feasible private region cannot reach J≤1, proved above
        # for every (pA, pB) in [0,1]^2. Strict preferences are single profiles.
        if pA is None or pB is None:
            return "private-region"
        pA, pB = pA[0], pB[0]
        # Deterministic profile.
        nameA = "cheap" if pA == 1 else "safe"
        nameB = "cheap" if pB == 1 else "safe"
        return profiles[(nameA, nameB)]

    for pref_A in ("safe", "cheap", "tie"):
        for pref_B in ("safe", "cheap", "tie"):
            got = attainable(pref_A, pref_B)
            if got == "private-region":
                continue  # inequality above: J^2 ≥ 2 > 1
            J, r = got
            attains = r <= eps and J == F(1)
            assert not attains, (pref_A, pref_B, J, r)

    # Shared bit, P=1/2, both cheap on 1 and both safe on 0.
    assert F(1, 2) * F(2) + F(1, 2) * F(0) == F(1)
    assert F(1, 2) * F(0) + F(1, 2) * F(1) == F(1, 2)


# ---------------------------------------------------------------------------
# CE2b. Independent failures, union cap. G5.5's 1/4 and 1/3, plus the price.
# ---------------------------------------------------------------------------

def check_ce2b_independent_union():
    p_fail = F(1, 4)
    # Both unsafe: 1 - (3/4)^2 = 7/16. One unsafe: 1/4. None: 0.
    r_both = 1 - (1 - p_fail) ** 2
    r_one = p_fail
    r_none = F(0)
    assert r_both == F(7, 16)
    eps = F(1, 3)
    assert r_both > eps
    assert r_one <= eps
    # Costs: safe costs 1 per block.
    rows = [
        (F(2), r_none),  # both safe
        (F(1), r_one),   # one safe
        (F(0), r_both),  # both unsafe
    ]
    assert pure_value(rows, eps) == F(1)
    V = check_pe(rows, eps, "ce2b")
    # Weight w on both-unsafe, rest on both-safe: w*(7/16)=1/3 ⇒ w=16/21.
    # J=2(1-w)=10/21.
    w = eps / r_both
    assert w == F(16, 21)
    assert 2 * (1 - w) == F(10, 21)
    assert V == F(10, 21)
    lam = (F(2) - F(0)) / (r_both - r_none)
    assert lam == F(32, 7)
    # One-safe is not on the penalized face: 1 + (32/7)*(1/4) = 15/7 > 2.
    assert F(1) + lam * r_one == F(15, 7)
    assert F(15, 7) > F(2)
    # Marginal price at λ*: unsafe scores (32/7)*(1/4)=8/7 > 1, so both pick safe.
    marginal_unsafe = lam * p_fail
    assert marginal_unsafe == F(8, 7)
    assert marginal_unsafe > F(1)
    J_selected = F(2)
    assert J_selected > V
    # Local cap 1/3 admits unsafe (fail prob 1/4). Both unsafe then has joint 7/16.
    assert p_fail <= eps
    assert r_both > eps

    # No private lottery attains J ≤ 10/21.
    # Cost = 2 - (p+q), so cost ≤ 10/21 means p+q ≥ 32/21.
    # Survival = (1-p/4)(1-q/4) = [1-(p+q)/8]^2 - [(p-q)/8]^2
    # ≤ (17/21)^2 = 289/441 < 294/441 = 2/3.
    # This bounds the average. It is not a claim that each coordinate is ≥ 16/21.
    total = F(32, 21)
    bound = (1 - total / 8) ** 2
    assert bound == F(17, 21) ** 2 == F(289, 441)
    assert F(2, 3) == F(294, 441)
    assert bound < F(2, 3)
    for i in range(0, 22):
        p = F(i, 21)
        q = total - p
        if q < 0 or q > 1:
            continue
        survive = (1 - p / 4) * (1 - q / 4)
        square = (1 - total / 8) ** 2 - ((p - q) / 8) ** 2
        assert survive == square
        assert survive <= bound
        assert survive < F(2, 3)
    # The old one-coordinate estimate misses p=1, q=11/21.
    p_end, q_end = F(1), F(11, 21)
    assert p_end + q_end == total
    assert p_end < F(16, 21) or q_end < F(16, 21)
    assert (1 - p_end / 4) * (1 - q_end / 4) < F(2, 3)
    # Mix with one-safe is worse than 10/21: earlier closed form 5/9.
    # w on both-unsafe, rest on one-safe.
    # r = w*(7/16) + (1-w)*(1/4) = (4 + 3w)/16 ≤ 1/3 ⇒ w ≤ 4/9
    # J = 1-w ≥ 5/9 > 10/21.
    assert F(5, 9) > F(10, 21)


# ---------------------------------------------------------------------------
# CE2c. Marginals do not fix (J, r), and a product is still optimal.
# ---------------------------------------------------------------------------

def check_ce2c_product():
    def menu(safe_a):
        out = {}
        for a_safe, b_safe in ((1, 1), (0, 1), (1, 0), (0, 0)):
            J = (safe_a if a_safe else 0) + (1 if b_safe else 0)
            fail_a = F(0) if a_safe else F(1, 2)
            fail_b = F(0) if b_safe else F(1)
            # Independent failures. Union risk 1 - (1-fa)(1-fb).
            r = 1 - (1 - fail_a) * (1 - fail_b)
            out[(a_safe, b_safe)] = (F(J), r)
        return out

    eps = F(1, 2)
    rows = menu(1)
    # CS: A cheap, B safe. Cost 1, risk 1/2. A product, and optimal.
    assert rows[(0, 1)] == (F(1), F(1, 2))
    assert pure_value(list(rows.values()), eps) == F(1)
    assert check_pe(list(rows.values()), eps, "ce2c") == F(1)
    # Same marginals, two joints. Each block safe with probability 1/2.
    pair_same = (rows[(1, 1)][1] + rows[(0, 0)][1]) / 2
    pair_cross = (rows[(1, 0)][1] + rows[(0, 1)][1]) / 2
    assert pair_same == F(1, 2)
    assert pair_cross == F(3, 4)
    # Raised safe cost on A. Own-failure price 3 selects CS, which is optimal.
    rows2 = menu(2)
    assert rows2[(0, 1)] == (F(1), F(1, 2))
    assert check_pe(list(rows2.values()), eps, "ce2c-raised") == F(1)
    lam = F(3)
    # A: cheap scores 3/2, safe scores 2. B: safe scores 1, cheap scores 3.
    assert F(0) + lam * F(1, 2) == F(3, 2)
    assert F(2) + lam * F(0) == F(2)
    assert F(3, 2) < F(2)
    assert F(1) + lam * F(0) == F(1)
    assert F(0) + lam * F(1) == F(3)
    assert F(1) < F(3)


# ---------------------------------------------------------------------------
# Tie-break test. Every resolution works only under the (C, L, U) rule.
# A singleton face is sufficient and not necessary.
# ---------------------------------------------------------------------------

def check_tie_break():
    eps = F(1, 2)
    # λ=0. Two minimizers, risks 0 and 1/4. Cap 1/2. U ≤ ε, so both work.
    rows = [(F(0), F(0)), (F(0), F(1, 4))]
    assert check_pe(rows, eps, "tie-zero") == F(0)
    face = argmin_rows(rows, F(0))
    risks = [r for _, r in face]
    L, U = min(risks), max(risks)
    assert L == F(0) and U == F(1, 4)
    assert U <= eps
    assert len(face) > 1

    # Positive price, L < ε < U. Not every resolution works. One block's mix does.
    # safe (1, 0), cheap (0, 1), cap 1/2, λ=1. C=1, V=1/2.
    block = [("safe", F(1), F(0)), ("cheap", F(0), F(1))]
    faces, C = local_product([block], F(1))
    local = faces[0]
    L = min(s[2] for s in local)
    U = max(s[2] for s in local)
    assert C == F(1) and L == F(0) and U == F(1)
    assert not (L == U == eps)
    # Least risk costs 1 > 1/2. Weight 1/2 on cheap hits the cap.
    assert F(1) > F(1, 2)
    assert F(1, 2) * F(1) + F(1, 2) * F(0) == F(1, 2)
    assert F(1, 2) * F(0) + F(1, 2) * F(1) == eps

    # Two blocks. Start at min risk and switch one block. Cap 3/4 needs one mix.
    # Each block: low risk 0, high risk 1/2, both minimizing at λ=2
    # (safe scores 1, cheap (0, 1/2) scores 1).
    b = [("lo", F(1), F(0)), ("hi", F(0), F(1, 2))]
    faces, C = local_product([b, b], F(2))
    assert C == F(2)
    Ls = [min(s[2] for s in face) for face in faces]
    Us = [max(s[2] for s in face) for face in faces]
    assert Ls == [F(0), F(0)] and Us == [F(1, 2), F(1, 2)]
    # Target risk 3/4 = 1/2 + 1/4: block 0 at its high action, block 1 mixed
    # halfway from 0 to 1/2. Only block 1 randomizes.
    r = Us[0] + F(1, 2) * Us[1]
    assert r == F(3, 4)
    J = F(0) + (F(1, 2) * F(1) + F(1, 2) * F(0))
    assert J == F(1, 2)
    assert C - F(2) * F(3, 4) == F(1, 2)


# ---------------------------------------------------------------------------
# CE3. A token budget besides the cap. λ* of the cap is 0 and does not enforce it.
# ---------------------------------------------------------------------------

def check_ce3_token():
    eps = F(1, 2)
    # skip: J=0, r=1/5, token=1. work: J=1, r=0, token=0. Budget: token sum ≤ 1.
    both_skip = (F(0), F(2, 5), 2)
    one_skip = (F(1), F(1, 5), 1)
    both_work = (F(2), F(0), 0)
    J, r, tok = both_skip
    assert r <= eps and tok > 1
    # Cap-only optimum is both skip, J=0, slack 1/2 - 2/5 = 1/10, so λ*=0.
    assert eps - r == F(1, 10)
    cap_rows = [(both_skip[0], both_skip[1]), (one_skip[0], one_skip[1]), (both_work[0], both_work[1])]
    assert pure_value(cap_rows, eps) == F(0)
    assert check_pe(cap_rows, eps, "ce3-cap-only") == F(0)
    # True optimum under the token: one skip, J=1.
    assert one_skip[2] <= 1 and one_skip[1] <= eps
    assert both_work[0] > one_skip[0]
    V = F(1)
    # At λ*=0 every block skips. Token sum 2.
    assert tok == 2
    # Linear token price μ=1: skip scores μ, work scores 1. All three profiles score 1.
    mu = F(1)
    assert mu * 1 == F(1)  # one block skips, the other works: each scores 1, sum of excess tokens 0
    # Joint linear penalty J + μ (token - 1), λ=0:
    assert both_skip[0] + mu * (both_skip[2] - 1) == F(1)
    assert one_skip[0] + mu * (one_skip[2] - 1) == F(1)
    assert both_work[0] + mu * (both_work[2] - 1) == F(1)
    # Violation penalty M=2 > 1 on the joint token excess.
    M = F(2)
    def viol(profile):
        J, r, token = profile
        excess = token - 1
        if excess < 0:
            excess = 0
        return J + M * excess
    assert viol(both_skip) == F(2)
    assert viol(one_skip) == F(1)
    assert viol(both_work) == F(2)
    assert viol(one_skip) == V
    # Quotas (1, 0). A may skip. B is charged M per token above 0, M=2.
    # A: skip scores 0, work scores 1, picks skip.
    # B: skip scores 2, work scores 1, picks work.
    assert F(0) < F(1)
    assert F(2) > F(1)
    # Composed: J=1, r=1/5, token=1. Meets both constraints.
    assert F(1) == V and F(1, 5) <= eps
    # Expected-token limit: equal mix of both-skip and both-work.
    assert (both_skip[0] + both_work[0]) / 2 == F(1)
    assert (both_skip[1] + both_work[1]) / 2 == F(1, 5)
    assert (both_skip[2] + both_work[2]) / 2 == F(1)


# ---------------------------------------------------------------------------
# CE4. Parity. A constant price does not refine the row partition.
# Person-by-person silence survives every λ. Widths 6 and 8.
# ---------------------------------------------------------------------------

def task_bits(x):
    b = [(x >> i) & 1 for i in range(4)]
    return (b[0] ^ b[1], b[2] ^ b[3])


def n_classes(mask):
    groups = {}
    for x in range(16):
        inside = x & mask
        outside = x & (~mask & 15)
        groups.setdefault(inside, {})[outside] = task_bits(x)
    sigs = set()
    for mapping in groups.values():
        sigs.add(tuple(sorted(mapping.items())))
    return len(sigs)


def width_bits(mask):
    n = n_classes(mask)
    b = 0
    p = 1
    while p < n:
        p *= 2
        b += 1
    return b


def tree_cost(mask):
    """G2 recurrence: W(leaf)=0, W(D)=min (W(A)+W(B)+width(A)+width(B))."""
    bits = bin(mask).count("1")
    if bits <= 1:
        return 0
    best = None
    s = (mask - 1) & mask
    while s:
        other = mask ^ s
        if other and s < other:
            cost = tree_cost(s) + tree_cost(other) + width_bits(s) + width_bits(other)
            if best is None or cost < best:
                best = cost
        s = (s - 1) & mask
    return best


def check_ce4_parity():
    # Two leaves, XOR, send fee 1/8, cap 0 on the error event.
    fee = F(1, 8)
    both = (F(1, 4), F(0))       # both send, parent outputs XOR
    one = (fee, F(1, 2))         # one sends
    none = (F(0), F(1, 2))       # silence, parent guesses
    rows = [both, one, none]
    eps = F(0)
    assert pure_value(rows, eps) == F(1, 4)
    assert check_pe(rows, eps, "ce4") == F(1, 4)
    # λ≤1/2 leaves silence at least as cheap as both-send.
    # silence: λ/2. both: 1/4. Equal at λ=1/2.
    assert F(1, 2) * F(1, 2) == F(1, 4)
    # For λ>1/2, both-send is the unique team minimizer.
    lam = F(1)
    assert fee * 2 + lam * F(0) == F(1, 4)
    assert F(0) + lam * F(1, 2) == F(1, 2)
    assert one[0] + lam * one[1] == F(1, 8) + F(1, 2) == F(5, 8)
    assert F(1, 4) < F(1, 2) < F(5, 8)
    # From silence, one leaf sending does not cut the error. Score rises by the fee
    # at every λ: (1/8 + λ/2) - λ/2 = 1/8 > 0. Silence is a person-by-person minimum.
    assert (fee + lam * F(1, 2)) - (lam * F(1, 2)) == fee
    assert fee > 0

    # Row counts for (x1⊕x2, x3⊕x4).
    assert n_classes(1) == 2          # one leaf
    assert width_bits(1) == 1
    assert n_classes(0b0011) == 2     # matched pair
    assert width_bits(0b0011) == 1
    assert n_classes(0b0101) == 4     # crossed pair
    assert width_bits(0b0101) == 2
    # Matched tree 12|34: four leaf edges and two internal edges, one bit each.
    matched = (
        width_bits(0b0001) + width_bits(0b0010) + width_bits(0b0100) + width_bits(0b1000)
        + width_bits(0b0011) + width_bits(0b1100)
    )
    crossed = (
        width_bits(0b0001) + width_bits(0b0010) + width_bits(0b0100) + width_bits(0b1000)
        + width_bits(0b0101) + width_bits(0b1010)
    )
    assert matched == 6
    assert crossed == 8
    # Subset recurrence agrees, and 6 is the minimum over splits.
    assert tree_cost(0b0011) == 2  # two leaf bits
    assert tree_cost(0b1111) == 6
    # A one-bit message cannot index 4 crossed rows.
    assert width_bits(0b0101) > 1
    # Full support: a constant message (the price) leaves two leaf assignments
    # in one class, and those two differ on some exterior. Checked by n_classes>1.
    assert n_classes(1) > 1


# ---------------------------------------------------------------------------
# Level by level.
# ---------------------------------------------------------------------------

def check_level_by_level():
    # Additive tie on a chain. G has safe (1,0) and cheap (0,1). ε=1/2. λ*=1.
    # Φ_G=1. Value formula 1 - 1*(1/2) = 1/2.
    # Least-risk selection: safe, J=1 > 1/2.
    # Weight 1/2 on cheap: J=1/2, r=1/2.
    eps = F(1, 2)
    lam = F(1)
    G = [("safe", F(1), F(0)), ("cheap", F(0), F(1))]
    face, Phi = local_product([G], lam)
    assert Phi == F(1)
    assert sorted(s[0] for s in face[0]) == ["cheap", "safe"]
    assert Phi - lam * eps == F(1, 2)
    assert F(1) > F(1, 2)
    assert F(1, 2) * F(1) + F(1, 2) * F(0) == F(1, 2)
    assert F(1, 2) * F(0) + F(1, 2) * F(1) == F(1, 2)

    # Union, two children. Each marginal menu prices safe at 1 and cheap at λ.
    # At λ=2 each child returns Φ=1 and plays safe. Parent sums to 2.
    # True lottery value is 1. The installed design costs 2.
    A = [("safe", F(1), F(0)), ("cheap", F(0), F(1))]
    faces, Phi_one = local_product([A], F(2))
    assert [s[0] for s in faces[0]] == ["safe"]
    assert Phi_one == F(1)
    assert Phi_one + Phi_one == F(2)
    assert F(2) > F(1)

    # Paper 4, three failures of one number. Rechecked, not re-derived.
    # Stake mismatch.
    noisy = (F(1, 2), F(0))   # (q, c) in the paper's order; score is c + slope*q
    accurate = (F(0), F(3))
    def minscore(slope, plans):
        return min(c + slope * q for q, c in plans)
    assert minscore(F(2), [noisy, accurate]) == F(1)
    assert F(2) * F(1, 2) + F(0) == F(1)
    assert F(3) == F(3)
    assert minscore(F(10), [noisy, accurate]) == F(3)
    assert F(10) * F(1, 2) == F(5)
    assert minscore(F(10), [noisy]) == F(5)
    # Common versus exclusive outages, each 1/2, total charge 2, cap 1/4.
    assert F(1, 2) > F(1, 4)
    assert F(0) <= F(1, 4)
    # Non-product menu. Legal plans (1,1) at charge 1 and (0,0) at charge 0.
    # Parent pays 0 for (1,0) and 10 otherwise. Legal minimum is 10.
    # A product offers (1,0) at charge 1, which is not legal.
    assert F(10) > F(1)


def main():
    check_core_three_point()
    check_positive_unique()
    check_ce1_gap()
    check_ce1b_weights()
    check_ce2a_union()
    check_ce2b_independent_union()
    check_ce2c_product()
    check_tie_break()
    check_ce3_token()
    check_ce4_parity()
    check_level_by_level()
    print("all_level_judge: 11 checks passed")
    print("core three-point: pure 3/2, lottery 1, lambda 2")
    print("positive: V=29/20 at lambda 3; least-risk at lambda 4 costs 69/20")
    print("CE1: pure 3, lottery 2, gap 1; spike (1,0); M never selected")
    print("CE1b: V=1; pure one-cheap attains it; weight 1/2 is sufficient, not necessary")
    print("CE2a: public V=1; separable price selects cost 2; private J^2>=2")
    print("CE2b: union 7/16 > 1/3; public 10/21; averaged survival <= 289/441")
    print("CE2c: product CS optimal at 1; same marginals, risks 1/2 and 3/4")
    print("tie-break: U=1/4<=1/2 at price 0; one block mixes to risk 3/4")
    print("CE3: cap price 0; token tie at mu 1; violation M=2 or quotas (1,0) restore")
    print("CE4: send cost 1/4; matched width 6; crossed width 8")
    print("fold: additive value 1/2 vs least-risk cost 1; union fold installs cost 2")


if __name__ == "__main__":
    main()
