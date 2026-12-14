# Check scripts

Run everything with `python3 ../run_checks.py` (exit code 0 = all pass). All arithmetic uses `fractions.Fraction`.

Provenance:
- exact.py, lead_reports.py, parent_prune.py, exposure_stop.py, code_search.py, t1_referee.py: copied unchanged from branch referee/break-t2-2026-12-14 (commit e6d998e4) of the GTAO repo. exact.py is a helper.
- paper_checks.py: written for this paper (single-judge examples, G(a) deletion formula, closed forms in e and q, exposure curve, T1 on random menus, canonical-code cost formula, lottery vs deterministic totals).
- make_figure.py: draws ../fig_allowance.pdf from exact values (needs matplotlib). Usage: python3 -B make_figure.py ../fig_allowance.pdf
- a6_checks.py: written after the verify-and-fill pass (A6) for the statements added then (spread coupling, design screen, one-bank result, size-zero example, blind-booking derivatives, deterministic scrambled label, 1/8 not a breakpoint). Its lead() whole-face enumeration of the deletion window is copied from that pass's code_new_verify.py and re-run.
