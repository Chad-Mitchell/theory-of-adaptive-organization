from fractions import Fraction as F
from itertools import product, combinations


def hull_min(points, cap):
    feasible = [j for r,j in points if r <= cap]
    for (r,j),(s,k) in combinations(sorted(set(points)),2):
        if r < cap < s:
            feasible.append(j+(k-j)*(cap-r)/(s-r))
    return min(feasible)


def plans(branches):
    for leaves in product((False,True),repeat=len(branches)):
        risk=sum(q*p for (q,p),repair in zip(branches,leaves) if not repair)
        fee=sum(q for (q,p),repair in zip(branches,leaves) if repair)
        yield risk,risk+fee

p=F(3,8); pos=p/2+(1-p)/10; cap=F(3,16)
branches=[(pos,p/2/pos),(1-pos,p/2/(1-pos))]
assert branches==[(F(1,4),F(3,4)),(F(3,4),F(1,4))]
blind=hull_min(list(plans([(1,p)])),cap)
read=hull_min(list(plans(branches)),cap)
reset=sum(q*hull_min(list(plans([(1,pz)])),cap) for q,pz in branches)
assert (blind,read,reset)==(F(11,16),F(7,16),F(9,16))
print(f'no diagnostic {blind}; conditional policy {read}; cap reset at each branch {reset}; break-even fee {blind-read}')
