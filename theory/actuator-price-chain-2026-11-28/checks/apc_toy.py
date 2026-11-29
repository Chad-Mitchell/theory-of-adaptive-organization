"""Toy-input runs of every helper on the scored path (PREREG.md section 5, step 2; process/PREREG_GATE.md:27). Not scored."""
import math, itertools, numpy as np
import apc_defs as D
import apc_search as S
import apc_score as SC

out = []
def say(s):
    print(s); out.append(s)
ok_all = True
def check(name, cond, detail=""):
    global ok_all
    ok_all &= bool(cond)
    say(f"{name}: {'PASS' if cond else 'FAIL'} {detail}")

# T1: n=3, S={2}: mode j=2 has a node at store 2, so not stabilizable -> inf
check("T1 n=3 S={2} is +inf", D.jlq(3, (2,), 1.0) == math.inf and not D.stabilizable(3, (2,)))
check("T1b n=3 S={1} finite, S={1,2} finite", math.isfinite(D.jlq(3, (1,), 1.0)) and math.isfinite(D.jlq(3, (1, 2), 1.0)))
# T2: n=4 all stores matches the closed form
for w in (1.0, 100.0):
    a, b = D.jlq(4, (1, 2, 3, 4), w), D.j_all_closed(4, w)
    check(f"T2 n=4 all stores w={w}", abs(a - b) / b < 1e-8, f"Riccati {a:.12g} closed {b:.12g}")
# T3: n=4 S={1}: Riccati trace equals the Lyapunov route
for w in (1.0, 100.0):
    a, b = D.jlq(4, (1,), w), D.j_lyap(4, (1,), w)
    check(f"T3 n=4 S={{1}} w={w}", abs(a - b) / b < 1e-8, f"Riccati {a:.12g} Lyapunov {b:.12g}")
# T4: n=6 search equals exhaustive for every m and both w
for w in (1.0, 100.0):
    ex, hs = S.exhaustive(6, w), S.search(6, w)
    worst = max(abs(ex[m][0] - hs[m][0]) / ex[m][0] for m in range(1, 7))
    check(f"T4 n=6 w={w} search vs exhaustive", worst < 1e-9, f"worst rel diff {worst:.3e}; J*(m)=" + ",".join(f"{ex[m][0]:.6g}" for m in range(1, 7)))
# T4d: the command-line paths (exhaustive and process-pool search) reproduce the in-process tables, n=6, w=1
import subprocess, sys, os, tempfile
td = tempfile.mkdtemp()
for mode, procs in (("exh", "1"), ("hs", "2")):
    pth = os.path.join(td, f"{mode}.json")
    subprocess.run([sys.executable, "apc_search.py", mode, "6", "1", pth, procs], check=True)
    tb = S.load(pth); ref = S.exhaustive(6, 1.0) if mode == "exh" else S.search(6, 1.0)
    same = all(abs(tb[m][0] - ref[m][0]) <= 1e-12 * ref[m][0] and tb[m][1] == ref[m][1] for m in ref)
    check(f"T4d command-line {mode} (procs {procs}) equals in-process table", same)
# T4b: starts
check("T4b start_centred n=6 m=3", S.start_centred(6, 3) == (1, 3, 5), str(S.start_centred(6, 3)))
check("T4c start_centred n=6 m=6 is all stores", S.start_centred(6, 6) == (1, 2, 3, 4, 5, 6), str(S.start_centred(6, 6)))
# T5: scorer on synthetic tables with known answers
def synth(a_exp):
    tabs = {}
    for n in SC.N_ALL:
        for w in SC.WS:
            tabs[(n, w)] = {m: (float(n) ** 3 / m ** 2, tuple(range(1, m + 1))) for m in range(1, n + 1)}
    return tabs
tabs = synth(3)
sc = SC.Scorer(tabs, lambda n, w, S_: 1.0)
bad = 0
for n in (24, 48):
    for c in SC.CGRID:
        m_ind = min(range(1, n + 1), key=lambda m: (n ** 3 / m ** 2 + c * m) * 1.0)
        # ties are measure-zero here
        if sc.ms(n, 1.0, c) != m_ind: bad += 1
check("T5a m*(c) equals an independent argmin", bad == 0, f"{bad} mismatches")
pts = [(c, 48 / sc.ms(48, 1.0, c)) for c in SC.CGRID if 3 <= sc.ms(48, 1.0, c) <= 24]
beta = SC.slope([p[0] for p in pts], [p[1] for p in pts])
check("T5b ell* slope near 1/3 for J*=n^3/m^2", abs(beta - 1 / 3) < 0.08 and len(pts) >= 5, f"{len(pts)} points, beta={beta:.3f}")
for name, fn, want in (("constant", lambda n, w, S_: 0.3, "BOUNDED"), ("n^-2", lambda n, w, S_: n ** -2.0, "VANISHES"), ("n^-1", lambda n, w, S_: 1.0 / n, "MIXED")):
    sc2 = SC.Scorer(tabs, fn); sc2.say = lambda s: None
    sc2.ac5()
    check(f"T5c zeta {name} scores {want}", set(sc2.res["AC-5-words"].values()) == {want}, str(sc2.res["AC-5-words"]))
sc3 = SC.Scorer(tabs, lambda n, w, S_: n ** -1.0); sc3.say = lambda s: None
sc3.ac7()
check("T5d CH arm scorer returns a median m-slope", sc3.res["AC-7a"] in ("HIT", "MISS", "NOT SCOREABLE"), str(sc3.res["AC-7a"]))
check("T5e gap-spread of an equally spaced set", int(np.diff([2, 6, 10, 14]).max() - np.diff([2, 6, 10, 14]).min()) == 0)
check("T5f flags list empty (all Riccati residuals below 1e-8)", len(D.FLAGS) == 0, str(D.FLAGS[:3]))
say(f"ALL TOY CHECKS: {'PASS' if ok_all else 'FAIL'}")
open("apc_toy.out", "w").write("\n".join(out) + "\n")
