#!/usr/bin/env python3
"""bd_score.py: the locked BICAUSAL-DELAY scorer (theory/bicausal-delay-2026-11-29/PREREG.md sections 2, 4, 5.5, 5.6, 6).

Usage: bd_score.py DIR [--toy]
Reads the item files bd_run.py wrote in DIR (names from `bd_run.py plan`) and prints the score. It runs no search; it
evaluates delay_model.J only for the REPORTED cross-evaluations of PREREG.md section 3 item 7. With --toy it scores the
toy point (setting index 5, delay index 5) through the same point function and then runs BD-T1/BD-T2/BD-T3 on the
scored keys, which are absent in toy mode, so every scored point reads `not run`.

Per point (a setting at a delay; heat against R1 at a given lambda):
  labels that make it not resolved: not run, not settled, guard-hit, box-edge, no-copy, measurement/code (error budget
  e_heat + e_R1 > 0.005 for BD-T1/BD-T3; e_heat > 0.005 for BD-T2);
  s = s at the polished (reported) optimum; Delta s = s_heat - s_R1, class '>' (> +0.01), '0' (|.| <= 0.01), '<' (< -0.01);
  section 6 labels (no effect on the score): near-stop (both max(cA, cB) < 0.03), copy-level split, heat Q_A + Q_B < 0
  (open sign convention, BICAUSAL.md section 7), a polished optimum away from the cap (gamma_i tau reported).
"""
import os
for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import json, sys, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bd_run as R  # noqa: E402  same constants, same delay_model import, same fine quadrature
DM = R.DM
DS, EB = 0.01, 0.005


def load(d, kind, si, di, li):
    p = os.path.join(d, R.name((kind, si, di, li)))
    return json.load(open(p)) if os.path.exists(p) else None


def item_label(r):
    if r is None:
        return "not run"
    if r.get("stopped") or r.get("status") != "settled":
        return "not settled"
    if r["guard_hit"]:
        return "guard-hit"
    if r["box_edge"]:
        return "box-edge"
    if r["polished"]["s"] is None:
        return "no-copy"
    return None


def cls(x):
    return ">" if x > DS else ("<" if x < -DS else "0")


def point(d, si, di, li, need_r1=True):
    h, r = load(d, "heat", si, di, 0), (load(d, "r1", si, di, li) if need_r1 else None)
    out = dict(setting=si, delay=di, lam_index=li, heat=item_label(h), r1=item_label(r) if need_r1 else "n/a",
               notes=[])
    for tag, x in (("heat", h), ("r1", r)):
        if x is not None and x.get("polished"):
            p = x["polished"]
            out[tag + "_opt"] = dict(J=p["J"], s=p["s"], v=p["v"], cA=p["cA"], cB=p["cB"], kA=p["kA"], kB=p["kB"],
                                     QA=p["QA"], QB=p["QB"], Qsum=p["Qsum"], gA_tau=p["gA_tau"], gB_tau=p["gB_tau"],
                                     e=x["error_budget"], n_basins=len(x["basin_table"]), lam=x["lam"], cpu_s=x["cpu_s"])
            if max(p["v"][0], p["v"][2]) < 5.0 - 1e-9 or min(p["v"][0], p["v"][2]) < 5.0 - 1e-9:
                out["notes"].append("%s optimum away from the cap: gA tau %.4g, gB tau %.4g" % (tag, p["gA_tau"], p["gB_tau"]))
            if tag == "heat" and p["Qsum"] < 0:
                out["notes"].append("heat Q_A + Q_B < 0 at the heat-priced optimum (open sign convention, BICAUSAL.md section 7)")
        elif x is not None:
            out[tag + "_cpu_s"] = x.get("cpu_s")
    if h is not None and h.get("polished") and h["polished"]["s"] is None and si in (0, 1):
        out["notes"].append("heat no-copy at setting %d, where section 6 says the heat local minimum is below no-copy" % si)
    # BD-T2 view (heat only)
    if out["heat"] is None:
        out["T2"] = "measurement/code" if (h["error_budget"] is None or h["error_budget"] > EB) else cls(h["polished"]["s"])
    else:
        out["T2"] = out["heat"]
    if not need_r1:
        return out
    if out["heat"] is None and out["r1"] is None:
        e = (h["error_budget"] or 0) + (r["error_budget"] or 0)
        ds = h["polished"]["s"] - r["polished"]["s"]
        out["delta_s"] = ds
        out["e_sum"] = e
        out["T1"] = "measurement/code" if (h["error_budget"] is None or r["error_budget"] is None or e > EB) else cls(ds)
    else:
        out["T1"] = out["heat"] or out["r1"]
    if h is not None and r is not None and h.get("polished") and r.get("polished"):
        mh, mr = max(h["polished"]["cA"], h["polished"]["cB"]), max(r["polished"]["cA"], r["polished"]["cB"])
        if mh < 0.03 and mr < 0.03:
            out["notes"].append("near-stop: s is a ratio of small copy rates (max c heat %.3g, R1 %.3g)" % (mh, mr))
        elif (mh < 0.03) != (mr < 0.03):
            out["notes"].append("copy-level split: max c heat %.3g, R1 %.3g" % (mh, mr))
        tau, w, wx = h["tau"], h["w"], h["wx"]
        out["cross"] = dict(J_heat_at_R1_opt=DM.J(R.np.asarray(r["polished"]["v"]), w, wx, tau, "heat", 1.0),
                            J_R1_at_heat_opt=R.J_fine("r1", h["polished"]["v"], w, wx, tau, r["lam"]),
                            Qsum_at_heat_opt=h["polished"]["Qsum"], Qsum_at_R1_opt=r["polished"]["Qsum"])
    return out


def test(points, key, hit, labels):
    c = [p[key] for p in points]
    if all(x in (">", "0", "<") for x in c):
        for sym, lab in labels:
            if all(x == sym for x in c):
                return lab, (1 if lab is not None else 0)
    return "mixed / not resolved: " + ", ".join(str(x) for x in c), 0


def main():
    d = sys.argv[1]
    toy = "--toy" in sys.argv
    out = {}
    if toy:
        out["toy_point"] = point(d, R.TOY_SET_IDX, R.TOY_DELAY_IDX, 0)
        out["toy_point_R1c"] = point(d, R.TOY_SET_IDX, R.TOY_DELAY_IDX, 3)
        cal = os.path.join(d, "calibrate.json")
        out["toy_calibrate"] = json.load(open(cal)) if os.path.exists(cal) else "not run"
        if isinstance(out["toy_calibrate"], dict):
            out["toy_calibrate"].pop("visited", None)
        # the scored tally logic on the toy point, repeated, so test() itself runs on a resolved input
        tp = out["toy_point"]
        out["toy_tally_T1_x5"] = test([tp] * 5, "T1", ">", [(">", "hit"), ("0", "not separated"), ("<", "reversed")])
        out["toy_tally_T2_x5"] = test([tp] * 5, "T2", "<", [("<", "hit"), ("0", "reciprocal"), (">", "reversed")])
    t1 = [point(d, s, 1, 0) for s in range(5)]
    lab1, pt1 = test(t1, "T1", ">", [(">", "hit"), ("0", "not separated"), ("<", "reversed")])
    sens = [point(d, R.REF, 1, l) for l in (1, 2)]
    ref_cls = t1[R.REF]["T1"]
    if any(p["T1"] != ref_cls for p in sens):
        lab1, pt1 = "rival-sensitive (open miss); was: " + lab1, 0
    lab2, pt2 = test(t1, "T2", "<", [("<", "hit"), ("0", "reciprocal"), (">", "reversed")])
    t3 = [point(d, R.REF, dd, 0) for dd in (0, 2)]
    lab3, pt3 = test(t3, "T1", ">", [(">", "hit"), ("0", "not separated"), ("<", "reversed")])
    out["BD-T1"] = dict(label=lab1, point=pt1, points=t1, rival_sensitivity=sens)
    out["BD-T2"] = dict(label=lab2, point=pt2)
    out["BD-T3"] = dict(label=lab3, point=pt3, points=t3)
    out["REPORTED"] = dict(copying_range=[point(d, R.REF, dd, 0) for dd in (3, 4)],
                           R1c=[point(d, R.REF, dd, 3) for dd in (4, 1)])
    if not toy:
        cal = os.path.join(d, "calibrate.json")
        out["REPORTED"]["calibrate"] = json.load(open(cal)) if os.path.exists(cal) else "not run"
    out["score"] = "%d of 3 TESTs resolved (hit or clean miss); open misses score 0" % (pt1 + pt2 + pt3)
    print(json.dumps(out, indent=1, sort_keys=True, default=lambda o: o.item() if hasattr(o, "item") else str(o)))


if __name__ == "__main__":
    main()
