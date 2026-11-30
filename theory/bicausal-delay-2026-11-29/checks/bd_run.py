#!/usr/bin/env python3
"""bd_run.py: the locked BICAUSAL-DELAY global search (theory/bicausal-delay-2026-11-29/PREREG.md sections 1-3, 5).

NOT RUN AT ANY SCORED OR REPORTED POINT BEFORE THE LOCK, THE HELPER HASHES (LOCK_HELPERS.txt) AND THE COMMITTED GATE READ
(gate_read.md) ARE PUSHED (PREREG.md section 7; process/PREREG_GATE.md:27).

Usage (always nice -n 19, one BLAS thread; this file sets the four thread variables to 1 before numpy loads):
  bd_run.py plan                                   list the items in the priority order of PREREG.md section 3
  bd_run.py item --cost heat|r1 --setting I --delay I [--lam I] [--lam-value X] --out FILE
  bd_run.py calibrate --out FILE                   lambda_cal of PREREG.md section 5.6 (ii), reference, tau = 0
  bd_run.py drive --outdir DIR                     the scored run: every item of `plan`, 6 workers, 24 CPU-hours
  --toy (item, calibrate, drive; drive --toy runs heat, R1 at lambda 1, the calibration and R1c, all at the toy point): the launch-rule toy inputs of PREREG.md section 7 step 2, none of them a scored or reported
        point: (w, w_x) = (5, 0.7), gamma_cap*tau = 0.05, stage start counts divided by 8 (see DEVIATIONS.md D1 for how
        the division is read). In toy mode --setting/--delay are ignored and the generator indices are setting 5,
        delay 5 (outside every scored index).

The costs are J(v, w, wx, tau, kind, lam) of theory/bicausal-2026-11-29/checks/delay_model.py, imported unchanged
(sha256 pinned in LOCK.txt). Nothing here reads a scored output to decide anything; the scorer is bd_score.py.

Search, per item (PREREG.md section 3):
  stage 1  the full product grid ln g in {-3..5}, c in {0,1e-4,3e-4,1e-3,3e-3,1e-2,3e-2,0.1,0.3,0.6,0.9,0.999}, both judges
  stage 2  L-BFGS-B in the box (ftol 1e-14, gtol 1e-10, maxiter 3000, SciPy finite-difference gradients) from
           (a) the lowest grid points, skipping any within one grid step in every coordinate of one already taken
               (16 R1, 64 heat);
           (b) random starts (32 R1, 128 heat): per start, in this draw order, ln gA ~ U[-3,5], cA, ln gB ~ U[-3,5], cB,
               with c ~ U[0,0.999] for the first half and c = exp(U[ln 1e-5, ln 0.999]) for the second half;
               generator default_rng([20261129, cost, setting, delay, lam]);
           (c) the 8 structured starts of PREREG.md section 3 item 2(c)
  stage 3  a second batch drawn as (b) from default_rng([20261130, cost, setting, delay, lam]) (16 R1, 64 heat)
  polish   L-BFGS-B from the best design, ftol 1e-16, gtol 1e-12 (maxiter 3000); for R1 the polished J is recomputed with
           the information-rate quadrature at epsrel 1e-11 (delay_model.mi_rate's own integrand and _int, with only the
           tolerance changed, by binding _int for the duration of the call; delay_model is not edited)
  settled, completeness (i)-(iv), guards and the basin table as written in PREREG.md section 3 items 5, 6, 8.
Index orders: cost 0 heat, 1 R1; settings (10,0.5),(10,1),(10,2),(3,1),(30,1); delays 0.1,0.3,1.0,0.001,0.01;
lam 1, 0.25, 4, and 3 for lambda_cal; 0 for heat.
Per-item cap 3 CPU-hours (process CPU time): when passed the item stops and is written with status `not settled`
(stopped = true). Fixed counts only: no adaptive stopping, no extra starts.
"""
import os
for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import argparse, contextlib, json, subprocess, sys, time, warnings
warnings.filterwarnings("ignore")
import numpy as np
from scipy.optimize import minimize, minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.normpath(os.path.join(HERE, "..", "..", "bicausal-2026-11-29", "checks"))
sys.path.insert(0, MODEL_DIR)
import delay_model as DM  # noqa: E402  used unchanged

SETTINGS = [(10.0, 0.5), (10.0, 1.0), (10.0, 2.0), (3.0, 1.0), (30.0, 1.0)]
REF = 1
DELAYS = [0.1, 0.3, 1.0, 0.001, 0.01]          # gamma_cap * tau
LAMS = [1.0, 0.25, 4.0]                         # index 3 = lambda_cal
TOY_SETTING, TOY_EPS, TOY_SET_IDX, TOY_DELAY_IDX = (5.0, 0.7), 0.05, 5, 5
BOUNDS = [(-3.0, 5.0), (0.0, 0.999), (-3.0, 5.0), (0.0, 0.999)]
LG_GRID = [-3, -2, -1, 0, 1, 2, 3, 4, 5]
C_GRID = [0, 1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 3e-2, 0.1, 0.3, 0.6, 0.9, 0.999]
STRUCTURED = [(5, 0.003, 5, 0.003), (5, 0.0007, 5, 0.0009), (5, 0, 5, 0.3), (5, 0.3, 5, 0), (0, 0.5, 0, 0.5),
              (-2, 0.9, -2, 0.9), (5, 0.003, 0, 0.3), (0, 0.3, 5, 0.003)]
COUNTS = {"heat": dict(a=64, b=128, c=8, s3=64), "r1": dict(a=16, b=32, c=8, s3=16)}
SETTLE_TOL = {"heat": 1e-7, "r1": 1e-6}
OPT = dict(ftol=1e-14, gtol=1e-10, maxiter=3000)
POLISH = dict(ftol=1e-16, gtol=1e-12, maxiter=3000)
ITEM_CAP_S = 3 * 3600.0
BUDGET_S = 24 * 3600.0
WORKERS = 6


class Timeout(Exception):
    pass


def toy_counts(n):
    return max(1, int(np.ceil(n / 8)))


@contextlib.contextmanager
def epsrel_11():
    """mi_rate passes epsrel=1e-9 to _int; bind _int so the same integrand is integrated at epsrel 1e-11."""
    orig = DM._int
    DM._int = lambda f, g, epsrel=1e-11: orig(f, g, epsrel=1e-11)
    try:
        yield
    finally:
        DM._int = orig


def cost_fn(kind, w, wx, tau, lam):
    k = "heat" if kind == "heat" else "ri"
    return lambda v: DM.J(np.asarray(v, float), w, wx, tau, k, lam)


def J_fine(kind, v, w, wx, tau, lam):
    if kind == "heat":
        return DM.J(np.asarray(v, float), w, wx, tau, "heat", lam)
    with epsrel_11():
        return DM.J(np.asarray(v, float), w, wx, tau, "ri", lam)


def random_starts(rng, n):
    out = []
    for i in range(n):
        if i < n // 2:
            lgA = rng.uniform(-3, 5); cA = rng.uniform(0, 0.999); lgB = rng.uniform(-3, 5); cB = rng.uniform(0, 0.999)
        else:
            lo, hi = np.log(1e-5), np.log(0.999)
            lgA = rng.uniform(-3, 5); cA = np.exp(rng.uniform(lo, hi)); lgB = rng.uniform(-3, 5); cB = np.exp(rng.uniform(lo, hi))
        out.append([float(lgA), float(cA), float(lgB), float(cB)])
    return out


def grid_points():
    for i1, a in enumerate(LG_GRID):
        for j1, b in enumerate(C_GRID):
            for i2, c in enumerate(LG_GRID):
                for j2, d in enumerate(C_GRID):
                    yield (i1, j1, i2, j2), [float(a), float(b), float(c), float(d)]


def lowest_grid(grid, n):
    taken = []
    for idx, v, f in sorted(grid, key=lambda t: t[2]):
        if len(taken) >= n:
            break
        if any(all(abs(p - q) <= 1 for p, q in zip(idx, t[0])) for t in taken):
            continue
        taken.append((idx, v, f))
    return [t[1] for t in taken]


def describe(v, w, wx, tau):
    SAA, SBB, L, QA, QB = DM.parts(np.asarray(v, float), tau)
    gA, gB = float(np.exp(v[0])), float(np.exp(v[2]))
    kA, kB = gA * v[1], gB * v[3]
    return dict(v=[float(x) for x in v], s=DM.signed_A(np.asarray(v, float)), cA=float(v[1]), cB=float(v[3]),
                kA=float(kA), kB=float(kB), gA_tau=gA * tau, gB_tau=gB * tau, QA=float(QA), QB=float(QB),
                Qsum=float(QA + QB), E_xA2=float(SAA), E_xB2=float(SBB), E_l=float(L))


def kkt(f, v, Jv):
    h, out, ok = 1e-6, [], True
    for i, (lo, hi) in enumerate(BOUNDS):
        e = np.zeros(4); e[i] = h
        x = np.asarray(v, float)
        if abs(x[i] - lo) <= 1e-12:
            d = (f(x + e) - Jv) / h; good = d >= -1e-6; kind = "lower bound, inward"
        elif abs(x[i] - hi) <= 1e-12:
            d = (f(x - e) - Jv) / h; good = d >= -1e-6; kind = "upper bound, inward"
        else:
            d = (f(x + e) - f(x - e)) / (2 * h); good = abs(d) <= 1e-5 * max(1.0, abs(Jv)); kind = "interior"
        out.append(dict(coord=i, kind=kind, deriv=float(d), ok=bool(good)))
        ok = ok and good
    return ok, out


def moments_check(v, tau):
    gA, cA, gB, cB = float(np.exp(v[0])), float(v[1]), float(np.exp(v[2])), float(v[3])
    m = DM.moments(gA, cA, gB, cB, tau)
    sp = DM.moments_spectral(gA, cA, gB, cB, tau)
    rel = [abs(a - b) / abs(b) if abs(b) > 0 else (0.0 if abs(a - b) <= 1e-14 else float("inf")) for a, b in zip(m[:4], sp)]
    ok = m[4] < 1e-9 and all(r <= 1e-7 or abs(a - b) <= 1e-14 for r, a, b in zip(rel, m[:4], sp))
    return dict(residual=float(m[4]), bvp=[float(x) for x in m[:4]], spectral=[float(x) for x in sp], rel=rel, ok=bool(ok))


def run_item(kind, si, di, li, lam_value, toy):
    c0 = time.process_time()
    if toy:
        (w, wx), eps, si_rng, di_rng = TOY_SETTING, TOY_EPS, TOY_SET_IDX, TOY_DELAY_IDX
    else:
        (w, wx), eps, si_rng, di_rng = SETTINGS[si], DELAYS[di], si, di
    lam = 1.0 if kind == "heat" else (lam_value if li == 3 else LAMS[li])
    li_rng = 0 if kind == "heat" else li
    ci = 0 if kind == "heat" else 1
    tau = eps * np.exp(-5.0)
    counts = {k: (toy_counts(n) if toy else n) for k, n in COUNTS[kind].items()}
    f = cost_fn(kind, w, wx, tau, lam)
    rec = dict(cost=kind, setting_index=si_rng, delay_index=di_rng, lam_index=li_rng, w=w, wx=wx, gamma_cap_tau=eps,
               tau=tau, lam=lam, toy=toy, counts=counts, stopped=False, status=None)
    t_stage = {}

    def check():
        if time.process_time() - c0 > ITEM_CAP_S:
            raise Timeout()

    starts_out = []
    try:
        t = time.process_time(); grid = []
        for n, (idx, v) in enumerate(grid_points()):
            if n % 100 == 0:
                check()
            grid.append((idx, v, f(v)))
        t_stage["grid"] = time.process_time() - t
        rec["grid_n"] = len(grid)
        rec["grid_best"] = dict(v=min(grid, key=lambda g: g[2])[1], J=min(g[2] for g in grid))
        starts = [("a", v) for v in lowest_grid(grid, counts["a"])]
        starts += [("b", v) for v in random_starts(np.random.default_rng([20261129, ci, si_rng, di_rng, li_rng]), counts["b"])]
        starts += [("c", list(map(float, v))) for v in STRUCTURED[:counts["c"]]]
        starts += [("s3", v) for v in random_starts(np.random.default_rng([20261130, ci, si_rng, di_rng, li_rng]), counts["s3"])]
        del grid
        for cls, v0 in starts:
            t = time.process_time()
            r = minimize(f, np.asarray(v0, float), method="L-BFGS-B", bounds=BOUNDS, options=OPT,
                         callback=lambda xk: check())
            starts_out.append(dict(cls=cls, start=v0, J=float(r.fun), v=[float(x) for x in r.x],
                                   s=DM.signed_A(r.x), nit=int(r.nit), msg=str(r.message), cpu_s=time.process_time() - t))
            check()
    except Timeout:
        rec.update(stopped=True, status="not settled", starts=starts_out, t_stage=t_stage,
                   cpu_s=time.process_time() - c0)
        return rec
    t_stage["starts"] = sum(s["cpu_s"] for s in starts_out)
    rec["starts"] = starts_out
    tol = SETTLE_TOL[kind]
    s12 = [s for s in starts_out if s["cls"] != "s3"]
    s3 = [s for s in starts_out if s["cls"] == "s3"]
    best = min(starts_out, key=lambda s: s["J"])
    best12 = min(s12, key=lambda s: s["J"])["J"]
    best3 = min((s["J"] for s in s3), default=float("inf"))
    near = [s for s in starts_out if abs(s["J"] - best["J"]) <= tol * abs(best["J"])]
    try:
        t = time.process_time()
        r = minimize(f, np.asarray(best["v"], float), method="L-BFGS-B", bounds=BOUNDS, options=POLISH,
                     callback=lambda xk: check())
        vp = [float(x) for x in r.x]
        Jp = J_fine(kind, vp, w, wx, tau, lam)
        ff = (lambda v: J_fine(kind, v, w, wx, tau, lam))
        kkt_ok, kkt_rows = kkt(ff, vp, Jp)
        mc = moments_check(vp, tau)
        t_stage["polish_checks"] = time.process_time() - t
    except Timeout:
        rec.update(stopped=True, status="not settled", t_stage=t_stage, cpu_s=time.process_time() - c0)
        return rec
    s_best, s_pol = best["s"], DM.signed_A(np.asarray(vp))
    s_near = [s["s"] for s in near]
    if s_best is None or s_pol is None or any(x is None for x in s_near):
        err, agree = None, False
    else:
        err = max(max(abs(x - s_best) for x in s_near), abs(s_pol - s_best))
        agree = (max(s_near) - min(s_near)) <= 0.005
    classes = sorted({s["cls"] for s in near})
    settled_core = len(near) >= 3 and len(classes) >= 2 and agree
    comp_i = best3 >= best12 - tol * abs(best12)
    basins = {}
    for s in starts_out:
        key = (round(s["v"][0], 3), round(s["v"][1], 5), round(s["v"][2], 3), round(s["v"][3], 5))
        b = basins.setdefault(key, dict(design=list(key), J=s["J"], s=s["s"], cA=s["v"][1], cB=s["v"][3], n=0))
        b["n"] += 1
        if s["J"] < b["J"]:
            b.update(J=s["J"], s=s["s"], cA=s["v"][1], cB=s["v"][3])
    basin_table = sorted(basins.values(), key=lambda b: b["J"])
    guard = any(abs(vp[i] - 0.999) <= 1e-3 for i in (1, 3))
    edge = any(abs(vp[i] + 3.0) <= 1e-6 for i in (0, 2))
    settled = bool(settled_core and comp_i and kkt_ok and mc["ok"] and len(basin_table) > 0)
    status = "settled" if settled else "not settled"
    rec.update(status=status, settled=settled, best=dict(J=best["J"], v=best["v"], s=s_best, cls=best["cls"]),
               best_stage12_J=best12, best_stage3_J=best3, n_at_best=len(near), classes_at_best=classes,
               s_at_best_starts=s_near, s_agree_0p005=agree,
               polished=dict(J=Jp, J_optimizer=float(r.fun), **describe(vp, w, wx, tau)),
               error_budget=err, completeness=dict(i_stage3_no_lower=bool(comp_i), ii_kkt=bool(kkt_ok), kkt=kkt_rows,
                                                    iii_moments=mc, iv_basins=len(basin_table)),
               basin_table=basin_table, guard_hit=bool(guard), box_edge=bool(edge), t_stage=t_stage,
               cpu_s=time.process_time() - c0)
    return rec


def sym_copy(kind, w, wx, lam):
    f = lambda c: DM.J(np.array([5.0, c, 5.0, c]), w, wx, 0.0, "heat" if kind == "heat" else "ri", lam)
    return float(minimize_scalar(f, bounds=(0.0, 0.999), method="bounded", options=dict(xatol=1e-10)).x)


def calibrate(toy):
    c0 = time.process_time()
    w, wx = TOY_SETTING if toy else SETTINGS[REF]
    c_heat = sym_copy("heat", w, wx, 1.0)
    lo, hi = -8.0, 0.0
    c_lo, c_hi = sym_copy("r1", w, wx, 10 ** lo), sym_copy("r1", w, wx, 10 ** hi)
    visited = [(lo, c_lo), (hi, c_hi)]
    rec = dict(toy=toy, w=w, wx=wx, c_heat_sym=c_heat, c_r1_at_lam_1e_8=c_lo, c_r1_at_lam_1=c_hi)
    if c_lo < c_heat or c_hi > c_heat:
        rec.update(found=False, reason="bracket: R1 copy level at 1e-8 below heat" if c_lo < c_heat
                   else "bracket: R1 copy level at 1 above heat", lam_cal=None, cpu_s=time.process_time() - c0)
        return rec
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        cm = sym_copy("r1", w, wx, 10 ** mid)
        visited.append((mid, cm))
        if cm > c_heat:
            lo = mid
        else:
            hi = mid
    vs = sorted(visited)
    mono = all(b[1] <= a[1] + 1e-9 for a, b in zip(vs, vs[1:]))
    lam_cal = 10 ** (0.5 * (lo + hi))
    rec.update(found=bool(mono), reason=None if mono else "copy level not monotone on the bracket",
               lam_cal=lam_cal if mono else None, c_r1_at_lam_cal=sym_copy("r1", w, wx, lam_cal),
               visited=vs, cpu_s=time.process_time() - c0)
    return rec


def plan(toy=False):
    if toy:
        return [("heat", TOY_SET_IDX, TOY_DELAY_IDX, 0), ("r1", TOY_SET_IDX, TOY_DELAY_IDX, 0),
                ("r1", TOY_SET_IDX, TOY_DELAY_IDX, 3)]
    items = [("heat", s, 1, 0) for s in range(5)]
    items += [("r1", s, 1, 0) for s in range(5)]
    items += [(c, REF, d, 0) for d in (0, 2) for c in ("heat", "r1")]
    items += [("r1", REF, 1, l) for l in (1, 2)]
    items += [(c, REF, d, 0) for d in (3, 4) for c in ("heat", "r1")]
    items += [("r1", REF, d, 3) for d in (4, 1)]          # R1c, needs lambda_cal
    return items


def name(item):
    return "%s_s%d_d%d_l%d.json" % item


def proc_cpu(pid):
    try:
        with open("/proc/%d/stat" % pid) as fh:
            p = fh.read().rsplit(")", 1)[1].split()
        return (int(p[11]) + int(p[12])) / os.sysconf("SC_CLK_TCK")
    except OSError:
        return 0.0


def drive(outdir, toy=False):
    os.makedirs(outdir, exist_ok=True)
    log = open(os.path.join(outdir, "drive.log"), "a")
    say = lambda m: (log.write(time.strftime("%Y-%m-%d %H:%M:%S ") + m + "\n"), log.flush())
    me = os.path.abspath(__file__)
    queue = plan(toy)
    tflag = ["--toy"] if toy else []
    say("drive toy=%s items %d" % (toy, len(queue)))
    running, done_cpu, lam_cal, interrupted = {}, 0.0, "pending", False
    while queue or running:
        for pid in list(running):
            r = os.wait4(pid, os.WNOHANG)
            if r[0]:
                done_cpu += r[2].ru_utime + r[2].ru_stime
                say("done %s cpu %.1f" % (running.pop(pid), r[2].ru_utime + r[2].ru_stime))
        used = done_cpu + sum(proc_cpu(p) for p in running)
        if used > BUDGET_S:
            for pid, it in running.items():
                os.kill(pid, 9); os.waitpid(pid, 0); say("interrupted %s (budget)" % (it,))
            for it in queue:
                say("not run %s (budget)" % (it,))
            interrupted = True
            break
        while queue and len(running) < WORKERS:
            it = queue[0]
            extra = []
            if it[3] == 3:
                if lam_cal == "pending":
                    if running:
                        break
                    subprocess.run([sys.executable, me, "calibrate", "--out", os.path.join(outdir, "calibrate.json")] + tflag,
                                   check=True)
                    cal = json.load(open(os.path.join(outdir, "calibrate.json")))
                    done_cpu += cal["cpu_s"]
                    lam_cal = cal["lam_cal"] if cal["found"] else None
                    say("calibrate found=%s lam_cal=%s" % (cal["found"], lam_cal))
                if lam_cal is None:
                    queue.pop(0); say("not run %s (lambda_cal not found)" % (it,)); continue
                extra = ["--lam-value", repr(lam_cal)]
            queue.pop(0)
            p = subprocess.Popen([sys.executable, me, "item", "--cost", it[0], "--setting", str(it[1]),
                                  "--delay", str(it[2]), "--lam", str(it[3]), "--out", os.path.join(outdir, name(it))] + extra + tflag)
            running[p.pid] = it
            say("start %s pid %d" % (it, p.pid))
        time.sleep(5)
    say("finished interrupted=%s cpu_total %.1f" % (interrupted, done_cpu))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["plan", "item", "calibrate", "drive"])
    ap.add_argument("--cost", choices=["heat", "r1"])
    ap.add_argument("--setting", type=int, default=REF)
    ap.add_argument("--delay", type=int, default=1)
    ap.add_argument("--lam", type=int, default=0)
    ap.add_argument("--lam-value", type=float, default=None)
    ap.add_argument("--out")
    ap.add_argument("--outdir")
    ap.add_argument("--toy", action="store_true")
    a = ap.parse_args()
    if a.mode == "plan":
        for it in plan(a.toy):
            print(name(it))
        return
    if a.mode == "drive":
        drive(a.outdir, a.toy)
        return
    rec = calibrate(a.toy) if a.mode == "calibrate" else run_item(a.cost, a.setting, a.delay, a.lam, a.lam_value, a.toy)
    with open(a.out, "w") as fh:
        json.dump(rec, fh, indent=1, sort_keys=True, default=lambda o: o.item() if hasattr(o, "item") else str(o))
        fh.write("\n")


if __name__ == "__main__":
    main()
