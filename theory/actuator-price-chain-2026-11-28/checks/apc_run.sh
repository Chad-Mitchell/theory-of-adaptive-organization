#!/bin/bash
# The scored run: tables in $1 (default run/), then the scorer. nice 19, one thread per process, from a fresh clone at the hash-pushed commit.
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
cd "$(dirname "$0")"
OUT=${1:-run}
mkdir -p "$OUT"
N="nice -n 19"
# stage A: exhaustive tables (n = 6..14) and the searches at n = 12, 14, 16, one process each
( for n in 6 8 10 12 14; do for w in 1 100; do echo "exh $n $w $OUT/exh_n${n}_w${w}.json 1"; done; done
  for n in 12 14 16; do for w in 1 100; do echo "hs $n $w $OUT/hs_n${n}_w${w}.json 1"; done; done ) \
  | xargs -P 8 -L 1 $N python3 apc_search.py
# stage B: n = 24, 32, 48, a process pool of 4 per (n, w), the two w in parallel
for n in 24 32 48; do
  $N python3 apc_search.py hs $n 1 $OUT/hs_n${n}_w1.json 4 &
  $N python3 apc_search.py hs $n 100 $OUT/hs_n${n}_w100.json 4 &
  wait
done
$N python3 apc_score.py $OUT
