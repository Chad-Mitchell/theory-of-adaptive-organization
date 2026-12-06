"""An exact factorial intervention check. No ledger is used to generate offspring."""

from fractions import Fraction
from itertools import product
from math import log


def descendants(world, response, reads, links, overlap=False):
    """Count surviving daughters. Every parent regenerates the same tag set."""
    copies_per_tag = ((3, 1), (1, 2))[world][response]
    count = 0
    for u0, u1, v0, v1 in product(range(2), range(2), range(3), range(3)):
        read_pass = (u0 == 1, u1 == 1)
        link_pass = (u0 == 1 or v0 == 0 if overlap else v0 != 0, v1 != 0)
        if all(read_pass[:reads]) and all(link_pass[:links]):
            count += copies_per_tag
    return count


def check(overlap):
    def w(e, a, r, l):
        return descendants(e, a, r, l, overlap)

    # Calibrate resource prices only on two single operations in one context.
    # The four no-operation cells independently give the unpriced task surface.
    read = Fraction(w(0, 0, 1, 0), w(0, 0, 0, 0))
    link = Fraction(w(0, 0, 0, 1), w(0, 0, 0, 0))
    baseline = {(e, a): w(e, a, 0, 0) for e, a in product(range(2), repeat=2)}
    losses = [log(max(baseline[e, a] for a in range(2)) / baseline[e, 1-e])
              for e in range(2)]
    heldout, misses = 0, 0
    for e, a, r, l in product(range(2), range(2), range(3), range(3)):
        if (r, l) == (0, 0) or (e, a, r, l) in ((0, 0, 1, 0), (0, 0, 0, 1)):
            continue
        heldout += 1
        misses += w(e, a, r, l) != baseline[e, a] * read**r * link**l

    mixed = Fraction(w(0, 0, 1, 1) * w(0, 0, 0, 0),
                     w(0, 0, 1, 0) * w(0, 0, 0, 1))
    print(f"{'overlap' if overlap else 'disjoint'}: ratios={read},{link}; "
          f"error_losses={losses[0]:.6f},{losses[1]:.6f}; "
          f"heldout_misses={misses}/{heldout}; "
          f"W11={w(0, 0, 1, 1)}; mixed_ratio={mixed}")
    assert (read, link, heldout) == (Fraction(1, 2), Fraction(2, 3), 30)
    return misses, mixed


if __name__ == "__main__":
    assert check(False) == (0, 1)
    misses, mixed = check(True)
    assert misses == 16 and mixed == Fraction(3, 2)
