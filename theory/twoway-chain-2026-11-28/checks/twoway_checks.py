"""Checks for theory/twoway-chain-2026-11-28 (PREREG.md section 3). Units R=1 (kappa=1/4), r=1, z=1.
Run: nice -n 19 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python3 twoway_checks.py
Arms: D (B=I, stake on every x_k and flow price p), E (B=e_n, same cost), F (B=e_n, stake on x_1 only, p=0)."""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import sys, csv
import numpy as np, scipy.linalg as sla, mpmath as mp

KAPPA, R_, RR = 0.25, 1.0, 1.0           # kappa, cutoff R = 2 sqrt(kappa), drag price r
WS = [0.01, 1.0, 100.0]                  # w;  c0 = sqrt(w/r) = eta (R=1);  theta = 16 w
PS = [0.0, 1.0]
NS = list(range(2, 65)) + [96, 128]
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); OUT.append(s)

def build(n, arm, w, p):
    L = KAPPA * (2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1))
    A = np.block([[np.zeros((n, n)), np.eye(n)], [-L, np.zeros((n, n))]])
    if arm == "D":
        Bm = np.eye(n)
    else:
        Bm = np.zeros((n, 1)); Bm[n - 1, 0] = 1.0
    B = np.vstack([np.zeros((n, Bm.shape[1])), Bm])
    if arm == "F":
        qd = np.zeros(2 * n); qd[0] = w
    else:
        qd = np.concatenate([w * np.ones(n), p * np.ones(n)])
    Q = np.diag(qd)
    return A, B, Q, np.eye(B.shape[1]) * RR

def poles_are(A, B, Q, Rm):
    P = sla.solve_continuous_are(A, B, Q, Rm)
    K = np.linalg.solve(Rm, B.T @ P)
    res = A.T @ P + P @ A - P @ B @ np.linalg.solve(Rm, B.T @ P) + Q
    rel = np.linalg.norm(res) / (1 + np.linalg.norm(P))
    return np.linalg.eigvals(A - B @ K), rel

def poles_ham(A, B, Q, Rm):
    N = A.shape[0]
    H = np.block([[A, -B @ np.linalg.solve(Rm, B.T)], [-Q, -A.T]])
    ev = np.linalg.eigvals(H)
    return ev[ev.real < 0]

def hd(a, b):                              # Hausdorff distance between two finite complex sets
    d = np.abs(a[:, None] - b[None, :])
    return max(d.min(axis=1).max(), d.min(axis=0).max())

def zetas(s):
    return -s.real / np.abs(s)

def stats(s):
    z = zetas(s); up = s[s.imag > 1e-12]
    mid = up[np.argmin(np.abs(up.imag - R_ * np.sin(np.pi / 4)))] if len(up) else None
    zmid = float(-mid.real / abs(mid)) if mid is not None else float("nan")
    ups = up[np.argsort(up.imag)]
    zlow = [float(-q.real / abs(q)) for q in ups[:3]]
    return dict(zmin=float(z.min()), amin=float((-s.real).min()), zmid=zmid, zlow=zlow,
                imag_at_min=float(abs(s[np.argmin(z)].imag)))

def d_closed(n, w, p):
    c0 = np.sqrt(w / RR); out = []
    for j in range(1, n + 1):
        lam = 4 * KAPPA * np.sin(j * np.pi / (2 * (n + 1))) ** 2
        om2 = np.sqrt(lam ** 2 + c0 ** 2); k1 = om2 - lam; k2 = np.sqrt(2 * k1 + p / RR)
        out += list(np.roots([1, k2, om2]))
    return np.array(out, dtype=complex)

def f_closed(n, theta):
    mp.mp.dps = 60
    U = [mp.mpf(1), None]
    # U_n via recurrence as coefficient lists (low to high) in x
    c0 = [mp.mpf(1)]; c1 = [mp.mpf(0), mp.mpf(2)]
    if n == 0: pol = c0
    elif n == 1: pol = c1
    else:
        a, b = c0, c1
        for _ in range(2, n + 1):
            nxt = [mp.mpf(0)] * (len(b) + 1)
            for i, v in enumerate(b): nxt[i + 1] += 2 * v
            for i, v in enumerate(a): nxt[i] -= v
            a, b = b, nxt
        pol = b
    sq = mp.sqrt(theta); res = []
    for sign in (1, -1):
        q = list(pol); q[0] = q[0] - sign * 1j * sq        # U_n(x) -/+ i sqrt(theta)
        roots = mp.polyroots(q[::-1], maxsteps=400, extraprec=240)
        for x in roots:
            s2 = 2 * mp.mpf(KAPPA) * (x - 1)
            s = mp.sqrt(s2)
            if s.real > 0: s = -s
            res.append(complex(s))
    return np.array(res, dtype=complex)

rows = []        # arm, p, w, n, zmin, amin, zmid, z1,z2,z3, imag_at_min
res_pole = {}    # (arm,w,p,n) -> dict
flags = {k: True for k in ("D1", "D2", "F2", "resid")}
worst = {"D1": 0.0, "D2": 0.0, "F2": 0.0, "ham": 0.0, "resid": 0.0}
say("== twoway chain checks; R=1, kappa=1/4, r=1; n=2..64 plus 96,128")
for arm in ("D", "E", "F"):
    for w in WS:
        for p in (PS if arm != "F" else [0.0]):
            for n in NS:
                A, B, Q, Rm = build(n, arm, w, p)
                s, rel = poles_are(A, B, Q, Rm)
                worst["resid"] = max(worst["resid"], rel)
                sh = poles_ham(A, B, Q, Rm)
                dh = hd(s, sh) if len(sh) == len(s) else float("inf")
                worst["ham"] = max(worst["ham"], dh)
                st = stats(s); res_pole[(arm, w, p, n)] = st
                rows.append([arm, p, w, n, st["zmin"], st["amin"], st["zmid"], *st["zlow"], st["imag_at_min"], rel, dh])
                if arm == "D" and n <= 64:
                    dd = hd(s, d_closed(n, w, p)); worst["D1"] = max(worst["D1"], dd)
                    # D2: zeta_min equals zeta(lambda_n) and the lower bound
                    lam = 4 * KAPPA * np.sin(n * np.pi / (2 * (n + 1))) ** 2
                    c0 = np.sqrt(w / RR); om2 = np.sqrt(lam ** 2 + c0 ** 2)
                    z2 = 0.5 * (1 - lam / om2) + p / (4 * RR * om2)
                    worst["D2"] = max(worst["D2"], abs(st["zmin"] - np.sqrt(z2)))
                    lb = np.sin(0.5 * np.arctan(c0 / R_ ** 2))
                    if st["zmin"] < lb - 1e-12: flags["D2"] = False
                if arm == "F" and 2 <= n <= 48:
                    theta = w / (RR * KAPPA ** 2)
                    fc = f_closed(n, theta); dd = hd(s, fc)
                    worst["F2"] = max(worst["F2"], dd)
say(f"max Riccati residual (rel)           : {worst['resid']:.2e}  (bar 1e-9)")
say(f"max |ARE poles - Hamiltonian poles|  : {worst['ham']:.2e}  (bar 1e-8; second method)")
say(f"OW-D1 max |poles - modal closed form| (n<=64): {worst['D1']:.2e}  (bar 1e-8) -> {'HIT' if worst['D1']<=1e-8 and worst['resid']<=1e-9 else 'MISS'}")
say(f"OW-D2 max |zmin - zeta(lambda_n)|            : {worst['D2']:.2e}  bound zeta>=sin(atan(eta)/2) holds: {flags['D2']}")
say(f"OW-F2 max |ARE poles - roots U_n^2+theta| (n<=48): {worst['F2']:.2e}  (bar 1e-7) -> {'HIT' if worst['F2']<=1e-7 else 'MISS'}")

def z(arm, w, p, n): return res_pole[(arm, w, p, n)]
def outcome(r):
    if r <= 0.5: return "VANISHES"
    if r >= 0.9: return "BOUNDED"
    return "MIXED"
say("\n== zeta_min(n) and decay gap a_min(n); outcome words from zeta_min(64)/zeta_min(16)")
arm_out = {}
for arm in ("D", "E", "F"):
    outs = []
    for w in WS:
        for p in (PS if arm != "F" else [0.0]):
            r = z(arm, w, p, 64)["zmin"] / z(arm, w, p, 16)["zmin"]
            ra = z(arm, w, p, 64)["amin"] / z(arm, w, p, 16)["amin"]
            ns = np.array([16, 32, 64, 96, 128]); zz = np.array([z(arm, w, p, int(k))["zmin"] for k in ns])
            slope = np.polyfit(np.log(ns), np.log(zz), 1)[0]
            o = outcome(r); outs.append(o)
            say(f"arm {arm} w={w:<5} p={p:g} zmin(8)={z(arm,w,p,8)['zmin']:.5f} (16)={z(arm,w,p,16)['zmin']:.5f} (32)={z(arm,w,p,32)['zmin']:.5f} (64)={z(arm,w,p,64)['zmin']:.5f} (128)={z(arm,w,p,128)['zmin']:.5f}"
                f" | ratio64/16={r:.4f} -> {o} | amin ratio={ra:.4f} | slope(16..128)={slope:.3f}")
    arm_out[arm] = "VANISHES" if all(o == "VANISHES" for o in outs) else ("BOUNDED" if all(o == "BOUNDED" for o in outs) else "MIXED")
    say(f"ARM {arm} outcome: {arm_out[arm]}  (settings: {outs})")
# OW-F3 mid-band scaling
ok_f3 = True; say("\n== OW-F3 n*zeta_mid(n), arm F (and E for comparison)")
for arm in ("F", "E"):
    for w in WS:
        for p in (PS if arm != "F" else [0.0]):
            v = [n * z(arm, w, p, n)["zmid"] for n in (16, 32, 64)]
            q = 64 * z(arm, w, p, 64)["zmid"] / (16 * z(arm, w, p, 16)["zmid"])
            good = all(0.05 <= t <= 5 for t in v) and 0.5 <= q <= 2
            if arm == "F": ok_f3 &= good
            say(f"arm {arm} w={w:<5} p={p:g} n*zmid(16,32,64)={v[0]:.4f},{v[1]:.4f},{v[2]:.4f} ratio64/16={q:.3f} {'in-band' if good else 'OUT'}")
# bars
f1 = arm_out["F"] == "VANISHES"; e1 = arm_out["E"] == "VANISHES"; d2 = arm_out["D"] == "BOUNDED" and worst["D2"] <= 1e-8 and flags["D2"]
e2 = all(z("E", w, p, 64)["amin"] <= 0.5 * z("E", w, p, 16)["amin"] for w in WS for p in PS)
f2g = all(z("F", w, 0.0, 64)["amin"] <= 0.5 * z("F", w, 0.0, 16)["amin"] for w in WS)
say("\n== bars")
say(f"OW-D1 {'HIT' if worst['D1']<=1e-8 and worst['resid']<=1e-9 else 'MISS'}")
say(f"OW-D2 {'HIT' if d2 else 'MISS'}")
say(f"OW-F1 {'HIT' if f1 else 'MISS'}  (arm F outcome {arm_out['F']})")
say(f"OW-F2 {'HIT' if worst['F2']<=1e-7 else 'MISS'}")
say(f"OW-F3 {'HIT' if ok_f3 else 'MISS'}")
say(f"OW-E1 {'HIT' if e1 else 'MISS'}  (arm E outcome {arm_out['E']})")
say(f"OW-E2 {'HIT' if (e2 and f2g) else 'MISS'}  (E all six: {e2}; F all three: {f2g})")
say(f"Summary: D {arm_out['D']}, E {arm_out['E']}, F {arm_out['F']}  -> " + (
    "Outcome V" if (arm_out['D']=="BOUNDED" and arm_out['E']=="VANISHES" and arm_out['F']=="VANISHES") else
    "Outcome B" if all(v=="BOUNDED" for v in arm_out.values()) else "MIXED"))
# comparison with the one-way chain of #310
say("\n== one-way chain (#310) zeta_n = sin(pi/2n) for comparison: " + ", ".join(f"n={n}: {np.sin(np.pi/(2*n)):.5f}" for n in (8, 16, 32, 64, 128)))
with open(os.path.join(HERE, "zeta_table.csv"), "w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["arm", "p", "w", "n", "zeta_min", "decay_gap_a_min", "zeta_mid", "zeta_low1", "zeta_low2", "zeta_low3", "abs_imag_at_zeta_min", "riccati_resid_rel", "hamiltonian_hausdorff"])
    for r in rows: wr.writerow([r[0], r[1], r[2], r[3]] + [f"{x:.10g}" for x in r[4:]])
with open(os.path.join(HERE, "twoway_checks.out"), "w") as f: f.write("\n".join(OUT) + "\n")
