"""Replay with python3 -B code/check.py from the note directory. No dependencies."""
from fractions import Fraction as F
from itertools import product
from math import isclose, log2, sqrt


def bayes_error(joint):
    """joint[y] is the vector of joint label/output masses, not posteriors."""
    return sum(sum(row) - max(row) for row in joint.values())


def finite_choice():
    policies = [(0, 0, F(1, 2)), (1, 1, F(1, 2)), (1, 3, 0)]
    joint = min(c + 8*d for _, c, d in policies)
    bits = min(min(c for x, c, _ in policies if x >= b)
               + 8*min(d for x, _, d in policies if x <= b) for b in (0, 1))
    assert (bits, joint) == (1, 3)
    print("Task/distractor: separate lower bill = 1; attainable optimum = 3")
    errs = []
    for keep in [(), (0,), (1,), (0, 1)]:
        rows = {}
        for x in product((0, 1), repeat=2):
            y = tuple(x[i] for i in keep)
            rows.setdefault(y, [0, 0])[x[0] ^ x[1]] += F(1, 4)
        errs.append(bayes_error(rows))
    assert errs == [F(1, 2)]*3 + [0]
    print("Parity Bayes errors:", *map(float, errs))
    e = F(1, 10)
    totals = []
    for n in range(4):
        rows = {}
        for y in product((0, 1), repeat=n):
            rows[y] = [e**y.count(1-x)*(1-e)**y.count(x)/2 for x in [0, 1]]
        totals.append(bayes_error(rows) + F(n, 100))
    assert totals == list(map(F, ["0.5", ".11", ".12", ".058"]))
    print("Precommitted noisy reads, total bills:", *map(float, totals))


def feedback_and_cut():
    fault, k, a = F(1, 5), F(3, 10), F(9, 10)
    budget = 0
    for signal in [0, 1]:
        p1 = fault*(a if signal else (1-a))
        p0 = (1-fault)*((1-a) if signal else a)
        budget += min(p1, (p0+p1)*k)
    saving = min(fault, k) - budget
    assert saving == F(102, 1000)
    print(f"Repair: bill with diagnostic before fee {float(budget):.3f}; maximum fee {float(saving):.3f}")
    # A and B have identical marginal output alphabets. A emits all zeros.
    # B independently flips at the two cuts; any nonzero transcript causes ruin.
    d1, d2 = F(1, 10), F(1, 5)
    laws = {y: (d1 if y[0] else 1-d1)*(d2 if y[1] else 1-d2)
            for y in product((0, 1), repeat=2)}
    tv = sum(abs(p-int(y == (0, 0))) for y,p in laws.items())/2
    assert tv == 1-(1-d1)*(1-d2) == F(7, 25)
    print(f"Two-stage interface: TV = ruin shift = {float(tv):.2f}; sum bound = {float(d1+d2):.2f}")


def quantum():
    # Equiprobable pure |0> and |+>. First weak Z instrument, then Z if "+"
    # was recorded or X if "-" was recorded, on the postmeasurement vector.
    states = [(1., 0.), (sqrt(.5), sqrt(.5))]
    tab = {}
    for i, x in enumerate(states):
        for first in [0, 1]:
            p = .8 if first == 0 else .2
            a, b = sqrt(p)*x[0], sqrt(1-p)*x[1]
            amps = (a,b) if first == 0 else ((a+b)/sqrt(2), (a-b)/sqrt(2))
            for second, amp in enumerate(amps):
                tab.setdefault((first,second), [0., 0.])[i] = amp*amp/2
    assert all(isclose(sum(r[i] for r in tab.values()), .5) for i in [0,1])
    d = bayes_error(tab)
    inf = sum(x*log2(x/(.5*sum(row))) for row in tab.values() for x in row if x)
    entropy = lambda p: -p*log2(p)-(1-p)*log2(1-p)
    chi = entropy((1+1/sqrt(2))/2)  # eigenvalue of the average of these pure states
    lower = 1-entropy(d)
    assert 0 < lower <= inf <= chi < 1
    print(f"Sequential qubit read: D={d:.6f}; loss KL={lower:.6f} <= transcript I={inf:.6f} <= Holevo={chi:.6f} bits")


if __name__ == "__main__":
    finite_choice()
    feedback_and_cut()
    quantum()
