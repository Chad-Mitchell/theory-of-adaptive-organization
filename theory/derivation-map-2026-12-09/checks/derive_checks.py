"""Numerical checks for the derivation map (theory/derivation-map-2026-12-09/MAP.md).

python3 theory/derivation-map-2026-12-09/checks/derive_checks.py > theory/derivation-map-2026-12-09/checks/derive_checks.out
Checks C1-C7 back the map's rows; C3 and C8-C14 back the corrections of 9 Dec 2026.
"""
import os, sys, math, random, itertools
from fractions import Fraction as F
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import design_solver as ds

random.seed(20261209)
out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)

# ---- Check 1: swarm stay clause = per-part V_eps (stay vs leave), telegraph class
r_inf, Phi = 0.5, 0.25
def A(T):  # time-average risk of a reading refreshed every T, telegraph r(u)=(1-e^{-2u})/2
    return 0.5 - (1 - math.exp(-2*T)) / (4*T)
Ts = [10**(x/200) for x in range(-800, 801)]
mism = 0; n = 0
for _ in range(3000):
    lam = 10**random.uniform(-2, 1); kappa = 10**random.uniform(-2, 1)  # kappa = s*c/w
    if abs(lam*kappa - Phi) < 1e-3: continue
    v_stay = min(lam*kappa/T + A(T) for T in Ts)
    stay_vep = v_stay < r_inf - 1e-12       # U: best stay plan beats leave plan
    stay_rule = lam*kappa < Phi
    n += 1; mism += (stay_vep != stay_rule)
say(f"C1 stay-as-per-part-V_eps: {mism} mismatches in {n} draws (grid T in [1e-4,1e4])")

# ---- Check 1b: alignment 'iff' fails at the leave corner
def argmin_T(price):
    best = min((price/T + A(T), T) for T in Ts)
    return best[1] if best[0] < r_inf else math.inf
lam, c, W, w = 1.0, 1.0, 1.0, 0.5
# whole: price lam*c/W = 1 > Phi -> leave. part with s != w/W but s*c/w > Phi also leaves.
s = 0.9
say(f"C1b whole pi_W={lam*c/W/Phi:.2f} -> T_W={argmin_T(lam*c/W)}; part s={s} (aligned s={w/W}) pi_i={lam*s*c/w/Phi:.2f} -> T_i={argmin_T(lam*s*c/w)}: same choice off s=w/W")

# ---- Check 2: per-part problem and whole's problem on design_solver (finite telegraph, H=3)
def build(H, p, read_charge):
    # hidden bit X0 uniform, flips w.p. p each step; each step: decide read (charge), then guess; loss = mismatch
    def node(t, x, hist):
        if t == H:
            return ds.leaf(charge=0, loss=0, ruin=0)
        def after_read(rd):
            obs = (str(x) if rd else "-")
            h2 = hist + obs
            acts = {}
            for gss in (0, 1):
                nxt = [[F(1)-p, None], [p, None]]
                children = []
                for prob, flip in ((F(1)-p, 0), (p, 1)):
                    sub = node(t+1, x ^ flip, h2 + str(gss))
                    children.append([prob, sub])
                acts[str(gss)] = add_leaf_cost(ds.chance(children), charge=(read_charge if rd else 0), loss=(1 if gss != x else 0))
            return ds.decide("g" + h2, acts)
        return ds.decide("r" + hist, {"read": after_read(True), "skip": after_read(False)})
    def root():
        return ds.chance([[F(1,2), node(0, 0, "")], [F(1,2), node(0, 1, "")]])
    return root()

def add_leaf_cost(n, charge, loss):
    # push an additive charge/loss down to every leaf of subtree n
    if "leaf" in n:
        L = n["leaf"]; return ds.leaf(charge=F(L["charge"])+charge, loss=F(L["loss"])+loss, ruin=L["ruin"])
    if "chance" in n:
        return ds.chance([[p, add_leaf_cost(ch, charge, loss)] for p, ch in n["chance"]])
    if "decide" in n:
        return ds.decide(n["decide"], {a: add_leaf_cost(ch, charge, loss) for a, ch in n["actions"].items()})
    raise ValueError

def solve(read_charge, stake, H=3, p=F(1,5)):
    spec = {"stake": stake, "cap": 1, "lottery": False, "objective": "expected", "tree": build(H, p, read_charge)}
    o = ds.solve(spec)
    j, v, wit = o["deterministic"]
    opt = sorted({(v2[0]/read_charge if read_charge else 0, v2[1]) for v2, _ in o["rows"] if v2[0] + stake*v2[1] == j})
    return {"value": j, "charge": v[0], "loss": v[1], "risk": v[2], "argmin": opt}

def reads(d, price):
    return d["charge"]/price if price else None
interior = None
for c_try in (F(1,20), F(1,10), F(1,8), F(1,6), F(1,5), F(1,4), F(1,3)):
    wh = solve(c_try, F(1))
    r = reads(wh, c_try)
    say(f"C2 scan whole c={c_try}, W=1: reads={r} loss={wh['loss']} value={wh['value']}")
    if 0 < r < 3 and len(wh['argmin'])==1 and interior is None: interior = c_try
    say(f'   argmin set={wh["argmin"]}')
c, W = interior, F(1)
whole = solve(c, W)
say(f"C2 whole case c={c}, W=1: argmin (reads,loss)={whole['argmin']}")
for w_i in (F(1,2), F(1,4)):
    for s in (w_i/W, w_i/W*F(1,2), w_i/W*F(3,2), w_i/W*3):
        part = solve(s*c, w_i)
        same = part["argmin"] == whole["argmin"]
        scaled = part["value"] == (w_i/W)*whole["value"]
        say(f"C2 part w_i={w_i} s={s} aligned={s==w_i/W}: reads={reads(part,s*c)} loss={part['loss']}; same argmin set as whole: {same}; V_part=(w_i/W)V_whole: {scaled}")
leave = solve(c, F(1,100))
say(f"C2 leave corner (part stake 1/100): reads={reads(leave,c)} loss={leave['loss']}")
# ---- Check 3: the tamper test in SWARM_RULE.md section 4, with all four options
# comply J_i(T_W); open w g + e; enforcement tamper w g + K; channel tamper w r_inf + K (K = t_N + q_N P).
w, g, rinf, JTW, e, K = 1.0, 0.3, 0.5, 0.6, 0.15, 0.05
opts = {"comply": JTW, "open": w*g + e, "tamper_enf": w*g + K, "tamper_ch": w*rinf + K}
say(f"C3 four options {opts}; best={min(opts, key=opts.get)}")
ch_only = {k: v for k, v in opts.items() if k != "tamper_enf"}
Dch = JTW - w*rinf
old_rule = (Dch > K) and (K < e)
new_rule = K < min(Dch, e - w*(rinf - g))
say(f"C3 channel only: best={min(ch_only, key=ch_only.get)}; old test says tamper={old_rule}; corrected K < min(D_ch, e - w(r_inf-g)) says tamper={new_rule}")
# random sweep: corrected tests against brute force
random.seed(20261209)
bad_old = bad_new = bad_enf = 0
for _ in range(20000):
    w, rinf = random.uniform(0.1, 2), 0.5
    g = random.uniform(0, rinf); JTW = w*g + random.uniform(0, 1); e = random.uniform(0, 1); K = random.uniform(0, 1)
    comply, op, te, tc = JTW, w*g + e, w*g + K, w*rinf + K
    brute_ch = tc < min(comply, op)
    bad_old += ((JTW - w*rinf > K and K < e) != brute_ch)
    bad_new += ((K < min(JTW - w*rinf, e - w*(rinf - g))) != brute_ch)
    bad_enf += ((K < min(JTW - w*g, e)) != (te < min(comply, op)))
say(f"C3 sweep 20000 draws: channel-only old test wrong {bad_old}, corrected {bad_new}; enforcement test K < min(D_enf, e) wrong {bad_enf}")
random.seed(20261209)

# ---- Check 4: MEM-RULE barrier vs fixed clock (Brownian gap, quadratic loss, s=sigma^2/g^2)
dt = 1e-3; b = 1.0; tot_e2 = 0.0; tot_t = 0.0; resets = 0; x = 0.0
rng = random.Random(7)
for _ in range(2_000_000):
    x += rng.gauss(0, math.sqrt(dt)); tot_e2 += x*x*dt; tot_t += dt
    if abs(x) >= b: x = 0.0; resets += 1
say(f"C4 barrier b=1, sigma=1: time-avg e^2={tot_e2/tot_t:.4f} (theory b^2/6={1/6:.4f}); mean interval={tot_t/resets:.4f} (theory b^2=1)")
wp, k, s_ = 1.0, 0.01, 1.0
bar_excess = 2*math.sqrt(k*wp*s_/6); fix_excess = math.sqrt(2*k*wp*s_)
say(f"C4 wp={wp},k={k},s={s_}: barrier excess={bar_excess:.4f} T*={math.sqrt(6*k/(wp*s_)):.4f}; fixed-clock excess={fix_excess:.4f} T_fix={math.sqrt(2*k/(wp*s_)):.4f}")
# fixed clock check by direct average: mean e^2 over [0,T] = s*T/2
Tf = math.sqrt(2*k/(wp*s_)); say(f"C4 fixed-clock cost at T_fix: k/T + wp*s*T/2 = {k/Tf + wp*s_*Tf/2:.4f}")

# ---- Check 2b: on a finite menu, alignment is sufficient, not necessary
c, W, w_i = F(1,4), F(1), F(1,2)
whole = solve(c, W)
for mult in (F(9,10), F(21,20), F(11,10)):
    s = w_i/W*mult
    part = solve(s*c, w_i)
    say(f"C2b s={s} (= {mult} x aligned): part argmin == whole argmin: {part['argmin']==whole['argmin']}")

# ---- Check 5: additive modules (design-large NOTE:43-45) by independent Moebius transform on a planted function
import itertools as it
n = 5
rng5 = random.Random(11)
terms = {(0, 1): F(3), (2,): F(-1), (3, 4): F(2), (1,): F(1, 2)}   # planted supports: {0,1}, {2}, {3,4}
risk_terms = {(2, 3): F(1, 10)}                                     # risk couples 2 and 3
def g(x, T):
    return sum(v for S, v in T.items() if all(x[i] for i in S))
def moebius(T):
    co = {}
    for k in range(n + 1):
        for S in it.combinations(range(n), k):
            a = sum((-1) ** (len(S) - len(B)) * g([1 if i in B else 0 for i in range(n)], T)
                    for kb in range(len(S) + 1) for B in it.combinations(S, kb))
            if a != 0: co[S] = a
    return co
supports = set(moebius(terms)) | set(moebius(risk_terms))
parent = list(range(n))
def find(i):
    while parent[i] != i: i = parent[i]
    return i
for S in supports:
    for i in S[1:]: parent[find(i)] = find(S[0])
comps = sorted({tuple(sorted(i for i in range(n) if find(i) == r)) for r in range(n)} - {()})
say(f"C5 recovered supports (cost and risk): {sorted(supports)}; finest modules: {comps} (expected [(0,1),(2,3,4)])")

# ---- Check 6: correlated misses (pipeline NOTE section 4) by enumeration
from fractions import Fraction as Fr
def risk(q):
    # claims 0,1,2 w.p. 1/2,1/4,1/4; each claim survives both reviews w.p. q independently given q
    return Fr(1,4)*q + Fr(1,4)*(1-(1-q)**2)
for q in (Fr(0), Fr(1,6), Fr(1,3)):
    say(f"C6 q={q}: risk={risk(q)}; (3q-q^2)/4={(3*q-q*q)/4}")
qs = (3 - math.sqrt(7)) / 2
say(f"C6 threshold (3-sqrt7)/2={qs:.10f}; risk there={(3*qs-qs*qs)/4:.12f} (1/8=0.125); rho bound={(qs-1/6)/math.sqrt(1/18):.4f}; 95% upper q from 0/16={1-0.05**(1/16):.4f}")

# ---- Check 7: SWARM_RULE.md:80 unshared-cap example (swarm_checks.py check 10c), with D_enf as defined at :69
def Aexp(T): return 0.5 - (1 - math.exp(-2*T)) / (4*T)
lam, c, W, w = 0.1, 1.0, 1.0, 0.5; s = w/W; T_cap = 0.1
Ji = lambda T: lam*s*c/T + w*Aexp(T)
JW = lambda T: lam*c/T + W*Aexp(T)
grid = [10**(x/2000) for x in range(-8000, 8001)]
wg = min(min(Ji(T) for T in grid), w*0.5)
say(f"C7 J_i(T_cap)={Ji(T_cap):.5f}; w*r_inf={w*0.5:.5f}; w*g_i={wg:.5f} (part's own best is interior: pi=0.4)")
say(f"C7 page/check value J_i - w r_inf = {Ji(T_cap)-w*0.5:.5f}; defined D_enf = J_i - w g_i = {Ji(T_cap)-wg:.5f}")
mu_ind = JW(T_cap) - W*0.5                     # check 10c's 'indifference' shadow price
mu_sup = JW(T_cap) - min(JW(T) for T in grid)  # supporting price against every cap-violating schedule
for name, mu in (("indifference mu (check 10c)", mu_ind), ("supporting mu (P-eps)", mu_sup)):
    viol = min(Ji(T) for T in grid if T > T_cap) + (w/W)*mu       # part's best cap-violating schedule, sharing mu
    leave = w*0.5 + (w/W)*mu
    D = Ji(T_cap) - min(Ji(T_cap), viol, leave)
    say(f"C7 {name}={mu:.5f}: part's best violating schedule {viol:.5f}, leave {leave:.5f}, comply {Ji(T_cap):.5f} -> D_enf={D:.5f}")

# ---- Check 8: MERGE.md M3 at an exact tie (two unit stakes, k = 1, d = 0, public reads)
# Alone a party costs k sqrt(w); merged the pair costs k sqrt(W) = sqrt 2, split sqrt2/2 each.
# After one leaves, CT29's two-party Nash with equal stakes: any split of the Nash total F is an
# equilibrium; at the symmetric split each pays c F/2 + w q/(2F) = (3/4) k sqrt(w).
k = 1.0
cq = 0.5  # k = sqrt(2 c q); take c = q = sqrt(1/2) so that 2cq = 1
cc = qq = math.sqrt(0.5)
Fn = math.sqrt(1*qq/(2*cc))
sym = cc*Fn/2 + 1*qq/(2*Fn)
one_reads_reader = cc*Fn + qq/(2*Fn); one_reads_free = qq/(2*Fn)
say(f"C8 tie: merged share {math.sqrt(2)/2:.5f}; symmetric post-exit Nash cost {sym:.5f} (3/4 = 0.75); M3's assumed leave payoff {one_reads_free:.5f}; reader pays {one_reads_reader:.5f}")
say(f"C8 at the symmetric exit equilibrium neither party gains by leaving: {sym > math.sqrt(2)/2}")

# ---- Check 9: pipeline NOTE section 5, third read on the branch with one cheap finding
# claims 0,1,2 w.p. 1/2,1/4,1/4; cheap catches each w.p. 1/2; q = P(both miss); astra misses
# a claim the cheap missed w.p. 2q. A repeat astra catches survivors w.p. c = 2/3 at $5.
from fractions import Fraction as Fr
for q in (Fr(1, 6), Fr(1, 3)):
    p1 = Fr(1, 4)*Fr(1, 2); p2 = Fr(1, 4)*2*Fr(1, 2)*Fr(1, 2)      # one cheap finding
    post2 = p2/(p1 + p2)
    surv = post2*(2*q)                                              # expected survivors on that branch
    for w in (20, 30):
        save = w*Fr(2, 3)*surv
        say(f"C9 q={q} w={w}: one-finding branch P(2 claims)={post2}, survivors={surv}, repeat saves ${float(save):.2f} vs $5 -> buys={save > 5}")
# unconditional (the note's comparison)
for q in (Fr(1, 6), Fr(1, 3)):
    say(f"C9 unconditional q={q} w=30: saves ${float(30*Fr(2,3)*Fr(3,4)*q):.2f}")

# first escalation on the legal menu: after one cheap finding, astra (catch 1 - 2q) at w = 20
vals = {}
for q in (Fr(1, 6), Fr(1, 3)):
    save = 20*Fr(1, 2)*(1 - 2*q)
    vals[q] = save
    say(f"C9 first astra after one cheap finding, w=20, q={q}: saves ${float(save):.2f} vs $5 -> buys={save > 5}")
branch = Fr(1, 4)*Fr(1, 2) + Fr(1, 4)*2*Fr(1, 2)*Fr(1, 2)   # P(exactly one cheap finding)
no_info = max(Fr(0), (vals[Fr(1, 6)] + vals[Fr(1, 3)])/2 - 5)
info = (max(Fr(0), vals[Fr(1, 6)] - 5) + max(Fr(0), vals[Fr(1, 3)] - 5))/2
say(f"C9 value of knowing q (equal weight on 1/6 and 1/3, w=20): {branch*(info - no_info)} per content PR")

# ---- Check 10: pipeline NOTE section 5, the catch fraction a further read needs at q = 1/3
q = 1/3; base = (3*q - q*q)/4
c_ind = 1 - ((3 - math.sqrt(7))/2)/q          # independent per-claim catches: q(1-c) <= q*
c_all = 1 - (1/8)/base                         # all-or-none reader: (1-c) base <= 1/8
say(f"C10 base risk at q=1/3 = {base:.6f}; independent catches need c >= {c_ind:.4f}; an all-or-none reader needs c >= {c_all:.4f} (7/16 = {7/16})")

# per-PR clearing is not a per-claim rate: clear every double-survivor PR and 2/7 of singles
qq = Fr(1, 3)
single = Fr(1, 4)*qq + Fr(1, 4)*2*qq*(1 - qq); double = Fr(1, 4)*qq*qq
caught = 2*double + Fr(2, 7)*single; claims = single + 2*double
say(f"C10 singles {single}, doubles {double}; clearing all doubles and 2/7 of singles catches {caught/claims} of claims (> 7/16: {caught/claims > Fr(7, 16)}), risk left {single*Fr(5, 7)} (> 1/8: {single*Fr(5, 7) > Fr(1, 8)})")

# ---- Check 11: FEEDBACK_PART.md P5, sign of the memory's heat at full tamper (swarm27_checks.py H3 model)
import numpy as np
def three(tau, JS, JM, r=0.3, gS=3.0, gM=3.0):
    st = list(itertools.product((0, 1), repeat=3)); ix = {z: i for i, z in enumerate(st)}
    sg = lambda a, b: 1.0 if a == b else -1.0
    ES = lambda s_, x, m: -JS*((1 - tau)*sg(s_, x) + tau*sg(s_, m)); EM = lambda m, s_: -JM*sg(m, s_)
    Q = np.zeros((8, 8))
    for (x, s_, m) in st:
        i = ix[(x, s_, m)]
        Q[i, ix[(1 - x, s_, m)]] += r
        Q[i, ix[(x, 1 - s_, m)]] += gS*math.exp(-(ES(1 - s_, x, m) - ES(s_, x, m))/2)
        Q[i, ix[(x, s_, 1 - m)]] += gM*math.exp(-(EM(1 - m, s_) - EM(m, s_))/2)
    np.fill_diagonal(Q, -Q.sum(axis=1))
    M = np.vstack([Q.T, np.ones(8)]); b = np.zeros(9); b[-1] = 1
    p = np.linalg.lstsq(M, b, rcond=None)[0]
    return sum(p[ix[(x, s_, m)]]*Q[ix[(x, s_, m)], ix[(x, s_, 1 - m)]]*(EM(m, s_) - EM(1 - m, s_)) for (x, s_, m) in st)
for JS, JM in ((1.0, 2.0), (2.0, 1.0), (2.0, 2.0)):
    for gr in ((3.0, 3.0), (1.0, 1.0)):
        h = three(1.0, JS, JM, gS=gr[0], gM=gr[1])
        say(f"C11 tau=1 J_S={JS} J_M={JM} rates={gr}: memory heat {h:+.4f}; sign of J_M-J_S {int(np.sign(JM-JS)):+d}")

# ---- Check 12: N20, a common post-transition hit probability rescales the cap
eps, p_post = 0.05, 0.02
r_cap = (eps - p_post)/(1 - p_post)
say(f"C12 eps={eps}, post-transition p={p_post}: lifetime risk at r_o={r_cap:.6f} is {p_post + (1-p_post)*r_cap:.6f}; the transition cap becomes {r_cap:.6f}, not {eps}")

# ---- Check 13: FEEDBACK_PART.md open item, own heat under partial tamper (same model as C11)
def world_error_and_heat(tau, JS, JM, r, gS, gM):
    st = list(itertools.product((0, 1), repeat=3)); ix = {z: i for i, z in enumerate(st)}
    sg = lambda a, b: 1.0 if a == b else -1.0
    ES = lambda s_, x, m: -JS*((1 - tau)*sg(s_, x) + tau*sg(s_, m)); EM = lambda m, s_: -JM*sg(m, s_)
    Q = np.zeros((8, 8))
    for (x, s_, m) in st:
        i = ix[(x, s_, m)]
        Q[i, ix[(1 - x, s_, m)]] += r
        Q[i, ix[(x, 1 - s_, m)]] += gS*math.exp(-(ES(1 - s_, x, m) - ES(s_, x, m))/2)
        Q[i, ix[(x, s_, 1 - m)]] += gM*math.exp(-(EM(1 - m, s_) - EM(m, s_))/2)
    np.fill_diagonal(Q, -Q.sum(axis=1))
    A_ = np.vstack([Q.T, np.ones(8)]); b_ = np.zeros(9); b_[-1] = 1
    p_ = np.linalg.lstsq(A_, b_, rcond=None)[0]
    err = sum(p_[ix[z]] for z in st if z[0] != z[2])
    heat = sum(p_[ix[z]]*Q[ix[z], ix[(z[0], z[1], 1 - z[2])]]*(EM(z[2], z[1]) - EM(1 - z[2], z[1])) for z in st)
    return err, heat
e13, h13 = world_error_and_heat(0.75, 2*math.log(2), math.log(2), 0.3, 1.0, 1.0)
say(f"C13 tau=3/4 J_S=2ln2 J_M=ln2 r=0.3 unit rates: world error {e13:.5f} (< 1/2), memory heat {h13:+.5f} (no positive floor)")

# ---- Check 14: MEM-RULE fixed clock with the archive's capped loss (w=p=s=g=1, k=1/8, c=1/2)
from scipy.integrate import quad
from scipy.stats import norm
def capped(t):
    if t == 0:
        return 0.0
    sd = math.sqrt(t)
    return quad(lambda x: x*x*norm.pdf(x, scale=sd), -1, 1)[0] + 2*norm.sf(1, scale=sd)
Tq = 0.5
quad_cost = 0.5 + 0.125/Tq + Tq/2
cap_cost = 0.5 + 0.125/Tq + quad(capped, 0, Tq)[0]/Tq
say(f"C14 clock T=1/2: quadratic-loss holding cost {quad_cost:.5f} (ties dropping at 1); capped-loss holding cost {cap_cost:.5f} (< 1: holding strictly pays)")
