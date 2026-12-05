"""Reproduce the fix-pass examples; no writes. Units: nats for heat, bits for reads."""
import numpy as np
from scipy.optimize import linprog
from scipy.special import roots_legendre


def continuous_sensor(order):
    # xi = uniform on [0,1]. Both signs of the extremal pair occur in the
    # essential range, so g=0 is optimal for the largest log ratio.
    y, wt = roots_legendre(order)
    y = (y + 1) / 2
    wt /= 2
    u = .6 * np.cos(2 * np.pi * y)
    w = np.stack([1 + u, 1 + 0*u, 1-u])
    assert np.allclose(w @ wt, 1)
    R = np.log(4.)
    C = 1 / np.tanh(R/4)**2
    a = np.exp(2*np.cos(2*np.pi*y))
    b = 1/a
    L = np.array([[-1.2, .5, .7], [.8, -1.5, .7], [.4, .6, -1.]])
    G = np.kron(L, np.eye(2))
    for x in range(3):
        i = 2*x
        f, g = (w[x]*wt) @ a, (w[x]*wt) @ b
        G[i:i+2, i:i+2] += [[-f, f], [g, -g]]
    A = G.T.copy()
    A[-1] = 1
    p = np.linalg.solve(A, [0, 0, 0, 0, 0, 1]).reshape(3, 2)
    m = p.sum(axis=0)
    q = p/m
    J = w*(p[:,0,None]*a - p[:,1,None]*b)
    heat = wt @ (J.sum(axis=0)*np.log(a/b))
    flow = np.log(q[:,1]/q[:,0]) @ J @ wt
    # With g=0 the common potential is log m; verify the endpoint inequality too.
    slack = J.sum(axis=0)*(np.log(a/b)-np.log(m[1]/m[0])) - C*np.log(q[:,1]/q[:,0])@J
    assert flow > 0 and min(slack) > -1e-10
    return np.array([C,heat,flow,heat-C*flow])


def curve(menu, bits, mix):
    B,c=np.array(menu).T
    if not mix:
        return min(c[B >= bits])
    lp=linprog(c,A_eq=[np.ones(len(B))],b_eq=[1],A_ub=[-B],b_ub=[-bits],method="highs")
    assert lp.success
    return lp.fun


if __name__ == "__main__":
    a=continuous_sensor(48)
    b=continuous_sensor(96)
    assert max(abs(a-b)) < 1e-10
    print("continuous sensor C,heat,flow,slack:", " ".join(f"{z:.8f}" for z in b))
    for menu in ([(0,0),(2,2)],[(0,0),(1,2),(2,3)]):
        print("at one bit, unmixed/public-mixed:", curve(menu,1,False), curve(menu,1,True))
    # One fair relevant bit; buying an independent bit also delivers one port bit.
    bits=[0,1,1,2]; costs=[0,1,3,4]; loss=[.5,.5,0,0]
    cstar=curve(list(zip(bits,costs)),1,True)
    task=linprog(costs,A_eq=[[1]*4],b_eq=[1],A_ub=[loss],b_ub=[0],method="highs")
    assert task.success and np.isclose(task.fun,3) and np.isclose(cstar,1)
    print("at zero error, C*(1), true least charge:",cstar,task.fun)
    print("PASS")
