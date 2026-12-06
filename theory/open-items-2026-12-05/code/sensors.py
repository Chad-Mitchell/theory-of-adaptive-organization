"""Enumerate all bundles and fees for a small coverage experiment."""
from itertools import combinations
from fractions import Fraction as Q
sensors=({1,2,3,4},{1,2,5},{3,4,6});n=len(sensors)
sets=[frozenset(c) for k in range(n+1) for c in combinations(range(n),k)]
F=lambda s:len(set().union(*(sensors[i] for i in s)))
fee=Q(3,2);value=lambda s:F(s)-fee*len(s)
opt=max(sets,key=value);greedy=frozenset()
while True:
    cand=[greedy|{i} for i in range(n) if i not in greedy]
    if not cand or max(map(value,cand))<=value(greedy):break
    greedy=max(cand,key=value)
assert opt=={1,2} and greedy=={0} and value(opt)==3 and value(greedy)==Q(5,2)
for i in opt:assert fee<=F(opt)-F(opt-{i})<=F({i})
print('coverage greedy',sorted(greedy),value(greedy),'optimum',sorted(opt),value(opt))
# Four independent target bits, sensors reveal disjoint subsets (deterministic
# conditional on the target). Log-score savings are counts of distinct bits.
sensors=({1,2},{2,3},{3,4}); h=Q(6,5)
score=lambda s:F(s)-h*len(s); opt=max(sets,key=score)
assert len(opt)<=4//h and all(F({i})>=h for i in opt)
print('log-loss bits',F(opt),'fee',h,'optimum',sorted(opt),'entropy count bound',4//h)
