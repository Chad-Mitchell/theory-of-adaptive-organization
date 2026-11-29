#!/usr/bin/env python3
"""Resolve every DOI cited in theory/nesting-2026-11-28/TIME.md on api.crossref.org.

Run from the repo root (needs network):
  nice -n 19 python3 theory/nesting-2026-11-28/checks/crossref_time.py > theory/nesting-2026-11-28/checks/crossref_time.out
Prints one line per DOI: status, first author family name, year, container,
volume, first page, title. Not run by the test suite (network)."""
import json
import re
import sys
import time
import urllib.request

DOIS = [
    "10.4171/JEMS/14",              # Bovier, Eckhoff, Gayrard & Klein 2004 (JEMS 6) exit times
    "10.4171/JEMS/22",              # Bovier, Gayrard & Klein 2005 (JEMS 7) small eigenvalues
    "10.1007/978-3-642-25847-3",    # Freidlin & Wentzell, 3rd ed. 2012
    "10.1287/moor.13.2.311",        # Hajek 1988
    "10.1016/0022-1236(89)90023-2", # Holley, Kusuoka & Stroock 1989
    "10.1007/BF01224127",           # Holley & Stroock 1988
    "10.1137/0325042",              # Chiang, Hwang & Sheu 1987
    "10.1214/aop/1176989682",       # Catoni 1992
    "10.1214/aoap/1034968224",      # Diaconis & Saloff-Coste 1996
    "10.1214/14-aop908",            # Menz & Schlichting 2014
    "10.1209/0295-5075/87/60005",   # Vaikuntanathan & Jarzynski 2009
    "10.1103/PhysRevLett.108.190602",  # Sivak & Crooks 2012
    "10.1103/RevModPhys.62.251",    # Haenggi, Talkner & Borkovec 1990
    "10.1016/S0031-8914(40)90098-2",  # Kramers 1940
    "10.1214/aop/1176994579",       # Hwang 1980
]


def main():
    toy = len(sys.argv) > 1 and sys.argv[1] == "toy"
    dois = DOIS[:3] if toy else DOIS
    bad = 0
    for doi in dois:
        req = urllib.request.Request("https://api.crossref.org/works/" + doi,
                                     headers={"User-Agent": "gtao-doi-check/1.0 (mailto:chad39@gmail.com)"})
        m = None
        err = None
        for attempt in range(4):
            try:
                with urllib.request.urlopen(req, timeout=30) as r:
                    m = json.load(r)["message"]
                break
            except Exception as e:  # noqa: BLE001
                err = e
                time.sleep(2.0 * (attempt + 1))
        if m is None:
            bad += 1
            print("BAD %s | %s" % (doi, err))
            continue
        au = (m.get("author") or [{}])[0].get("family", "?")
        yr = (m.get("issued", {}).get("date-parts") or [[None]])[0][0]
        ct = (m.get("container-title") or ["?"])[0]
        print("OK  %s | %s | %s | %s | vol %s | p %s | %s" % (
            doi, au, yr, ct, m.get("volume", "-"), m.get("page", "-"),
            " ".join(re.sub(r"<[^>]+>", "", (m.get("title") or ["?"])[0]).split())))
        time.sleep(0.5)
    print("resolved %d of %d" % (len(dois) - bad, len(dois)))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
