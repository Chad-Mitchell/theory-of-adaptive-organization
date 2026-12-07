"""Exact safe-set and price checks; no trajectory sampling."""
from fractions import Fraction as F


def main():
    cap, half = F(1, 4), F(1, 2)
    names = ("base", "left", "right", "read")
    # Rows are worlds, columns are complete episode policies.
    risk = ((cap, cap, 1, 1), (cap, 1, cap, 1))
    cost = ((half, 0, 1, 1), (half, 1, 0, 1))
    informed = [min(c for c, r in zip(cs, rs) if r <= cap)
                for cs, rs in zip(cost, risk)]
    assert informed == [0, 0]
    # All coefficients are nonnegative in BOTH risk-minus-cap rows.
    # Thus every simplex weight on a positive coefficient must vanish.
    residual = [[(r-cap)/(1-cap) for r in row] for row in risk]
    assert residual == [[0, 0, 1, 1], [0, 1, 0, 1]]
    common = [names[i] for i in range(len(names)) if all(r[i] == 0 for r in residual)]
    base_output = tuple(((1-row[0], row[0]), cs[0]) for row, cs in zip(risk, cost))
    assert common == ["base"] and base_output[0] == base_output[1]
    print(f"binding cap={cap}, normalized excess-risk rows={residual}")
    print(f"safe simplex support={common}, base output (hit distribution,cost)={base_output[0]}")
    print(f"informed costs={informed}, sure-safe excess per episode={cost[0][0]}")
    # Strict baseline without lotteries still leaves only the baseline common safe.
    strict = tuple((0, *r[1:]) for r in risk)
    assert [names[i] for i in range(4) if max(row[i] for row in strict) <= cap] == common
    mixed_probe_risks = [(1-cap)*r[0] + cap*r[3] for r in strict]
    assert mixed_probe_risks == [cap, cap]
    print(f"strict baseline + tagged lottery: read probability={cap}, risks={mixed_probe_risks}")
    # Separate unchanged-feasibility comparison: all deployments admitted,
    # free perfect pre-deployment signal before paying any external fee.
    prior = (half, half)
    blind = min(sum(p*c[i] for p, c in zip(prior, cost)) for i in range(3))
    informed_cost = sum(p*min(c[:3]) for p, c in zip(prior, cost))
    assert blind - informed_cost == half
    print(f"unchanged-feasibility read: prior={prior}, break-even fee={blind-informed_cost}")
    K, delta = 10_000, F(1, 100)
    print(f"PAC witness at K={K}, delta={delta}: expected excess >= {half*K*(1-2*delta)}")
    # Unannounced-switch lower bound: both segments have length at least K/4.
    dates = range(K//4 + 1, 3*K//4 + 1)
    assert all(t-1 >= K//4 and K-t+1 >= K//4 for t in dates)
    print(f"first-switch obstruction: {len(dates)} eligible dates, unchanged-world "
          f"expected excess >= {len(dates)*(1-cap)*(1-delta)}")


if __name__ == "__main__":
    main()
