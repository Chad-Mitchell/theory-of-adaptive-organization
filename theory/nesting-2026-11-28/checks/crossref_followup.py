#!/usr/bin/env python3
"""Resolve the DOIs of crossref_check.py (locked, unchanged) plus the one added after the PR #321 read: Hwang 1980
(Laplace's method, weak convergence; NESTING.md N2b). A separate script keeps the locked helper byte-identical.

Run from the repo root (needs network):
  nice -n 19 python3 theory/nesting-2026-11-28/checks/crossref_followup.py > theory/nesting-2026-11-28/checks/crossref_followup.out
Not run by the test suite (network)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import crossref_check as X  # noqa: E402

X.DOIS = list(X.DOIS) + ["10.1214/aop/1176994579"]  # Hwang 1980
if __name__ == "__main__":
    X.main()
