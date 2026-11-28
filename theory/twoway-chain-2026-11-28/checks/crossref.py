"""Crossref lookup for the prior art cited in this folder: first by title query to find the DOI, then the DOI itself.
No derivation or computation on the scored questions."""
import json, sys, time, urllib.request, urllib.parse
UA = {"User-Agent": "gtao-crossref (mailto:chad39@gmail.com)"}
QUERIES = [
 "Distributed control of spatially invariant systems Bamieh Paganini Dahleh",
 "Optimal control of spatially distributed systems Motee Jadbabaie",
 "Coherence in large-scale networks: dimension-dependent limitations of local feedback Bamieh Jovanovic",
 "The rate at which energy decays in a damped string Cox Zuazua",
 "Propagation, observation, and control of waves approximated by finite difference methods Zuazua",
 "Boundary observability for the space-discretizations of the 1-d wave equation Infante Zuazua",
 "Control and stabilization for the wave equation in a bounded domain Chen",
 "String stability of interconnected systems Swaroop Hedrick",
 "Disturbance propagation in vehicle strings Seiler Pant Hedrick",
]
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=25) as r:
        return json.load(r)["message"]
def show(m, tag):
    a = m.get("author") or [{}]
    yr = (m.get("issued", {}).get("date-parts") or [[None]])[0][0]
    print(f"{tag} {m.get('DOI')} | {a[0].get('family','?')} {yr} | {(m.get('title') or ['?'])[0][:95]} | {(m.get('container-title') or ['?'])[0][:45]}")
for q in QUERIES:
    time.sleep(1.5)
    try:
        m = get("https://api.crossref.org/works?rows=2&query.bibliographic=" + urllib.parse.quote(q))
        print("Q:", q)
        for it in m["items"]: show(it, "   ")
    except Exception as e:
        print("ERR", q, e)
