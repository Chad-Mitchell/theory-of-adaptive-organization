"""Exact rational helpers. No floats in any asserted comparison."""

from __future__ import annotations

import itertools
from fractions import Fraction as F


def show(ok: bool, name: str, detail: str = "") -> bool:
    mark = "PASS" if ok else "FAIL"
    extra = f"  {detail}" if detail else ""
    print(f"[{mark}] {name}{extra}")
    return ok


class Tally:
    def __init__(self) -> None:
        self.fail = 0
        self.n = 0

    def check(self, ok: bool, name: str, detail: str = "") -> bool:
        self.n += 1
        if not show(ok, name, detail):
            self.fail += 1
        return ok

    def done(self) -> int:
        print(f"--- {self.n - self.fail}/{self.n} passed, {self.fail} failed ---")
        return self.fail


def crossings(rows):
    """Nonnegative prices where two nonparallel (J, r) lines meet."""
    out = []
    for (j1, r1), (j2, r2) in itertools.combinations(rows, 2):
        if r1 == r2:
            continue
        lam = (j2 - j1) / (r1 - r2)
        if lam >= 0:
            out.append(lam)
    return out


def dual_value(rows, eps):
    """max_{λ≥0} min_u (J_u + λ(r_u - ε)). None if infeasible."""
    if not rows:
        return None
    cands = [F(0)] + crossings(rows)
    # Also the ray: if every row has r > ε the dual is -∞ (infeasible).
    if all(r > eps for _, r in rows):
        return None
    best = None
    for lam in cands:
        phi = min(j + lam * (r - eps) for j, r in rows)
        best = phi if best is None else max(best, phi)
    return best


def primal_value(rows, eps):
    """Minimum cost of one feasible row or one cap-straddling pair."""
    best = None
    for j, r in rows:
        if r <= eps:
            best = j if best is None else min(best, j)
    for (j1, r1), (j2, r2) in itertools.combinations(rows, 2):
        if r1 == r2:
            continue
        if (r1 - eps) * (r2 - eps) > 0:
            continue
        # Weight on row 1.
        x = (r2 - eps) / (r2 - r1)
        if x < 0 or x > 1:
            continue
        cost = x * j1 + (1 - x) * j2
        best = cost if best is None else min(best, cost)
    return best


def set_partitions(n: int):
    """All partitions of {0,...,n-1} as tuples of sorted blocks."""
    items = list(range(n))

    def rec(rest):
        if not rest:
            yield ()
            return
        first, tail = rest[0], rest[1:]
        for part in rec(tail):
            # new singleton block
            yield ((first,),) + part
            # insert first into an existing block
            for i, block in enumerate(part):
                nb = tuple(sorted((first,) + block))
                yield part[:i] + (nb,) + part[i + 1 :]

    # Deduplicate order of blocks.
    seen = set()
    for part in rec(items):
        key = tuple(sorted(tuple(b) for b in part))
        if key not in seen:
            seen.add(key)
            yield key
