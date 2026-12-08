"""PROVED-IN-CLASS: compile pure unilateral stability into a separate zero-hit test.

One bit per member; all unilateral changes legal; no other team risk constraint.
Fees use the setup-table format of compact.py.
"""
from fractions import Fraction as F
from itertools import product

from compact import index, load


def stable_spec(n, team_fees, private_fees):
    if len(private_fees) != n or not n > 0:
        raise ValueError("one private fee list per member")
    tests = []
    for i, fees in enumerate(private_fees):
        private = load({"n": n, "setup": fees})
        incident = [(s, t) for s, t in private.tables if i in s]
        scope = sorted({i} | {j for s, _ in incident for j in s})
        rows = []
        for key in product((0, 1), repeat=len(scope)):
            x = dict(zip(scope, key))
            before = sum(t[index(s, x)][0] for s, t in incident)
            x[i] ^= 1
            after = sum(t[index(s, x)][0] for s, t in incident)
            rows.append([0, 0, int(after < before)])
        tests.append(dict(scope=scope, mass=F(1, n), rows=rows))
    return dict(n=n, setup=team_fees, tests=tests, cap=0, lottery=False)
