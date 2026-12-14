# A revisited world: the unvisited symbol

*14 December 2026. A self-check, not an independent review. The hypothesis sentence is unchanged.*

**KNOWN.** The record of one visit has to name which of \(N\) distinguishable states was seen, or that there has not been a visit. The unvisited case is an extra symbol. A codeword shared with a real state cannot tell a return from a visit that has not happened. That is \(N+1\) symbols. A binary string used once, which must separate them on that one use, has length \(\lceil\log_2(N+1)\rceil\). There are \(2^b\) binary strings of length \(b\) (Shannon, Bell Syst. Tech. J. 27, 379, 1948), so \(b\) is necessary and sufficient.

The count is the whole result. It is not a heat bound. A presence bit beside a code for the \(N\) states is sometimes longer: at \(N=3\) the tight length is \(2\), and a presence bit plus a code for 3 states has length \(3\). Averaging over many symbols can approach \(\log_2(N+1)\) bits per symbol; one symbol still needs the ceiling.

`python3 theory/keepers-2026-12-13/code/persistence_checks.py` checks the ceiling for \(N=1,\ldots,64\), including the \(N=3\) comparison, and prints `ALL PERSISTENCE CHECKS PASS`.
