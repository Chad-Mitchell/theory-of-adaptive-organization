"""Single-use record of N states or unvisited: ceil(log2(N+1)).

Run from anywhere:
  python3 theory/keepers-2026-12-13/code/persistence_checks.py
"""
import math


def bits(n):
    """Smallest b with 2^b >= n. n>=1."""
    b = 0
    room = 1
    while room < n:
        room *= 2
        b += 1
    return b


def main():
    for n_states in range(1, 65):
        symbols = n_states + 1  # N visited states, plus unvisited
        b = bits(symbols)
        assert b == math.ceil(math.log2(symbols))
        assert 2 ** b >= symbols
        assert b == 0 or 2 ** (b - 1) < symbols
    # the presence-bit construction is longer for some N
    # N=3: tight count is 2; a presence bit plus a code for 3 states is 1+2=3
    assert bits(3 + 1) == 2
    assert 1 + bits(3) == 3
    # N=1: both constructions use 1 bit
    assert bits(1 + 1) == 1
    print("ceil(log2(N+1)) separates N states plus unvisited for N=1..64")
    print("ALL PERSISTENCE CHECKS PASS")


if __name__ == "__main__":
    main()
