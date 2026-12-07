"""Capped gain-two escalation and binary read contest; exact rational checks."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from itertools import product

getcontext().prec = 60


def verify(states, energy, private):
    """Energies in log(2) units; independent cost-based Metropolis currents."""
    weight = {s: F(2)**(-energy(s)) for s in states}
    z = sum(weight.values())
    pi = {s: w/z for s, w in weight.items()}
    for s, y in product(states, repeat=2):
        diff = [i for i in range(2) if s[i] != y[i]]
        if len(diff) != 1:
            continue
        i, = diff
        d = private(y, i) - private(s, i)
        ratio = F(2)**(-d)
        assert d == energy(y) - energy(s)
        assert pi[s]*min(1, ratio) == pi[y]*min(1, 1/ratio)
    return pi


def escalation():
    m = 4
    states = list(product(range(m+1), repeat=2))
    for k in (1, 2, 4):
        def energy(s):
            x, y = s
            return k*(2*(x-y)**2 - y*y)

        def private(s, i):
            x, y = s
            return k*((y-2*x)**2 if i else 2*(x-y)**2)

        pi = verify(states, energy, private)
        assert [s for s in states if pi[s] == max(pi.values())] == [(m, m)]
        top = pi[m, m]
        print(f'cap={m}, t={2*k} log(2): P(top,top)='
              f'{D(top.numerator)/D(top.denominator):.9f}  all currents=0')
    x = y = 1
    levels = [x]
    for _ in range(5):
        # Solve the two quadratic replies to check the stated positive-seed path.
        y = min(range(2*x+2), key=lambda v: (v-2*x)**2)
        x = min(range(y+2), key=lambda v: (v-y)**2)
        levels.append(x)
    assert levels == [1, 2, 4, 8, 16, 32]
    print('uncapped alternating replies (levels after whole rounds):', levels)


def contest():
    states = list(product(range(2), repeat=2))

    def cost(s, i):
        own, rival = s[i], s[1-i]
        return own + 4*(own < rival) + 2*(own == rival)  # b=1, V=4

    def team(s):
        return cost(s, 0) + cost(s, 1)

    nash = [s for s in states if all(cost(s, i) <= cost(y, i)
            for i in range(2) for y in states if s[1-i] == y[1-i])]
    opt = [s for s in states if team(s) == min(map(team, states))]
    assert nash == [(1, 1)] and opt == [(0, 0)] and team(nash[0])-team(opt[0]) == 2
    pi = verify(states, lambda s: -s[0]-3*s[1], lambda s, i: (1, 3)[i]*cost(s, i))
    print(f'read contest: Nash={nash[0]}, team optimum={opt[0]}, '
          f'team bill {team(nash[0])} vs {team(opt[0])}; P(both read)={pi[1, 1]}, all currents=0')


if __name__ == '__main__':
    escalation()
    contest()
