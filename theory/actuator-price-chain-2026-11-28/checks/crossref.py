"""Crossref lookup for the prior art on actuator placement and sparse feedback, run before the lock.
No derivation or computation on the scored questions."""
import json, time, urllib.request, urllib.parse
UA = {"User-Agent": "gtao-crossref (mailto:chad39@gmail.com)"}
QUERIES = [
 "Design of optimal sparse feedback gains via the alternating direction method of multipliers Lin Fardad Jovanovic",
 "Linear-quadratic optimal actuator location Morris",
 "An algorithm for LQ optimal actuator location Darivandi Morris Khajepour",
 "Optimal shape and position of the actuators for the stabilization of a string Hebrard Henrot",
 "A spillover phenomenon in the optimal location of actuators Hebrard Henrot",
 "Controller architectures: tradeoffs between performance and structure Jovanovic Dhingra",
 "Submodularity of energy related controllability metrics Summers Cortesi Lygeros",
 "Minimal controllability problems Olshevsky",
 "Optimal observation of the one-dimensional wave equation Privat Trelat Zuazua",
 "Optimal actuator and sensor placement vibrating structures review van de Wal de Jager",
 "Sparsity-promoting optimal control of systems with symmetries consensus and synchronization networks Fardad Lin Jovanovic",
 "Actuator placement for sparse controllability Zhang Pasqualetti minimal",
]
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=25) as r:
        return json.load(r)["message"]
for q in QUERIES:
    time.sleep(1.5)
    try:
        m = get("https://api.crossref.org/works?rows=2&query.bibliographic=" + urllib.parse.quote(q))
        print("Q:", q)
        for it in m["items"]:
            a = it.get("author") or [{}]
            yr = (it.get("issued", {}).get("date-parts") or [[None]])[0][0]
            print("   ", it.get("DOI"), "|", a[0].get("family", "?"), yr, "|", (it.get("title") or ["?"])[0][:95], "|", (it.get("container-title") or ["?"])[0][:45])
    except Exception as e:
        print("ERR", q, e)
