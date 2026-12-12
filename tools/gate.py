#!/usr/bin/env python3
"""The merge gate's own checks (process/PREREG_GATE.md section 2; process/PROCESS.md section 4).

  1. Hypothesis: CORE.md line 7 is the hypothesis sentence, byte for byte, and README.md line 7 equals it.
  2. Prediction before result: in every folder that has a RESULTS*.md and a PREREG*.md, every PREREG*.md was last
     changed (renames followed, pure renames ignored) in a proper ancestor of the commit that first added each
     RESULTS*.md, and no PREREG*.md was deleted after it. A new prediction after a result goes in a new folder.
  3. Closing keywords: no commit message in RANGE (and no PR body) says close/fix/resolve #N for another PR
     (FAILURES REPO-CURRENT-3), unless it says `closes-ok: #N <reason>`.

Offline and read-only. It reads order in git history, never a file's wording.

  python3 tools/gate.py [--range origin/main..HEAD] [--pr N] [--body-file F]
Exit 0 = PASS, 1 = FAIL.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPSTREAM = "Chad-Mitchell/theory-of-adaptive-organization"
HYPOTHESIS_LINE = ("**The law of adaptive organization (hypothesis): " + 'Across adaptive systems that qualify ahead of time, measured costs, mistakes, and survival limits predict which reachable designs are favored. Independently measured reachability and selection dynamics predict how often those designs appear and how fast. With strong selection and enough time, observed costs settle within a calculable distance of the best reachable safe design.' + "**")
# The wording before the 11 Dec 2026 sharpening. Frozen pages (THEORY.md, dated theory notes, PREREGs, the archive) keep
# it byte for byte, so the claim and vocabulary checks accept it on those pages only; README.md:7 and CORE.md:7 carry
# HYPOTHESIS_LINE.
LEGACY_HYPOTHESIS_LINE = ("**The law of adaptive organization (hypothesis): strongly selected systems minimize the cost of "
                          "judgment.**")

# Folders whose history broke the order before this check existed (main at GATE_ADOPTED, 28 Nov 2026): a PREREG
# committed with its results (imports of 18-21 Nov work), edited by the 18 Nov path scrub d513528, or a later prereg
# added to a scored folder (two-route PREREG_2 to PREREG_4a, ecoli, grid). In these folders a PREREG*.md may not change
# after GATE_ADOPTED. A folder counts only if its first result is already in GATE_ADOPTED, so the list cannot grow.
# The list is keyed by the folder's path today: renaming an old folder drops it out of OLD_ORDER and the strict rule
# then applies (usually a FAIL, because the original PREREG and RESULTS were often committed together).
GATE_ADOPTED = "b73db4cd5144cbedd8bc3226ac5bf69bc06a940e"
OLD_ORDER = {
    "measurement/estimators", "records/prereg/WIKIDATA-BAND", "records/reviews/night2/SELF", "records/tests/C3",
    "records/tests/DECISIVE/banks", "records/tests/DRIFT1", "records/tests/F1", "records/tests/LFK_SPF",
    "records/tests/SPF_NOISE_PROXY", "theory/antifragility_checks", "theory/bridge_2026-11-21",
    "theory/keystone_checks/holographic_2026-11-20", "theory/keystone_checks/waterfill_2026-11-20",
    "theory/measured/ecoli", "theory/measured/grid", "theory/measured/grid_cross_2026-11-21", "theory/sim1_2026-11-21",
    "theory/two-route-2026-11-25",
}


def git(root, *args):
    return subprocess.run(["git", "-C", root, *args], capture_output=True, text=True)


# ------------------------------------------------------------------ 1. hypothesis
def hypothesis_fails(root):
    def line7(p):
        f = os.path.join(root, p)
        lines = open(f, encoding="utf-8").read().split("\n") if os.path.isfile(f) else []
        return lines[6] if len(lines) > 6 else None
    core, readme = line7("CORE.md"), line7("README.md")
    fails = []
    if core != HYPOTHESIS_LINE:
        fails.append("hypothesis: CORE.md:7 is not the locked sentence")
    if readme != core:
        fails.append("hypothesis: README.md:7 differs from CORE.md:7")
    return fails


# ------------------------------------------------------------------ 2. prediction before result
def _ancestor(root, a, b):
    """True when commit a is a proper ancestor of commit b."""
    return a != b and git(root, "merge-base", "--is-ancestor", a, b).returncode == 0


def _first_add(root, path):
    out = git(root, "log", "--follow", "--cc", "--diff-filter=A", "--name-status", "--format=%x1e%H", "--", path).stdout
    shas = [rec.partition("\n")[0].strip() for rec in out.split("\x1e")[1:] if rec.partition("\n")[2].strip()]
    return shas[-1] if shas else None


def _last_change(root, path):
    """The last commit that changed the file's bytes (renames followed; a pure rename is not a change)."""
    out = git(root, "log", "--follow", "--cc", "-M", "--name-status", "--format=%x1e%H", "--", path).stdout
    for rec in out.split("\x1e")[1:]:
        sha, _, rest = rec.partition("\n")
        status = [x for x in rest.split("\n") if x.strip()]
        if status and not any(x.startswith("R100") for x in status):
            return sha.strip()
    return None


def order_fails(root, old=None, adopted=GATE_ADOPTED):
    old = OLD_ORDER if old is None else old
    if git(root, "rev-parse", "--is-shallow-repository").stdout.strip() == "true":
        return ["order: shallow clone; the order check needs full history"]
    files = [f for f in git(root, "ls-files").stdout.split("\n") if f]
    results = [f for f in files if re.match(r"RESULTS[^/]*\.md$", os.path.basename(f))]
    fails = []
    for folder in sorted({os.path.dirname(f) for f in results}):
        if not folder:
            continue
        spec = ":(glob)%s/PREREG*.md" % folder
        if not git(root, "log", "-1", "--format=%H", "--", spec).stdout.strip():
            continue  # never preregistered: not a scored test
        preregs = [f for f in files if os.path.dirname(f) == folder and re.match(r"PREREG[^/]*\.md$", os.path.basename(f))]
        out = git(root, "log", "--cc", "--diff-filter=D", "--name-status", "--format=%x1e%H", "--", spec).stdout
        deleted = [rec.partition("\n")[0].strip() for rec in out.split("\x1e")[1:] if rec.partition("\n")[2].strip()]
        bars = [(r, _first_add(root, r)) for r in results if os.path.dirname(r) == folder]
        if folder in old and all(b and git(root, "merge-base", "--is-ancestor", b, adopted).returncode == 0
                                 for _r, b in bars):
            bars = [("the adoption of this check", adopted)]
        for what, bar in bars:
            if bar is None:
                continue
            for p in preregs:
                last = _last_change(root, p)
                if last and not _ancestor(root, last, bar):
                    fails.append("order: %s was changed at %s, not before %s (%s); a prediction is locked before "
                                 "its result, and a new prediction goes in a new folder" % (p, last[:10], what, bar[:10]))
            for d in deleted:
                if not _ancestor(root, d, bar):
                    fails.append("order: a PREREG*.md in %s was deleted at %s, after %s" % (folder, d[:10], what))
    return fails


# ------------------------------------------------------------------ 3. closing keywords
FENCE_RE = re.compile(r"```.*?```|~~~.*?~~~", re.S)
CLOSING_RE = re.compile(
    r"\b(close[sd]?|fix(?:e[sd])?|resolve[sd]?)\b:?\s*"
    r"(?:(?P<repo>[\w.-]+/[\w.-]+)#(?P<n1>\d+)|#(?P<n2>\d+)|https://github\.com/(?P<urepo>[\w.-]+/[\w.-]+)/(?:issues|pull)/(?P<n3>\d+))",
    re.I)
CLOSES_OK_RE = re.compile(r"closes-ok:\s*#(\d+)", re.I)


def _inside_quote(head):
    return (head.count("`") % 2 == 1 or head.count('"') % 2 == 1
            or head.count("\u201c") > head.count("\u201d") or head.count("\u2018") > head.count("\u2019"))


def closing_refs(text, self_number=None, self_repo=UPSTREAM):
    """[(keyword, repo, number)] that GitHub would close on merge, other than the PR itself or a `closes-ok: #N`."""
    allowed = {int(x) for x in CLOSES_OK_RE.findall(text or "")}
    out = []
    for line in FENCE_RE.sub(" ", text or "").splitlines():
        if line.lstrip().startswith(">"):
            continue
        for m in CLOSING_RE.finditer(line):
            if _inside_quote(line[:m.start()]):
                continue
            repo = m.group("repo") or m.group("urepo") or self_repo
            n = int(m.group("n1") or m.group("n2") or m.group("n3"))
            if n in allowed or (n == self_number and repo.lower() == self_repo.lower()):
                continue
            out.append((m.group(1).lower(), repo, n))
    return out


def closing_fails(root, rev_range="origin/main..HEAD", self_number=None, body_file=None):
    r = git(root, "log", "--format=%H%x1f%B%x1e", rev_range)
    if r.returncode != 0:
        return ["closing: git log %s failed: %s" % (rev_range, r.stderr.strip()[:120])]
    items = []
    for rec in r.stdout.split("\x1e"):
        rec = rec.strip("\n")
        if "\x1f" in rec:
            sha, msg = rec.split("\x1f", 1)
            items.append(("commit %s" % sha[:7], msg))
    if body_file:
        items.append(("the PR body", open(body_file, encoding="utf-8").read()))
    return ["closing: '%s %s#%d' in %s would close it on merge; write 'see #%d', or add 'closes-ok: #%d <reason>'"
            % (kw, repo, n, where, n, n) for where, text in items for kw, repo, n in closing_refs(text, self_number)]


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    opt = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d  # noqa: E731
    pr = int(opt("--pr")) if opt("--pr") else None
    fails = hypothesis_fails(ROOT) + order_fails(ROOT) + closing_fails(ROOT, opt("--range", "origin/main..HEAD"), pr,
                                                                       opt("--body-file"))
    for f in fails:
        print("  FAIL " + f)
    print("gate: %d FAIL(s); RESULT: %s" % (len(fails), "FAIL" if fails else "PASS"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
