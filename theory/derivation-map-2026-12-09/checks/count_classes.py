"""Count the derivation map's rows by class (first class of each row) and list second classes.

python3 theory/derivation-map-2026-12-09/checks/count_classes.py
"""
import os
import re
from collections import Counter

MAP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "MAP.md")
ROW = re.compile(r"^\| ([KRPS]\d\d[a-z]?) \|")
first, second, n = Counter(), Counter(), 0
for line in open(MAP, encoding="utf-8"):
    if not ROW.match(line):
        continue
    n += 1
    cls = line.split(" | ")[2]
    parts = [p.strip().split(" ")[0] for p in cls.split("/")]
    first[parts[0]] += 1
    for p in set(parts[1:]) - {parts[0]}:
        second[p] += 1
groups = {"A": ["A"], "B": ["B-eq", "B-ing", "B-obd"], "C": ["C-ext", "C-inc", "C-ref", "C-stale"], "D": ["D"]}
print("| class | rows | of which |")
print("|---|---|---|")
for g, subs in groups.items():
    tot = sum(first[x] for x in subs)
    print("| %s | %d | %s |" % (g, tot, ", ".join("%s %d" % (x, first[x]) for x in subs)))
print("| total | %d | |" % n)
print()
print("Rows with a second class: " + ", ".join("%s %d" % (k, second[k]) for k in sorted(second)) + ".")
unknown = set(first) - {x for v in groups.values() for x in v}
if unknown:
    raise SystemExit("unknown class labels: %s" % sorted(unknown))
