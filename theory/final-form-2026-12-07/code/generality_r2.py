"""Synthetic scope tests for Item 5. All path masses and caps are rational."""
from fractions import Fraction as F
from itertools import product
from math import log2


def information(joint):
    px, py = {}, {}
    for (x, y), p in joint.items():
        px[x] = px.get(x, F(0)) + p
        py[y] = py.get(y, F(0)) + p
    assert sum(joint.values()) == 1
    return sum(float(p) * log2(p / (px[x]*py[y]))
               for (x, y), p in joint.items() if p)


def main():
    cap = F(1, 4)
    channel = {(x, y): (1-cap if x == y else cap)/2 for x, y in product(range(2), repeat=2)}
    def score(law, action):
        risk = sum(p for (x, y), p in law.items() if action[y] is not None and action[y] != x)
        loss = sum(p for (x, y), p in law.items() if action[y] is None)
        return risk, loss

    real_risk, real_loss = score(channel, (0, 1))  # always guess the paid read
    # Synthetic read independent of X, with the same marginal symbol as the real read.
    blind = {(x, y): F(1, 4) for x, y in channel}
    # A row (risk, loss) for each map {0,1} -> {abort,guess0,guess1}.
    rows = [score(blind, a) for a in product((None, 0, 1), repeat=2)]
    assert all(2*r + d == 1 for r, d in rows)  # preserved by every legal mixture
    uncapped = min(d for _, d in rows)
    capped = min(d for r, d in rows if r <= cap)
    assert capped == 1-2*cap and real_risk == cap and real_loss == uncapped == 0
    bits, spurious = information(channel), -log2(1-capped)
    assert 0 < bits < spurious
    print(f"guarded guess: paid loss={real_loss} risk={real_risk} bits={bits:.9f}; "
          f"blind minima uncapped={uncapped}, capped={capped}; spurious bit demand={spurious:g}")
    tagged = {(x, (tag, x ^ tag)): F(1, 4) for x, tag in product(range(2), repeat=2)}
    untagged = {}
    for (x, (_, y)), p in tagged.items():
        untagged[x, y] = untagged.get((x, y), F(0)) + p
    assert information(tagged) == 1 and information(untagged) == 0
    print(f"identity/complement read: tag visible={information(tagged):g} bit, "
          f"tag hidden={information(untagged):g} bits")


if __name__ == "__main__":
    main()
