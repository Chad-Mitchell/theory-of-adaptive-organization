"""Scorer for the bars of PREREG.md section 3. Reads J*(m) tables; computes m*(c), zeta* and every bar. No bar depends on anything else."""
import math, json, sys, itertools
import numpy as np
from apc_defs import jlq, solve, zeta_min, j_all_closed, INF

WS = (1.0, 100.0)
CGRID = [10 ** (-3 + 0.5 * i) for i in range(15)]      # 1e-3 .. 1e4 in half-decades (15 values, see check below)
CGRID = [10 ** (-3 + 0.5 * i) for i in range(15)]
AGRID = (0.01, 0.1, 1.0, 10.0)
N_EXH = (6, 8, 10, 12, 14)
N_ALL = (6, 8, 10, 12, 14, 16, 24, 32, 48)
TIE = 1e-12

def mstar(tab, price_per):
    """argmin_m [J*(m) + price_per*m]; ties (within TIE relative) go to the smaller m."""
    vals = {m: (J + price_per * m) for m, (J, S) in tab.items() if J != INF}
    mn = min(vals.values())
    return min(m for m, v in vals.items() if v <= mn * (1 + TIE))

def slope(xs, ys):
    return float(np.polyfit(np.log(xs), np.log(ys), 1)[0])

class Scorer:
    def __init__(self, tabs, zeta_fn, tabs_search=None):
        self.tabs, self.zfn, self.tabs_search = tabs, zeta_fn, tabs_search
        self.out = []
        self.res = {}
    def say(self, s):
        print(s); self.out.append(s)
    def ms(self, n, w, c):
        return mstar(self.tabs[(n, w)], c)
    def z(self, n, w, m):
        return self.zfn(n, w, self.tabs[(n, w)][m][1])

    def ac1(self):
        ok_m, ok_c, worst_m, worst_c = True, True, 0.0, 0.0
        for n in N_EXH:
            for w in WS:
                t = self.tabs[(n, w)]
                for m in range(1, n):
                    a, b = t[m][0], t[m + 1][0]
                    d = (b - a) / abs(a)
                    worst_m = max(worst_m, d)
                    if d > 1e-9: ok_m = False
        for n in N_ALL:
            for w in WS:
                a = self.tabs[(n, w)][n][0]; b = j_all_closed(n, w)
                d = abs(a - b) / b; worst_c = max(worst_c, d)
                if d > 1e-8: ok_c = False
        self.say(f"AC-1 monotone J*(m): worst increase {worst_m:.3e} (limit 1e-9) -> {'HIT' if ok_m else 'MISS'}; closed form all-store: worst rel diff {worst_c:.3e} (limit 1e-8) -> {'HIT' if ok_c else 'MISS'}")
        self.res["AC-1"] = ok_m and ok_c

    def ac2(self):
        bad = []
        for n in N_ALL:
            for w in WS:
                lo, hi = self.ms(n, w, CGRID[0]), self.ms(n, w, CGRID[-1])
                if lo != n or hi > math.ceil(n / 4):
                    bad.append((n, w, lo, hi))
        for n in N_ALL:
            self.say(f"AC-2 n={n}: " + "; ".join(f"w={w}: m*(1e-3)={self.ms(n,w,CGRID[0])}, m*(1e4)={self.ms(n,w,CGRID[-1])} (limit {math.ceil(n/4)})" for w in WS))
        self.say(f"AC-2 -> {'HIT' if not bad else 'MISS ' + str(bad)}")
        self.res["AC-2"] = not bad

    def ac3(self):
        ok = True
        for w in WS:
            vals = sorted({self.ms(48, w, c) for c in CGRID})
            inter = [v for v in vals if 1 < v < 48]
            self.say(f"AC-3 n=48 w={w}: m* values {vals}; strictly between 1 and 48: {len(inter)} (need >=5)")
            if len(inter) < 5: ok = False
        self.say(f"AC-3 -> {'HIT' if ok else 'MISS'}"); self.res["AC-3"] = ok

    def ac4(self):
        ok, scoreable = True, True
        for w in WS:
            C4 = [c for c in CGRID if self.ms(24, w, c) >= 4 and self.ms(48, w, c) <= 24]
            rows = []
            for c in C4:
                r = (self.ms(48, w, c) / 48) / (self.ms(24, w, c) / 24)
                rows.append((c, self.ms(24, w, c), self.ms(48, w, c), r))
                if not (0.6 <= r <= 1.67): ok = False
            self.say(f"AC-4 w={w}: |C4|={len(C4)}; " + "; ".join(f"c={c:.3g}: m*24={a}, m*48={b}, ratio={r:.3f}" for c, a, b, r in rows))
            if len(C4) < 3: scoreable = False
        out = "NOT SCOREABLE" if not scoreable else ("HIT" if ok else "MISS")
        self.say(f"AC-4 -> {out}"); self.res["AC-4"] = out

    def zslope_set(self, w, ns, price_fn, mmin):
        rows = []
        for c in price_fn:
            ms = [self.ms(n, w, c(n)) if callable(c) else self.ms(n, w, c) for n in ns]
            if all(m >= mmin for m in ms):
                zs = [self.z(n, w, m) for n, m in zip(ns, ms)]
                rows.append((c, ms, zs, slope(ns, zs)))
        return rows

    def ac5(self):
        words, scoreable = {}, True
        for w in WS:
            rows = self.zslope_set(w, (24, 32, 48), CGRID, 3)
            sl = [r[3] for r in rows]
            med = float(np.median(sl)) if sl else float("nan")
            word = "BOUNDED" if med >= -0.5 else ("VANISHES" if med <= -1.2 else "MIXED")
            words[w] = word
            self.say(f"AC-5 w={w}: |C5|={len(rows)}; median slope {med:.3f} -> {word}")
            for c, ms, zs, s in rows:
                self.say(f"    c={c:.3g}: m*(24,32,48)={ms}, zeta*={['%.4g' % z for z in zs]}, slope={s:.3f}")
            if len(rows) < 4: scoreable = False
        out = "NOT SCOREABLE" if not scoreable else ("HIT" if all(v == "BOUNDED" for v in words.values()) else "MISS")
        self.say(f"AC-5 -> {out} ({words})"); self.res["AC-5"] = out; self.res["AC-5-words"] = words

    def ac6(self):
        ok, scoreable = True, True
        for w in WS:
            pts = [(c, 48 / self.ms(48, w, c)) for c in CGRID if 3 <= self.ms(48, w, c) <= 24]
            if len(pts) < 5:
                scoreable = False
                self.say(f"AC-6 w={w}: {len(pts)} prices with 3<=m*<=24 (need 5)"); continue
            b = slope([p[0] for p in pts], [p[1] for p in pts])
            self.say(f"AC-6 w={w}: {len(pts)} prices, beta={b:.3f} (band [0.2,0.5])")
            if not (0.2 <= b <= 0.5): ok = False
        out = "NOT SCOREABLE" if not scoreable else ("HIT" if ok else "MISS")
        self.say(f"AC-6 -> {out}"); self.res["AC-6"] = out

    def ac7(self):
        ns16 = (16, 24, 32, 48)
        sl_m, sl_z = [], []
        for w in WS:
            for a in AGRID:
                ms = [self.ms(n, w, a * n) for n in ns16]
                line = f"AC-7 w={w} a={a}: m*(16,24,32,48)={ms}"
                if ms[-1] >= 3:
                    sm = slope(ns16, ms); sl_m.append(sm); line += f", m-slope={sm:.3f}"
                if ms[1] >= 3 and ms[2] >= 3 and ms[3] >= 3:
                    zs = [self.z(n, w, m) for n, m in zip((24, 32, 48), ms[1:])]
                    sz = slope((24, 32, 48), zs); sl_z.append(sz); line += f", zeta*={['%.4g' % z for z in zs]}, zeta-slope={sz:.3f}"
                self.say(line)
        ma = float(np.median(sl_m)) if len(sl_m) >= 3 else None
        mb = float(np.median(sl_z)) if len(sl_z) >= 3 else None
        oa = "NOT SCOREABLE" if ma is None else ("HIT" if 0.4 <= ma <= 0.9 else "MISS")
        ob = "NOT SCOREABLE" if mb is None else ("HIT" if mb <= -0.3 else "MISS")
        self.say(f"AC-7a median m-slope {ma} ({len(sl_m)} pairs) -> {oa}; AC-7b median zeta-slope {mb} ({len(sl_z)} pairs) -> {ob}")
        self.res["AC-7a"], self.res["AC-7b"] = oa, ob

    def ac8(self):
        if self.tabs_search is None:
            self.say("AC-8 skipped (no search tables)"); self.res["AC-8"] = None; return
        worst = 0.0
        for n in (12, 14):
            for w in WS:
                for m in range(1, n + 1):
                    a, b = self.tabs[(n, w)][m][0], self.tabs_search[(n, w)][m][0]
                    d = abs(a - b) / abs(a); worst = max(worst, d)
        ok = worst <= 1e-9
        self.say(f"AC-8 search vs exhaustive n=12,14: worst rel diff {worst:.3e} (limit 1e-9) -> {'HIT' if ok else 'MISS'}")
        self.res["AC-8"] = ok

    def ac9(self):
        fr = {}
        for n, mmax in ((48, 24), (14, 7)):
            cases = []
            for w in WS:
                for c in CGRID:
                    m = self.ms(n, w, c)
                    if 3 <= m <= mmax:
                        S = sorted(self.tabs[(n, w)][m][1]); g = np.diff(S)
                        cases.append((w, c, m, int(g.max() - g.min()), S))
            good = sum(1 for x in cases if x[3] <= 2)
            f = good / len(cases) if cases else float("nan")
            fr[n] = f
            self.say(f"AC-9 n={n}: {len(cases)} cases, {good} with gap spread <=2, fraction {f:.3f} (need >=0.8)")
            for w, c, m, sp, S in cases:
                self.say(f"    w={w} c={c:.3g} m*={m} spread={sp} S*={S}")
        out = "NOT SCOREABLE" if any(math.isnan(v) for v in fr.values()) else ("HIT" if all(v >= 0.8 for v in fr.values()) else "MISS")
        self.say(f"AC-9 -> {out}"); self.res["AC-9"] = out

    def run_all(self):
        for f in (self.ac1, self.ac2, self.ac3, self.ac4, self.ac5, self.ac6, self.ac7, self.ac8, self.ac9):
            f()
        return self.res

_zc = {}
def zeta_real(n, w, S):
    key = (n, w, tuple(S))
    if key not in _zc:
        J, K, s = solve(n, S, w)
        _zc[key] = zeta_min(s)
    return _zc[key]

if __name__ == "__main__":
    import glob, os
    from apc_search import load
    d = sys.argv[1]
    tabs, tabs_s = {}, {}
    for n in N_ALL:
        for w in WS:
            ex = os.path.join(d, f"exh_n{n}_w{int(w)}.json"); hs = os.path.join(d, f"hs_n{n}_w{int(w)}.json")
            if os.path.exists(hs): tabs_s[(n, w)] = load(hs)
            if os.path.exists(ex): tabs[(n, w)] = load(ex)
            elif os.path.exists(hs): tabs[(n, w)] = tabs_s[(n, w)]
    sc = Scorer(tabs, zeta_real, tabs_s)
    sc.run_all()
    open(os.path.join(d, "apc_results.out"), "w").write("\n".join(sc.out) + "\n")
    json.dump({k: v for k, v in sc.res.items()}, open(os.path.join(d, "apc_results.json"), "w"), default=str)
