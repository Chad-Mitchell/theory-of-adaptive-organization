"""H1–H2: hidden-task timing and cache subsets. No UFR experiment."""
from fractions import Fraction as F
from itertools import product
from math import isclose, log2


BIT = (0, 1)


def decoder_error(rows):
    """Best deterministic decoder on its actual observation, for binary targets."""
    obs = sorted({seen for _, seen, _ in rows})
    return min(
        sum(weight for weight, seen, answer in rows if rule[seen] != answer)
        for decisions in product(BIT, repeat=len(obs))
        for rule in [dict(zip(obs, decisions))]
    )


def information(joint):
    return sum(
        float(p) * log2(float(p / (
            sum(v for (i, _), v in joint.items() if i == x) *
            sum(v for (_, j), v in joint.items() if j == y))))
        for (x, y), p in joint.items() if p
    )


# H1. Same law, different legal decoder inputs.
joint = {(t, r): F(3 if t == r else 1, 8) for t, r in product(BIT, repeat=2)}
d = decoder_error([(p, r, t) for (t, r), p in joint.items()])
d0 = decoder_error([(p, (), t) for (t, r), p in joint.items()])
d_oracle = decoder_error([(p, t, t) for (t, r), p in joint.items()])
kl = sum(float(p) * log2(float(p / q)) for p, q in [(d, d0), (1-d, 1-d0)])
assert (d, d0, d_oracle) == (F(1, 4), F(1, 2), 0)
assert isclose(information(joint), kl, abs_tol=1e-14)
fair = {(t, x): F(1, 4) for t, x in product(BIT, repeat=2)}
xor_errors = tuple(decoder_error([(p, (x, t) if reveal else (x,), x ^ t)
                                  for (t, x), p in fair.items()]) for reveal in [False, True])
assert xor_errors == (F(1, 2), 0) and information(fair) == 0
print(f"H1: actual/blind/oracle-blind errors {d}, {d0}, {d_oracle}; "
      f"paid MI = binary KL = {kl:.9f} bits; XOR hidden/revealed {xor_errors[0]}, {xor_errors[1]}")

# H2. Exact row distinctions; independent enumeration of four query times.
answers = {x: ((x[0], x[1]), (x[0], x[2])) for x in product(BIT, repeat=3)}
assert len(set(answers.values())) == 8
seqs = list(product(("AB", "AC"), repeat=4))
bills = {}
for mask in product(BIT, repeat=3):
    keep = "".join(j for m, j in zip(mask, "ABC") if m)
    bills[keep] = 3*len(keep) + F(sum(j not in keep for ts in seqs for t in ts for j in t), len(seqs))
assert sorted(k for k in bills if bills[k] == min(bills.values())) == ["A"]
assert (bills["A"], bills[""], bills["ABC"]) == (7, 8, 9)
print("H2: exact reusable rows 8; all 8 caches compared: A-only 7, rebuild 8, full record 9")
