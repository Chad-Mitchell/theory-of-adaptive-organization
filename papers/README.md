# Papers

| Paper | File | Version | Verification (run from repository root) |
|---|---|---|---|
| 1. The sharp dissipation floor for Markov jump memories tracking a binary world through a noisy sensor | paper1/NOISY_SENSOR_PAPER.pdf (34 pp.) | 4 (13 Dec 2026; Zenodo record 25168574) | python3 papers/paper1/verify_paper.py (73 checks; about 15 min; exit 0 = all pass) |
| 2. The heat cost of inertial memories tracking a binary world through a noisy sensor | paper2/paper2.pdf (35 pp.) | 1 (Dec 2026) | cd papers/paper2 && python3 -B verify_paper2.py (402 checks; exit 0 = all pass) |
| 3. The Six-Slot Price of Avoiding the Last Loss | paper3/paper3.pdf (22 pp.) | 1 (14 Dec 2026; Zenodo record 25187395) | python3 code/paper3/verify_paper3.py (exit 0 = pass) |
| 4. When Separate Agents Share a Judgment | main/main.pdf (18 pp.) | 1 (14 Dec 2026; Zenodo record 25190148) | python3 code/main/verify_main.py (exit 0 = pass) |
| 5. Antifragility by Design: When Fragile Parts Make the Whole Stronger | antifragility/paper.pdf (22 pp.) | 2 (14 Dec 2026; Zenodo record 25208541); v1 record 25207099 superseded ([erratum](antifragility/ERRATA.md)) | python3 papers/antifragility/run_checks.py (252 checks; exit 0 = pass) |
| 6. The Architect: What a Judge Across All Levels Must Know | architect/paper.pdf (17 pp.) | 1 (14 Dec 2026; Zenodo record 25214064) | python3 papers/architect/run_checks.py (exit 0 = pass) |

Each folder has the LaTeX source and the PDF. Paper 1 typesets with pdflatex alone (three runs). Paper 2 needs pdflatex, then bibtex, then pdflatex twice. Paper 2 builds on Paper 1, Theorem 1. Paper 3 typesets with pdflatex twice. Its script imports sympy, pinned in the repository requirements.txt, enumerates the sign pairs, checks the budget identities, and enumerates the six-slot moment vertices in exact arithmetic. It does not call the scripts under theory/keepers-2026-12-12/. Paper 4 typesets with pdflatex twice. Its standard-library script checks rational examples and uses numerical quadrature for the heat table. Paper 5 typesets with pdflatex, then bibtex, then pdflatex twice. Paper 6 typesets with pdflatex, then bibtex, then pdflatex twice. Its checks use the standard library.

## Zenodo records

| Paper | Version | Record | DOI | Concept DOI (all versions) |
|---|---|---|---|---|
| 1 | 4 | [zenodo.org/records/25168574](https://zenodo.org/records/25168574) | [10.5281/zenodo.25168574](https://doi.org/10.5281/zenodo.25168574) | [10.5281/zenodo.25132790](https://doi.org/10.5281/zenodo.25132790) |
| 2 | 1 | [zenodo.org/records/25132855](https://zenodo.org/records/25132855) | [10.5281/zenodo.25132855](https://doi.org/10.5281/zenodo.25132855) | [10.5281/zenodo.25132854](https://doi.org/10.5281/zenodo.25132854) |
| 3 | 1 | [zenodo.org/records/25187395](https://zenodo.org/records/25187395) | [10.5281/zenodo.25187395](https://doi.org/10.5281/zenodo.25187395) | [10.5281/zenodo.25187394](https://doi.org/10.5281/zenodo.25187394) |
| 4 | 1 | [zenodo.org/records/25190148](https://zenodo.org/records/25190148) | [10.5281/zenodo.25190148](https://doi.org/10.5281/zenodo.25190148) | [10.5281/zenodo.25190147](https://doi.org/10.5281/zenodo.25190147) |
| 5 | 2 | [zenodo.org/records/25208541](https://zenodo.org/records/25208541); v1 [25207099](https://zenodo.org/records/25207099) superseded ([erratum](antifragility/ERRATA.md)) | [10.5281/zenodo.25208541](https://doi.org/10.5281/zenodo.25208541) | [10.5281/zenodo.25207098](https://doi.org/10.5281/zenodo.25207098) |
| 6 | 1 | [zenodo.org/records/25214064](https://zenodo.org/records/25214064) | [10.5281/zenodo.25214064](https://doi.org/10.5281/zenodo.25214064) | [10.5281/zenodo.25214063](https://doi.org/10.5281/zenodo.25214063) |

Status: papers 1 and 2 have had independent automated referee passes and numerical verification. Neither has had a human expert review. Paper 3 has automated checks, including exact enumeration of the moment vertices and numerical checks of limiting constants. Paper 4 has exact checks of finite examples and numerical checks of the heat table. Neither has had human expert review. Paper 3's v1 PDF is marked "Working draft". Dated corrections of 14 Dec 2026, for the repository copies of Papers 3 and 4, are in [paper3/ERRATA_2026-12-14.md](paper3/ERRATA_2026-12-14.md) and [main/ERRATA_2026-12-14.md](main/ERRATA_2026-12-14.md). Those notes mark version 2 drafts pending a Zenodo update. The Zenodo deposits for papers 3 and 4 are unchanged. Paper 1's Theorem 5 (bounded exit rate) has a complete proof with explicit constants in version 4 (Appendix B), published on Zenodo on 13 Dec 2026; version 3 (record 25132791) has only a detailed proof sketch. The constants are certified by interval arithmetic at the benchmark (e = 0.2, D = 0.35) only; the leading coefficient is open. Paper 5 has automated checks and an automated referee pass, and has not had a human expert review. Paper 6 has automated checks, has not had a human expert review.
