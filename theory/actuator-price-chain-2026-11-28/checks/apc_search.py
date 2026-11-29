"""Exhaustive table and the locked relocation search (PREREG.md section 2). Produces J*(m), S*(m) per (n, w)."""
import itertools, json, sys, time
from apc_defs import jlq, INF

TIE = 1e-12

def lower(a, b):
    """True if a is lower than b by more than TIE relative (inf handled)."""
    if a == INF:
        return False
    if b == INF:
        return True
    return a < b * (1 - TIE)

def exhaustive(n, w):
    best = {}
    for m in range(1, n + 1):
        bj, bs = INF, None
        for S in itertools.combinations(range(1, n + 1), m):
            J = jlq(n, S, w)
            if bs is None or lower(J, bj):
                bj, bs = J, S
        best[m] = (bj, bs)
    return best

def _dedupe(sites, n):
    taken, out = set(), []
    for t in sites:
        t = min(max(t, 1), n)
        if t in taken:
            for d in range(1, n + 1):
                for c in (t - d, t + d):
                    if 1 <= c <= n and c not in taken:
                        t = c
                        break
                else:
                    continue
                break
        taken.add(t)
        out.append(t)
    return tuple(sorted(taken))

def start_centred(n, m, shift=0):
    return _dedupe([((2 * i + 1) * (n + 1)) // (2 * m) - shift for i in range(m)], n)

def relocate(n, w, S, J):
    S = tuple(sorted(S))
    while True:
        accepted = False
        for a in list(S):
            if a not in S:
                continue
            for t in range(1, n + 1):
                if t in S:
                    continue
                T = tuple(sorted((set(S) - {a}) | {t}))
                Jt = jlq(n, T, w)
                if lower(Jt, J):
                    S, J, accepted = T, Jt, True
                    break
        if not accepted:
            return S, J

def stage1_m(n, w, m):
    """Stage 1 for one m: two centred starts, relocation moves; independent of every other m."""
    cand = []
    for sh in (0, 1):
        S0 = start_centred(n, m, sh)
        cand.append(relocate(n, w, S0, jlq(n, S0, w)))
    bs, bj = cand[0]
    for S, J in cand[1:]:
        if lower(J, bj):
            bs, bj = S, J
    return bj, bs

def _step_from(n, w, prev_S, add):
    free = [t for t in range(1, n + 1) if t not in prev_S]
    if add:
        vals = [(jlq(n, tuple(sorted(set(prev_S) | {t})), w), t) for t in free]
        Jb, tb = min(vals, key=lambda x: (x[0], x[1]))
        S0 = tuple(sorted(set(prev_S) | {tb}))
    else:
        vals = [(jlq(n, tuple(sorted(set(prev_S) - {t})), w), t) for t in prev_S]
        Jb, tb = min(vals, key=lambda x: (x[0], x[1]))
        S0 = tuple(sorted(set(prev_S) - {tb}))
    return relocate(n, w, S0, Jb)

def stage2(n, w, best, log=None):
    for m in range(2, n + 1):
        S, J = _step_from(n, w, best[m - 1][1], True)
        if lower(J, best[m][0]):
            best[m] = (J, S)
        if log: log(f"stage2up n={n} w={w} m={m} J={best[m][0]:.12g}")
    for m in range(n - 1, 0, -1):
        S, J = _step_from(n, w, best[m + 1][1], False)
        if lower(J, best[m][0]):
            best[m] = (J, S)
        if log: log(f"stage2down n={n} w={w} m={m} J={best[m][0]:.12g}")
    return best

def search(n, w, log=None):
    best = {}
    for m in range(1, n + 1):
        best[m] = stage1_m(n, w, m)
        if log: log(f"stage1 n={n} w={w} m={m} J={best[m][0]:.12g}")
    return stage2(n, w, best, log)

def dump(best, path):
    json.dump({str(m): {"J": (None if J == INF else J), "S": list(S)} for m, (J, S) in best.items()}, open(path, "w"))

def load(path):
    d = json.load(open(path))
    return {int(m): (INF if v["J"] is None else v["J"], tuple(v["S"])) for m, v in d.items()}

if __name__ == "__main__":
    # usage: apc_search.py exh|hs n w out.json [procs]   (stage 1 of hs runs in a process pool when procs > 1)
    mode, n, w, out = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
    procs = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    t0 = time.time()
    f = open(out + ".log", "w")
    def log(s): f.write(s + f" t={time.time()-t0:.0f}s\n"); f.flush()
    if mode == "exh":
        best = exhaustive(n, w)
    elif procs > 1:
        import multiprocessing as mp
        ms = list(range(n, 0, -1))   # slowest (middle) m first is not needed; order does not change results
        with mp.Pool(procs) as pool:
            res = pool.starmap(stage1_m, [(n, w, m) for m in ms], chunksize=1)
        best = {m: r for m, r in zip(ms, res)}
        log("stage1 done")
        best = stage2(n, w, best, log)
    else:
        best = search(n, w, log)
    dump(best, out)
    log("done")
