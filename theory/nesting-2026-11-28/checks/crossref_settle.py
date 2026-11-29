"""Resolve the DOIs credited in SETTLE_MISMATCH.md on Crossref (network; run by hand, not by the tests)."""
import json, urllib.request, urllib.parse
DOIS = [
    ("Cetiner & Gunawardena 2022, PRE", "10.1103/PhysRevE.106.064128"),
    ("Maes & Netocny 2013, Ann. Henri Poincare", "10.1007/s00023-012-0214-8"),
    ("Alos-Ferrer & Netzer 2010, GEB", "10.1016/j.geb.2009.08.004"),
    ("Okada & Tercieux 2012, JET", "10.1016/j.jet.2012.01.011"),
    ("Catoni 1999, Sem. Prob. XXXIII", "10.1007/BFb0096510"),
    ("Young 1993, Econometrica", "10.2307/2951778"),
    ("Kandori, Mailath & Rob 1993, Econometrica", "10.2307/2951777"),
    ("Propp & Wilson 1998, J. Algorithms", "10.1006/jagm.1997.0917"),
    ("Wilson 1996, STOC", "10.1145/237814.237880"),
    ("Candogan, Ozdaglar & Parrilo 2013, GEB", "10.1016/j.geb.2013.07.001"),
    ("Monderer & Shapley 1996, GEB", "10.1006/game.1996.0044"),
]
for name, doi in DOIS:
    try:
        with urllib.request.urlopen("https://api.crossref.org/works/" + urllib.parse.quote(doi), timeout=30) as r:
            m = json.load(r)["message"]
        t = (m.get("title") or [""])[0]
        c = (m.get("container-title") or [""])[0]
        y = m.get("issued", {}).get("date-parts", [[0]])[0][0]
        print(f"OK   {doi} | {name} | {t[:80]} | {c[:50]} | {m.get('volume','')} {m.get('page','')} | {y}")
    except Exception as e:
        print(f"FAIL {doi} | {name} | {type(e).__name__}")
