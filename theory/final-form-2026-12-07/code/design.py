"""Two terminals, one late query. Exact local DP + exact one-cap vertex LP.

Run: python3 -B code/design.py. No simulation, input files or network.
Row units: one error tick = 1/32 probability; one charge tick = 1/128.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations
from math import log2


WORLD = range(4)                      # state = 2*X + Y
CAP, W = F(1, 16), F(1)


def value(table, state):
    return 0 if table is None else (table >> state) & 1


def names(table):
    return {None: "-", 12: "X", 10: "Y", 6: "XOR"}.get(table, f"truth{table}")


def tables(sensors):
    # One representative per pair f, 1-f: decoder can invert for free.
    # A constant slot is dominated by no slot (constant free symbol).
    return [None] + [f for f in range(2, 16, 2)
                     if all(value(f, x) == value(f, y) for x, y in product(WORLD, repeat=2)
                            if x & sensors == y & sensors)]


def keep(rows, e, c, witness):
    if e not in rows or c < rows[e][0]:
        rows[e] = (c, witness)


def mistakes(states, shift):
    ones = sum((x >> shift) & 1 for x in states)
    return min(ones, len(states) - ones)


@lru_cache(None)
def site(local, hub):
    # Weights include this site's 1/2 chance of being active.
    rows = {0: (0, ())}
    for label, shift, mass in [("X", 1, 3), ("Y", 0, 1)]:
        for symbol in sorted({value(local, x) for x in WORLD}):
            fiber = [x for x in WORLD if value(local, x) == symbol]
            opts = [(mass * mistakes(fiber, shift), 0, ())]
            if hub is not None:
                errors = sum(mistakes([x for x in fiber if value(hub, x) == h], shift)
                             for h in (0, 1))
                opts.append((mass * errors, mass * len(fiber), (f"{label}:{symbol}",)))
            nxt = {}
            for e, (c, calls) in rows.items():
                for de, dc, more in opts:
                    keep(nxt, e + de, c + dc, calls + more)
            rows = nxt
    return rows


def designs():
    rows = {}
    count = 0
    for sensors in range(4):
        read_fee = 16 * bool(sensors & 2) + 32 * bool(sensors & 1)
        for hub, left, right in product(tables(sensors), repeat=3):
            count += 1
            install = read_fee + 4*(hub is not None) + 8*((left is not None)+(right is not None))
            for el, (cl, fl) in site(left, hub).items():
                for er, (cr, fr) in site(right, hub).items():
                    keep(rows, el+er, install+cl+cr, (sensors, hub, left, right, fl, fr))
    return count, {F(e, 32): (F(c, 128), u) for e, (c, u) in rows.items()}


def solve(rows):
    candidates = []
    for e, (c, _) in rows.items():
        if e <= CAP:
            candidates.append((c+W*e, [(F(1), e)]))
    for low, high in combinations(sorted(rows), 2):
        if low < CAP < high:
            q = (high-CAP)/(high-low)
            c = q*rows[low][0] + (1-q)*rows[high][0]
            candidates.append((c+W*CAP, [(q, low), (1-q, high)]))
    return min(candidates, key=lambda x: x[0])


def h2(d):
    return -sum(float(t)*log2(t) for t in (d, 1-d) if t)


def main():
    count, rows = designs()
    j, mix = solve(rows)
    pure = min(c+W*e for e, (c, _) in rows.items() if e <= CAP)
    print(f"encoder placements={count}; best deterministic J={pure}")
    c, d, bits = F(0), F(0), F(0)
    for q, e in mix:
        charge, (mask, hub, left, right, fL, fR) = rows[e]
        sensors = "".join(sym for b, sym in [(2, "X"), (1, "Y")] if mask & b) or "-"
        print(f"q={q} sensors={sensors} local={names(left)},{names(right)} "
              f"shared={names(hub)} fetch L={fL} R={fR} charge={charge} risk={e}")
        c += q*charge
        d += q*e
        bits += q*mask.bit_count()
    print(f"mixed c={c} d=r={d} J={j} sensor bits={bits}")
    lo, hi = sorted(e for _, e in mix)
    slope = (rows[lo][0]-rows[hi][0])/(hi-lo)
    intercept = rows[lo][0] + slope*lo
    assert all(charge+slope*e >= intercept for e, (charge, _) in rows.items())
    assert slope >= W and intercept-(slope-W)*CAP == j == c+W*d
    print(f"all rows: c + ({slope})d >= {intercept}; binding-cap certificate J >= {j}")
    g = 1-h2(d)
    star = F(1, 257)
    floor = (1-log2(1+2**-8))/8
    assert star <= CAP and abs((1-h2(star))/8+float(star)-floor) < 1e-14
    print(f"at optimum: required bits={g:.9f} bit gap={float(bits)-g:.9f} "
          f"fixed-loss staked floor={g/8+float(d):.9f}")
    print(f"program floor={floor:.9f} at d={star}; optimum minus floor={float(j)-floor:.9f}")


if __name__ == "__main__":
    main()
