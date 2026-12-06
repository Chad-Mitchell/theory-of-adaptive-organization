*Imported review record of the OPH bridge draft (grok-4.7); terminology normalized, ratings and locators refer to the reviewed draft.*

## Review fixes applied (Ace's executor, 5 Dec 2026, after the grok-4.7 review below)
- Citations corrected above (32 click counts at `papers/spacetime.txt:434–441`; C4 locators at `C4_RECORD_ORDER.md:92–96,112–116,154–155`). Item 7 of the review narrowed to "credited parents are not selected; entries, values and seal are."
- **Added, not in the astra text:** (i) Landauer: `papers/oayn.txt:2131–2133` states that one erased bit costs at least kT ln 2, given a repair channel and an identified branch beta. It is a corollary under those premises, not a native price per appended symbol, so "None of this licenses kT per appended symbol" stands. (ii) Lorentz group from caps (`papers/spacetime.txt:568–585`; `papers/flagship.txt:1131–1135`): cap containment is identified with SO+(1,3) by placing caps in Minkowski space and using the classical isomorphism Conf+(S^2) = SO+(1,3). It is not derived from the seam rule and involves no price. (iii) Twelve ports, three gateways and the sphere are premises; the screen "is the memory of the computation and no physical space" (`papers/flagship.txt:184–185`). A price can choose suppliers on that graph; it cannot derive the graph or the carrier.
- Sharper next test named by the reviewer: previous-version versus current-version journals (same terminal catalogues; 4 vs 317 readings at first comparison, `papers/exec.txt:781–785`). Score that state, or charge polls, storage and direction.
- Not fixed: Lean proofs were not replayed; every PAPER-ASSERTS theorem carries that limit. The philpapers.org r2076 copy was blocked by a Cloudflare check (HTTP 403) and was read from the GitHub flagship r2077 copy instead.

## Adversarial review (grok-4.7)

**Outcome: ACCEPT WITH FIXES.** Accurate and two-sided. OPH gets a journal construction, an identifiability theorem, and an entropy identity, not a selection result. Fixes: one citation bundle, two under-reports, and a sharper label on the ring.

### 1. Spot checks

`python3 -B scratch/journal_bridge.py` reprints `OPH_BRIDGE.md:64–68`.

- **OK** `CORE.md:19` (“This is a converse”; proof at `NOTE.md:11–15`), `:21`, `:27` (“It bounds a heat…”), `:54`, `:124`, `:151`, `:190`, `:208`; `README.md:7` and `:48`. \(\dot Q_M\ge kT\,\dot I_M\) is `CORE.md:76–83`; “nats” and “not journal growth” are fair.
- **OK** `PHYSICS_CHAIN_2026-11-23.md:90–91`. “No physical input that already carries the area” is line 114, inside 112–117. \(S_{\rm conv}=0\) of 2 is `RESULTS.md:9`. Newman’s lemma matches `consensus.txt:14–21` and `479–508`.
- **OK** on content, **MISLEADING locator:** C4′ is `C4_RECORD_ORDER.md:56–57`; equal counts tie at 154–155; the curved narrowing is 92–96. Boost-invariant prices are 112–116, not the cited 87–97.
- **OK** Journal closure and seal at eccentricity \(+1\) (`exec.txt:685–737`); Hall minima 13, 28, 56, 106 (`747–751`); eight orders and the 4-vs-317 control (`766–785`). “Cell” matches `flagship.txt:169–170`. Seal 49,152 on 1,342,177,280 observers, and 91,149,110 origins at version 7,904 with no seal, match `consensus.txt:119–123`.
- **MISLEADING** “32 held-out booked-exposure clock counts,” cited to `exec.txt:762–789` and `consensus.txt:115–125` (journal and seal). The sentence is `spacetime.txt:434–441`: a level-10 rate per booked exposure predicts 32 tested click counts.
- **OK** Thm 12.1 (`exec.txt:1651–1677`): \(E+\lambda N\) is a phase per load sector. A chamber weighs stock plus chamber (`1701`). Not a fee. Entropy identity `spacetime.txt:688`; “close none of the six in full” (`1374`). Nineteen events, 81/90 pairs, ranges 75 and 85, fractions 0.2389 and 0.2202 vs \(8/35\) (`exec.txt:1046–1081`). “4.28 standard deviations” (`flagship.txt:39`).
- **OK** \(R(D(U))\cong U\) is records plus intervention responses, not a last state (`flagship.txt:329–346`). A3 is \(\sum w_p D(\rho_p\|\tau_p)\) on a supplied family (`371–374`). The write \((2,0)\to(1,1)\) drops \(\sum n^2\) by two and drops the random odd tie (`exec.txt:275–288`, `604–606`).
- **OK** arXiv:2503.01719 (Olaf Müller): Thm 2 countable injectivity for diamond-volume sequences; Thms 3 and 5 finite \(d^-\) failures, including flat cylinders; Thm 6 positive for \(s\)-uniform samples in \(d^\times\). arXiv:2607.05840 (Nathan Madsen, UCSB, not Bernhard Mueller): abstract, Def. 2.6, Thm 4.18, Cor. 5.6 match, including longest-chain/proper-time as an extra clause.

### 2. The ring

The 64-tie is real. Only the antipode at version 3 has two holders. Outdegree multisets \((2,\ldots,2)\) and \((1,2,2,2,2,3)\) are not isomorphic. Charge is \(6\times5=30\). Blind error \(2/7\) gives \(J\ge 60-k\) (and \(J\ge 60-\mathbb E[K]\) if randomized). Lowest-slot is one minimizer.

Hypothesis B, every minimizer reproduces OPH’s credited history up to relabeling, is refuted. That refutation is a tie among equal-cost suppliers of the same word. It does not show that cost rejects OPH, or that it misses the entries, values, and seal, which all 64 share. Line 71 already says a tie need not hurt effective physics.

The sharper test is already printed: previous-version versus current-version. Terminal catalogues agree; the first comparison holds 4 readings versus 317 (`exec.txt:781–785`). Score that state, or charge polls, storage, and direction.

### 3. Mapping and the outcome

Not too harsh. A3, seals, and self-creation are only-looks-similar; the papers call A3 “separately adopted” and say a version assigns no duration. Analogous for observer, journal, ports, consensus, and seam repair is right, as is “same read-from edge, only-looks-similar to physical causation.”

“A construction to test, not the missing selection law” is fair both ways. The papers minimize \(n_a^2+n_b^2\) and an adopted projection, not \(c+wd\). The entropy identity is real; surveyed area, \(\eta\), and the metric are extra. “None of the six” is a quotation. The weighing theorem is not over-read.

Two under-claims. `oayn.txt:2131–2133` states Landauer (one erased bit costs at least \(k_BT\log 2\)) given a repair channel and a branch \(\beta\). “No \(k_BT\) per appended symbol” should stay; the corollary should be named. `spacetime.txt:568–585` and `flagship.txt:1131–1135` identify cap containment with \(SO^+(1,3)\) by placing caps in Minkowski space and using \(\mathrm{Conf}^+(S^2)\cong SO^+(1,3)\). Thm 5.4 is accurately described; this headline is missing, and it is not a derivation from the seam rule or a price. Zenodo lists the isomorphism as derived (`zen.txt:5548`) while calling generalized entropy an axiom and the pixel area data-extracted (`5533–5535`); that sentence is OK.

### 4. Ace

Half right is the right split. `MUELLER_NOTE.md:3–5` is right on no tariff, no uniqueness theorem, and the two arXiv authors, and wrong that the contact is “at most … a related-work line.” “Essentially none” still holds for the pricing question; the bridge agrees there is no joint optimum (`OPH_BRIDGE.md:55`).

### 5. What a skeptic would still add

Twelve ports, three gateways, and the sphere are premises. The screen “is the memory of the computation and no physical space” (`flagship.txt:184–185`). A price can choose suppliers on that graph; it cannot derive the graph. Line 79 says this for a background order and should say it for the carrier. Native journals are not Poisson sprinklings, so Müller and Madsen bound a different problem; the bridge says so. Keep the unreplayed-Lean limit on every PAPER-ASSERTS theorem.

### Required fixes

1. Cite the 32 counts at `spacetime.txt:434–441` as tested click counts. Leave `exec.txt:762–789` and `consensus.txt:115–125` on the journal and the seal. Point boost-invariant pricing at `C4_RECORD_ORDER.md:112–116`.
2. Name the Landauer corollary under an identified \(\beta\), and say the Lorentz group from caps is the classical conformal isomorphism inside Minkowski space.
3. Split item 7: credited parents are not selected; entries, values, and the seal are. Name the 4-versus-317 control as the sharper test.
