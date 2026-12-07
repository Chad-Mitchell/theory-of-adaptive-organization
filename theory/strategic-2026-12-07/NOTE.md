# Many parties: what the one comparison gives under competition

This folder finishes the finite multi-party case of the design comparison (Theorems U and D, [`../final-form-2026-12-07/NOTE.md`](../final-form-2026-12-07/NOTE.md)). It follows the order of attack in [`CONSULT.md`](CONSULT.md), an independent plan written from the whole repository on 7 Dec 2026. Each item was checked by a non-author Grok-4.7 session ([`reviews/`](reviews/)); every requested fix was applied. Status words follow the ledger (`measurement/CLAIM_MAP_v2.md`, rows `STRAT-*`).

| Item | What it settles | Status |
|---|---|---|
| [1. Transfer](ITEM_01_transfer.md) | Best reply to specified rivals is D (`STRAT-BR`). Security against a coalition is robust D plus minimax; symmetric zero-sum terms give value 0, so no side can guarantee supremacy without an asymmetry (`STRAT-SECURITY`). Opponent-dependent caps can destroy Nash existence (`STRAT-CAP-NASH`). Aligned shares do not remove every bad Nash point (`STRAT-ALIGN-GAP`). | proved in class; two counterexamples |
| [2. Cycling](ITEM_02_cycling.md) | The harmonic part is exactly the steady current (`STRAT-CURRENT`, known). Distance from the potential-only Gibbs distribution is bounded under weak influence, not by the harmonic size alone (`STRAT-HARMONIC-TV`). "Arms race = cycling" fails: cycling, escalation and costly stalemate are different (`STRAT-ARMS`). | known; proved in class; refuted |

Reproduce: from this folder, `python3 -B code/t_transfer.py`, `python3 -B code/c_currents.py`, `python3 -B code/c_bounds.py`, `python3 -B code/c_arms.py` (standard library, exact rationals, each under a second).

Not shown here: population limits, niches, tracking a changing world and safe learning (consult steps 3–6) land in follow-up changes.
