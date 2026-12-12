"""Fast-time reversible block equations. No laboratory covariance inversion.
State order (X,N) = (++,+-,-+,--); Y=X*N. Curves/rates from audit/common.py.
"""
from functools import lru_cache
import numpy as np
from scipy.integrate import quad
b = 0.6; rho = 1 - b*b
BLOCKS = [(1, 1), (1, -1), (-1, 1), (-1, -1)]

def rates(nu):
    """R[i, j] = rate i -> j (i != j)."""
    R = np.zeros((4, 4))
    for i, (x, n) in enumerate(BLOCKS):
        R[i, BLOCKS.index((-x, n))] += 1.0
        R[i, BLOCKS.index((x, -n))] += nu*(1-b)/2 if n == 1 else nu*(1+b)/2
    return R

def H_alpha(alpha, D, Bmax=0.0):
    """H_alpha(D) = (1-2D) int_0^{log((1-D)/D)} (sqrt(1+C cosh^2(z/2)) + sqrt(C) cosh(z/2))^2 dz,
    C = rho/b^2 * (1+alpha)/((1+alpha)^2 + Bmax^2)   (Bmax = 0 gives C_alpha = rho/(b^2(1+alpha)))."""
    C = rho/b**2*(1+alpha)/((1+alpha)**2 + Bmax**2)
    f = lambda z: (np.sqrt(1+C*np.cosh(z/2)**2) + np.sqrt(C)*np.cosh(z/2))**2
    return (1-2*D)*quad(f, 0, np.log((1-D)/D), epsabs=1e-14, epsrel=1e-13)[0]

def Phi(D): return (1-2*D)*np.log((1-D)/D)
def L_floor(alpha, D): return Phi(D) + 2*(1-2*D)**2/(10+7*np.sqrt(alpha))


PI = np.array([.4, .1, .4, .1])


@lru_cache(None)
def symmetry(n):
    # Expansion from distinct entries to a symmetric matrix, in row-major order.
    r, c = np.triu_indices(n)
    basis = np.zeros((len(r), n, n))
    basis[np.arange(len(r)), r, c] = basis[np.arange(len(r)), c, r] = 1
    return r, c, basis


def dynamics(Kp, Km, fp, fm, m, nu, frame=None):
    """z = diag(scale) V.T q, w = V.T sqrt(m) v. Optional known modes."""
    d = len(fp)
    if frame is None:
        # RMS directional stiffness without squaring the condition number.
        _, sv, vt = np.linalg.svd(np.vstack((Kp, Km)), full_matrices=False)
        V, scale = vt.T, np.sqrt(sv / np.sqrt(2))
    else:
        V, scale = frame
    K = V.T @ np.array([Kp, Km]) @ V / scale
    f = np.array([fp, fm]) @ V
    A = np.zeros((2, 2*d, 2*d))
    A[:, :d, d:] = np.diag(scale*np.sqrt(m))
    A[:, d:, :d] = -np.sqrt(m)*K
    A[:, d:, d:] = -np.eye(d)
    g = np.zeros((2, 2*d))
    g[:, d:] = np.sqrt(m)*f
    R = m*rates(nu)
    return A, g, R, K, f


def generators(A, R):
    n = A.shape[-1]
    r, c, basis = symmetry(n)
    # Conditional equations use the reversed generator (= forward by detailed balance).
    G = R - np.diag(R.sum(1))
    def coupled(block):
        k = block.shape[1]
        out = (G[:, None, :, None]*np.eye(k)[None, :, None, :]).reshape(4*k,4*k)
        for i, j in enumerate((0,1,1,0)):
            out[i*k:(i+1)*k, i*k:(i+1)*k] += block[j]
        return out
    AB = A[:, None] @ basis
    return coupled(A), coupled((AB + AB.swapaxes(-1,-2))[:, :, r, c].transpose(0,2,1))


def solve(M, rhs, refine):
    # Equilibrate the rows and optionally refine against a wider residual.
    scale = np.max(abs(M), axis=1)
    B = M / scale[:, None]
    x = np.linalg.solve(B, rhs / scale)
    if refine:
        residual = rhs - M.astype(np.longdouble) @ x
        x += np.linalg.solve(B, residual.astype(float)/scale)
    return x


def moments(design, frame=None, trial=False):
    """Skip eigenvalues only for optimizer proposals, never for reported endpoints."""
    A, g, R, K, f = dynamics(*design, frame=frame)
    d = len(f[0]); n = 2*d
    M, S = generators(A, R)
    abscissa = np.nan if trial else np.linalg.eigvals(S).real.max()
    result = dict(abscissa=abscissa, frozen=np.linalg.eigvals(A).real.max() if not trial else None)
    if abscissa >= 0:
        return result
    idx = [0,1,1,0]
    mu = solve(M, -g[idx].ravel(), not trial).reshape(4,n)
    delta = mu[:,None,:] - mu[None,:,:]
    # The incoming means inject positive semidefinite scatter into centered covariances.
    Q = delta.transpose(0,2,1) @ (R[:,:,None]*delta)
    Q[:, d:, d:] += 2*np.eye(d)
    r, c, _ = symmetry(n)
    h = solve(S, -Q[:,r,c].ravel(), not trial).reshape(4,-1)
    C = np.empty_like(Q)
    C[:,r,c] = C[:,c,r] = h
    L = np.linalg.cholesky(C)
    m = design[-2]
    power = (np.sum((f[idx] - (K[idx] @ mu[:,:d,None])[:,:,0])*mu[:,d:],axis=1)
             - np.sum(K[idx]*C[:,d:,:d],axis=(1,2)))
    work = PI @ power / np.sqrt(m)
    kinetic = PI @ (np.trace(C[:,d:,d:],axis1=1,axis2=2)-d + (mu[:,d:]**2).sum(1))/m
    result.update(mu=mu, C=C, heat_kin=kinetic, heat_work=work)
    if trial:
        return result
    # For Z=mu+L xi the random part of Z+score has coefficient L-L^{-T}.
    inv = np.linalg.inv(L)
    score = (L-inv.transpose(0,2,1))[:,d:,:]
    kin = PI @ ((score**2).sum((1,2)) + (mu[:,d:]**2).sum(1))/m
    switch = 0.
    for i,j in zip(*np.nonzero(np.triu(R))):
        # Symmetric KL; the log determinants cancel on each reversible edge.
        diff = inv[i] @ (C[i]-C[j]) @ inv[j].T
        switch += PI[i]*R[i,j]/(2*m) * ((diff**2).sum() +
                  sum(np.linalg.norm(inv[k] @ delta[i,j])**2 for k in (i,j)))
    result.update(gauss_kin=kin, gauss_switch=switch, rhs31=kin+switch)
    return result


def checked(design, frame=None):
    """Repeat after a dense common rotation and fresh SVD; compare both splits."""
    Kp,Km,fp,fm,m,nu = design
    U = np.linalg.qr(np.random.default_rng(492).normal(size=Kp.shape))[0]
    a = moments(design, frame)
    b = moments((U@Kp@U.T,U@Km@U.T,U@fp,U@fm,m,nu))
    if not (np.isfinite([a['abscissa'],b['abscissa']]).all() and a['abscissa']*b['abscissa'] > 0):
        raise ValueError('unresolved stability',a['abscissa'],b['abscissa'])
    if a['abscissa'] < 0:
        s = a['heat_kin']; scale = max(1.,abs(s))
        a['errors'] = np.array([abs(s-a['heat_work']), abs(s-a['rhs31']),
            max(abs(a[k]-b[k]) for k in ('heat_kin','heat_work','rhs31','gauss_kin','gauss_switch'))])/scale
        if not np.max(a['errors']) < 1.e-6:
            raise ValueError('heat discrepancy',s,a['errors'])
    return a


def heats(*design):
    a = checked(design)
    if a['abscissa'] >= 0:
        raise ValueError('unstable switched system')
    return a
