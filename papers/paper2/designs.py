"""Deterministic design streams adapted from audit/t1_identity31_extremes.py
and audit/t2_history_gaussian.py. Preserve unused RNG draws. No screening.
"""
import numpy as np
from balanced import checked


def stress():
    rng = np.random.default_rng(20261212)
    def twisted(d, scale, cond):
        """K = T diag(lams) T^{-1} with ill-conditioned T (non-normal), scale = typical stiffness."""
        U, _ = np.linalg.qr(rng.normal(size=(d, d))); V, _ = np.linalg.qr(rng.normal(size=(d, d)))
        T = U@np.diag(np.logspace(0, np.log10(cond), d))@V.T
        lams = scale*10**rng.uniform(-0.5, 0.5, d)
        K = T@np.diag(lams)@np.linalg.inv(T)
        return K
    designs = []
    def run(tag, kp, km, fp, fm, alpha, nu):
        designs.append((tag, (kp, km, fp, fm, alpha/nu, nu)))
    # (a) 1D ratio between readings 1e4..1e6, alpha in {0.1,1,4}, nu up to 1e4
    for R_ in (1e4, 1e5, 1e6):
        for alpha in (0.1, 1, 4):
            for nu in (1e2, 1e3, 1e4):
                k0 = 1.0
                run(f'1D ratio={R_:.0e}', np.array([[k0*R_]]), np.array([[k0]]), np.array([2.0*np.sqrt(k0*R_)]), np.array([-2.0*np.sqrt(k0)]), alpha, nu)
    # (b) twisted d = 2,3,5, ratio between readings 1e4..1e6
    for d in (2, 3, 5):
        for R_ in (1e4, 1e5, 1e6):
            for nu in (1e2, 1e3):
                for rep in range(3):
                    Kp = twisted(d, 10.0*R_, 30.0); Km = twisted(d, 10.0, 30.0)
                    fp = rng.normal(0, 1, d)*np.sqrt(10*R_); fm = rng.normal(0, 1, d)*np.sqrt(10)
                    run(f'twisted d={d} ratio~{R_:.0e}', Kp, Km, fp, fm, 1.0, nu)
    # (b') twisted multi-scale designs: mode-stiffness spread 1e4..1e6 inside each reading, cond(T) up to 100,
    #      the two readings differ by a non-normal rotation/shear of relative size 0.1..1
    def twisted_ms(d, spread, cond, base):
        U, _ = np.linalg.qr(rng.normal(size=(d, d))); V, _ = np.linalg.qr(rng.normal(size=(d, d)))
        T = U@np.diag(np.logspace(0, np.log10(cond), d))@V.T
        lams = base*np.logspace(0, np.log10(spread), d)
        return T, lams
    for d in (2, 3, 5):
        for spread in (1e4, 1e5, 1e6):
            for nu in (1e2, 1e3, 1e4):
                for rel in (0.1, 1.0):
                    T, lams = twisted_ms(d, spread, 10**rng.uniform(1, 2), 1.0)
                    Kp = T@np.diag(lams)@np.linalg.inv(T)
                    Sh = np.eye(d) + rel*np.triu(rng.normal(size=(d, d)), 1)
                    Km = Sh@T@np.diag(lams*(1+rel*rng.uniform(-0.5, 0.5, d)))@np.linalg.inv(T)@np.linalg.inv(Sh)
                    fp = rng.normal(0, 2, d); fm = rng.normal(0, 2, d)
                    run(f"twisted-ms d={d} spread={spread:.0e} rel={rel}", Kp, Km, fp, fm, 1.0, nu)
    # (c) stiffness scaling k ~ nu^p (both readings, ratio 10 between readings, multi-scale in d=3,5)
    for d in (1, 3, 5):
        for p_ in (0.5, 1.0, 1.5, 2.0):
            for nu in (1e2, 1e3, 1e4):
                base = np.diag(np.logspace(-1, 0, d))*nu**p_
                Kp = twisted(d, 1.0, 10.0)@np.zeros((d, d)) + base*10; Km = base.copy()
                Kp = Kp + 0.3*nu**p_*np.triu(rng.normal(size=(d, d)), 1)   # non-normal shear
                fp = np.ones(d)*np.sqrt(nu**p_); fm = -np.ones(d)*np.sqrt(nu**p_)
                run(f'k~nu^{p_} d={d}', Kp, Km, fp, fm, 1.0, nu)
    return designs


def fam(name, nu, rotated=True):
    if name == 'A':
        k = 4.0; dk = 3.0/np.sqrt(nu)
        return np.array([[k*(1+dk)]]), np.array([[k]]), np.array([2.2]), np.array([-2.2])
    if name == 'B':
        lam = np.array([1.0, nu**0.5, nu**1.5]); S = np.eye(3) + 0.5*np.triu(np.ones((3, 3)), 1)
        K0 = S@np.diag(lam)@np.linalg.inv(S)
        tw = np.eye(3) + (1/np.sqrt(nu))*np.array([[0, 1, 0], [-1, 0, 1], [0, -1, 0]])
        Kp = tw@K0@np.linalg.inv(tw); Km = K0
        return Kp, Km, np.array([2.0, 0.3, 0.0]), np.array([-2.0, -0.3, 0.0])
    if name == 'C':
        lam = np.array([1.0, 10.0, nu, nu**1.5, nu**2]); S = np.eye(5) + 0.4*np.triu(np.ones((5, 5)), 1)
        K0 = S@np.diag(lam)@np.linalg.inv(S)
        A_ = np.triu(np.ones((5, 5)), 1); tw = np.eye(5) + (1/np.sqrt(nu))*(A_ - A_.T)
        return tw@K0@np.linalg.inv(tw), K0, np.r_[2.0, 0.5, 0, 0, 0], -np.r_[2.0, 0.5, 0, 0, 0]
    if name in ('E', 'F'):
        # candidate bounded-heat multi-scale non-normal families: reading switch is a relative O(nu^{-1/2}) non-normal twist in
        # each mode's own scale (normalized size O(h)); E: d=3 stiffness {4, nu^0.5, nu^1.5}; F: d=5 {4, 10, nu, nu^1.5, nu^2}
        lam = np.array([4.0, nu**0.5, nu**1.5]) if name == 'E' else np.array([4.0, 10.0, nu, nu**1.5, nu**2])
        dd = len(lam); S = np.linalg.qr(np.random.default_rng(3).normal(size=(dd, dd)))[0] if rotated else np.eye(dd)
        Dh = np.diag(np.sqrt(lam)); M = np.random.default_rng(5).normal(size=(dd, dd))
        Kp = S@Dh@(np.eye(dd) + 2.0*M/np.sqrt(nu))@Dh@S.T; Km = S@np.diag(lam)@S.T
        f = 2.2*S[:, 0]
        return Kp, Km, f, -f
    if name == 'D':
        ks = nu**1.5; dk = 4.0/np.sqrt(nu)
        return np.diag([4.0, ks*(1+dk)]), np.diag([4.0, ks]), np.array([2.2, 0.0]), np.array([-2.2, 0.0])


def history_design(name, nu):
    # Compute E/F directly in their construction frame. Also solve the actual
    # rounded laboratory design in those modes (in addition to checked's rotation).
    base = fam(name, nu, False)
    frame = (np.eye(len(base[2])), np.sqrt(np.diag(base[1]))) if name in 'ADEF' else None
    design = (*base, 1/nu, nu)
    a = checked(design, frame)
    if name in 'EF':
        U = np.linalg.qr(np.random.default_rng(3).normal(size=base[0].shape))[0]
        lab = checked((*fam(name, nu), 1/nu, nu), (U, frame[1]))
        for key in ('heat_work','heat_kin','rhs31'):
            assert abs(a[key]-lab[key]) < 1e-7
    return design, frame, a


def census():
    rows=[]
    for tag, design in stress():
        a=checked(design)
        rows.append((tag,a))
    stable=[a for _,a in rows if a['abscissa']<0]
    ratio=[a for tag,a in rows if 'ratio' in tag and a['abscissa']<0]
    print('stress total, stable, unstable, frozen failures, stable despite frozen failure, ratio:',
          len(rows),len(stable),len(rows)-len(stable),sum(a['frozen']>=0 for _,a in rows),
          sum(a['frozen']>=0 for a in stable),len(ratio))
    print('worst scaled work, balance, rotation:',np.max([a['errors'] for a in stable],axis=0))
    print('smallest absolute fast abscissa:',min(abs(a['abscissa']) for _,a in rows))
    print('ratio minima:',*(min(a[k] for a in ratio) for k in ('heat_kin','gauss_switch')))
    return rows


if __name__=='__main__':
    for i,(tag,a) in enumerate(census()):
        print(i, tag, *(a.get(k) for k in ('abscissa','frozen','heat_kin','heat_work','gauss_kin','gauss_switch','errors')))
    for name in 'ABCDEF':
        for nu in (100,1000,10000):
            a=history_design(name,nu)[2]
            print(name,nu,*(a.get(k) for k in ('abscissa','heat_kin','heat_work','gauss_kin','gauss_switch','errors')))
