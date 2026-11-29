# Gbit additivity: the measured information is additive over two copies in every composite tested, as the proof requires

*Sunday 29 November 2026 (America/New_York). Branch `gbit-additivity-2026-11-29` off `main` at `5445d61`. Preregistration `PREREG.md` in this folder, locked at commit `787dd94` (sha256 in `PREREG.sha256`) before any script in `checks/` existed and before any Lean file was compiled. `THEORY.md` and `CORE.md` are not edited. Status words are those at `CORE.md:165`. Author's self-check; the independent read is pending. Nothing here derives quantum theory, general relativity, holography or any force.*

## 0. Result in plain words

- **This was a test of a mathematical fact, and it says so first** (`PREREG.md` §0). Wootters' chain-rule argument (DiVincenzo, Leung and Terhal 2002, doi 10.1109/18.985948, §VII-A) shows that the most information one readout extracts from two independent copies is exactly twice the one-copy value, in any composite that contains product states and lets a joint measurement be sliced by a prepared state of one copy (`PREREG.md` §2). That covers the minimal tensor product (with its CHSH-type joint effects), the maximal tensor product (boxworld, PR-box states included), quantum theory and classical bits.
- **All locked rows came out additive**, to within \(1.4\times10^{-12}\) on the exact polytope rows and with no excess above \(2I_{\min}^{(1)}\) on the qubit search. The positive control behaved as locked: on a correlated two-gbit record that neither copy alone says anything about, the minimal tensor product reads one full bit and the maximal reads 0.1308 nats, so the code does see joint-measurement gains when they exist.
- **What it means for the memory price.** A5's additivity over independent copies never excludes main's total reading \(I_{\min}\) in these composites, so the step named in draft PR #328 as "the first place this line could force something" cannot force anything. With #328's result, A1–A7 plus E1, E2 and A5 leave the price of a non-classical record unforced in every GPT composite that contains product states.

## 1. The proof

As locked in `PREREG.md` §2: for independent copies and any composite measurement \(\{e_m\}\), \(I(W_1W_2;M)=I(W_1;M)+I(W_2;M\mid W_1)\). The first term is the information of the copy-1 measurement \(e_m(\cdot\otimes\bar\omega)\), the second averages the informations of the copy-2 measurements \(e_m(\omega_{w_1}\otimes\cdot)\), so each is at most \(I_{\min}^{(1)}\); product measurements attain \(2I_{\min}^{(1)}\). **KNOWN** in quantum theory (Wootters, via DiVincenzo–Leung–Terhal); the GPT transcription is elementary and was not found stated; not claimed new.

**Where it needs an assumption.** The slice must be an allowed measurement of one copy. Under the no-restriction hypothesis used here it is, and operationally it is "prepare the state beside the copy, then measure jointly", which any theory with composites and joint measurements allows. A theory whose single-copy measurement set excluded such slices is outside this note and **not shown yet**.

## 2. Checks, as locked (`PREREG.md` §4)

**Polytope rows** (`checks/gbit_additivity.py`, output `checks/gbit_additivity.out`). Exact vertex enumeration of fine-grained measurements: rays 4 (one gbit), 16 (maximal product), 24 (minimal product; locked: 24); valid measurements found 2, 122 and 4505.

| record | composite | \(I_{\min}^{(1)}\) | \(I_{\min}^{(2)}\) | \(I^{(2)}-2I^{(1)}\) | locked outcome |
|---|---|---|---|---|---|
| G1 (4 vertices) | minimal | 0.693147180560 | 1.386294361121 | +1.39e-12 | additive |
| G1 | maximal | 0.693147180560 | 1.386294361121 | +1.39e-12 | additive |
| G2 (two mixed states) | minimal | 0.086304621736 | 0.172609243471 | +1.67e-16 | additive |
| G2 | maximal | 0.086304621736 | 0.172609243471 | +1.67e-16 | additive |
| G3 (three states) | minimal | 0.380395665849 | 0.760791331697 | +1.11e-16 | additive |
| G3 | maximal | 0.380395665849 | 0.760791331697 | +0.00e+00 | additive |
| C1 (classical) | simplex | 0.368064207168 | 0.736128414337 | +2.22e-16 | additive |
| C2 (classical) | simplex | 0.113905651941 | 0.227811303883 | −2.78e-17 | additive |

**Positive control** (same script): the CHSH-correlated record. Minimal tensor product \(I_{\min}=0.693147180560=\ln 2\); maximal \(0.130812035941\le\ln2-10^{-3}\); either copy alone 0. **Pass.**

**Qubit rows** (`checks/qubit_additivity.py`, output `checks/qubit_additivity.out`; seed 20261129, 100 starts).

| record | one copy, search | closed form | two copies, best found | \(2I^{(1)}\) | excess | locked outcome |
|---|---|---|---|---|---|---|
| pair, overlap 0.6 | 0.3680642072 | 0.3680642072 | 0.7361284122 | 0.7361284143 | −2.2e-09 | pass |
| trine | 0.4054651081 | \(\ln(3/2)\)=0.4054651081 | 0.8109302158 | 0.8109302162 | −4.0e-10 | pass |

The qubit search is a lower bound and shows no excess; additivity there is the KNOWN theorem, not this search.

## 3. Lean

`formal/lean/GTAO/Rnd/GbitAdditivity.lean`, in the GTAO build; every declaration depends only on `propext`, `Classical.choice` and `Quot.sound`.

| Declaration | What it checks | Label |
|---|---|---|
| `ProductMeasurement`, `slice_right`, `slice_left` | a composite measurement evaluated on product states (bilinear, nonnegative, normalized), sliced by a fixed state of one copy, is a measurement of the other | **WEAKER**: composite effects are given as bilinear maps on product states; the tensor-product construction is not formalized |
| `average_slice` | averaging the fixed copy over the prior commutes with the slice | faithful |
| `chain_bound` | the bookkeeping: chain-rule identity, both terms at most \(c\), a probability vector, so the total is at most \(2c\) | faithful; the chain rule of mutual information itself is not formalized |

## 4. Prior art

| Source | Content | Label |
|---|---|---|
| DiVincenzo, Leung and Terhal 2002, doi 10.1109/18.985948, §VII-A | Wootters' proof of additivity for separable hiding states under LOCC: the chain-rule argument above | **KNOWN** |
| DiVincenzo, Horodecki, Leung, Smolin and Terhal 2004, doi 10.1103/PhysRevLett.92.067902 | \(I_{\mathrm{acc}}(E^{\otimes m})=mI_{\mathrm{acc}}(E)\) for separable ensembles, attributed to Wootters | **KNOWN** |
| Short and Wehner 2010, doi 10.1088/1367-2630/12/3/033023; Barnum et al. 2010, doi 10.1088/1367-2630/12/3/033024 | GPT entropies; in boxworld no reasonable conditional entropy is subadditive | **KNOWN**; state entropies, not the ensemble quantity here |
| Pawłowski et al. 2009, doi 10.1038/nature08400 | information causality: a bound on a sum of single-record informations | **KNOWN**; the per-record reading, a different functional (`theory/RECORD_COST_CHAIN_2026-11-25.md:64`) |
| Barrett 2007, doi 10.1103/PhysRevA.75.032304 | gbits, boxworld, minimal and maximal composites | **KNOWN** |

## 5. Scored against the locked table

| Outcome (`PREREG.md` §3) | Predicted | Found |
|---|---|---|
| additive in all four composites | yes | yes |
| superadditive anywhere (would exclude the total reading there) | no | no |
| subadditive anywhere (code error) | no | no |
| positive control as locked | yes | yes |

**Consequence.** The route "A5 forces a restriction through non-additivity of the measured information" is closed for GPT composites with product states and the no-restriction hypothesis. Rung 3 (`theory/PHYSICS_CHAIN_2026-11-23.md:115`) gains nothing from it: the open miss recorded on #328 stands, now without this next step. What is left open is narrower: theories whose single-copy measurements exclude the slices of §1, and whether a heat floor for non-classical records would pick E3 or E3′ (#328). Neither has a test ready.
