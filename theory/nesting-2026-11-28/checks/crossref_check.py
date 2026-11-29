#!/usr/bin/env python3
"""Resolve every DOI cited in theory/nesting-2026-11-28/ on api.crossref.org.

Run from the repo root (needs network):
  nice -n 19 python3 theory/nesting-2026-11-28/checks/crossref_check.py > theory/nesting-2026-11-28/checks/crossref.out
Prints one line per DOI: status, first author family name, year, container,
volume, first page, title. Not run by the test suite (network)."""
import json
import re
import sys
import time
import urllib.request

DOIS = [
    "10.1006/game.1996.0044",       # Monderer & Shapley 1996
    "10.1006/game.1993.1023",       # Blume 1993
    "10.1016/S0165-1765(99)00196-2",  # Voorneveld 2000
    "10.1016/j.geb.2004.10.007",    # Dubey, Haimanko & Zapechelnyuk 2006
    "10.1007/s00199-008-0419-8",    # Jensen 2010 (online 2008)
    "10.1287/moor.1110.0500",       # Candogan, Menache, Ozdaglar & Parrilo 2011
    "10.2307/1911749",              # Rosen 1965
    "10.1016/j.jet.2009.01.007",    # Hofbauer & Sandholm 2009
    "10.1109/tac.2015.2423891",     # Kulkarni & Shanbhag 2015 (quasi-potential)
    "10.1051/proc/202171155",       # Multi-leader-follower potential games 2021
    "10.1007/s10107-022-01897-2",   # Cui & Shanbhag 2022
    "10.1007/BF01448388",           # Spingarn 1983 (partial inverse)
    "10.1137/21m1458594",           # Guducu, Liesen, Mehrmann & Szyld 2022
    "10.1088/0951-7715/23/9/006",   # Legoll & Lelievre 2010
    "10.1063/1.1749657",            # Kirkwood 1935 (potential of mean force)
    "10.1137/1031050",              # Meyer 1989 (stochastic complementation)
    "10.1287/mnsc.16.11.652",       # Geoffrion 1970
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
