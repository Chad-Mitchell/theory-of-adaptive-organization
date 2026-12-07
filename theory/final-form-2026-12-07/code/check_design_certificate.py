"""Independent path replay and all-build dual check; does not import design.py."""
from fractions import Fraction as Q
from functools import cache
from itertools import product


BITS = (0, 1)
STATES = tuple(product(BITS, repeat=2))
ABSENT = None


def witness():
    # Independent plan tag, world, active site and late query. No policy sees
    # the world directly at decoding: the input on each branch is its record.
    mass = charge = risk = acquired = Q(0)
    for shared, (x, y), site, query in product(BITS, STATES, BITS, BITS):
        prob = Q(1, 2) * Q(1, 4) * Q(1, 2) * (Q(3, 4), Q(1, 4))[query]
        bill = Q(1, 8) + 2 * Q(1, 16)
        local = (x, x)[site]
        parent = ABSENT
        if shared:
            bill += Q(1, 4) + Q(1, 32)
            parent = x ^ y
        if query == 0:
            answer = local
        elif parent is not ABSENT:
            bill += Q(1, 4)
            answer = local ^ parent
        else:
            answer = 0
        mass += prob
        charge += prob * bill
        risk += prob * (answer != (x, y)[query])
        acquired += prob * (1 + shared)
    assert (mass, charge, risk, acquired) == (1, Q(27, 64), Q(1, 16), Q(3, 2))
    print(f"winning plan path totals: mass={mass}, charge={charge}, "
          f"loss=ruin={risk}, source bits={acquired}, J={charge+risk}")


def encoders(sense):
    inputs = [tuple(z[i] for i in BITS if sense[i]) for z in STATES]
    distinct = sorted(set(inputs))
    yield ABSENT
    for values in product(BITS, repeat=len(distinct)):
        table = dict(zip(distinct, values))
        yield tuple(table[key] for key in inputs)


@cache
def terminal_price(local, parent):
    """Unconditional contribution of one site to 128*(charge + (11/4)*loss).

    The probability of (one specific site, state, query) is weight/32.
    A bad guess contributes 11*weight ticks, a fetch contributes weight.
    Minimize over raw outputs, including both constant and inverted decoders.
    """
    symbols = local if local is not ABSENT else (0,) * len(STATES)
    score = 0
    for query, weight in enumerate((3, 1)):
        for symbol in set(symbols):
            fiber = [j for j in range(len(STATES)) if symbols[j] == symbol]
            true = [STATES[j][query] for j in fiber]
            costs = [11 * sum(label != a for label in true) for a in BITS]
            if parent is not ABSENT:
                costs.extend(len(fiber) + 11 * sum(answers[parent[j]] != label
                                                    for j, label in zip(fiber, true))
                             for answers in product(BITS, repeat=2))
            score += weight * min(costs)
    return score


def lower_bound():
    best = None
    count = 0
    for sense in product(BITS, repeat=2):
        sensor_fee = 16 * sense[0] + 32 * sense[1]
        for parent, left, right in product(encoders(sense), repeat=3):
            count += 1
            setup = sensor_fee + 4*(parent is not ABSENT) + 8*(
                (left is not ABSENT) + (right is not ABSENT))
            total = setup + terminal_price(left, parent) + terminal_price(right, parent)
            best = total if best is None else min(best, total)
    intercept = Q(best, 128)
    bound = intercept - (Q(11, 4) - 1)*Q(1, 16)
    assert count == 3**3 + 2*5**3 + 17**3 and intercept == Q(19, 32)
    assert bound == Q(31, 64)
    print(f"unreduced encoder triples={count}; min(c+(11/4)d)={intercept}; "
          f"all cap-feasible J >= {bound}")


if __name__ == "__main__":
    witness()
    lower_bound()
