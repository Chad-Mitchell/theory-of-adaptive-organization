#!/usr/bin/env python3
"""Banned-word lint for maintained docs and for every line a change adds (stdlib only).

Words: puzzle, bill, kill, dead, verdict (and their plain forms: puzzles, bills,
billed, billing, kills, killed, killing, verdicts). GTAO says miss, cost, open
question, result, and outcome instead (process/PROCESS.md section 2).

Two checks, both run from tools/check_consistency.py:

  A. `puzzle` anywhere in a maintained doc fails (the maintained docs are clean
     after the 24 November 2026 sweep);
  B. any line ADDED to a `.md` file, compared with `origin/main`, that contains one
     of the five words fails. Old lines are not rescanned (many dated records
     use "kill rule" as a locked-test term); a changed line counts as added.

Locked files are never edited to satisfy this lint. A path is skipped, while its bytes are
unchanged, if (1) a hash-lock line (`<sha256>  <path>` in a *.sha256, SHA256SUMS* or
LOCK*.txt file) names it and the file still hashes to that value (or to it after the
public-readiness scrub is reversed), or (2) process/LOCKED_BLOBS.txt, read from
origin/main, lists its path and current git blob id
(for files locked by commit order, not by hash). A new line in that file only
takes effect after it is on main, so a PR cannot add an exemption and a banned
word in the same change. Edit a locked file and the exemption ends.

C. any line ADDED to a `.md` or `.lean` file that uses "law" or "laws" fails, except inside the
     hypothesis sentence (CORE.md:7, byte for byte) and in a prior-art or physics name: a listed name,
     with or without a possessive (power law, area law, Newton's laws, Fitts' law, law of large numbers,
     second law; LAW_NAMES below; an unlisted name is added there, never a catch-all), or a cited title in a Markdown link. The rule is
     process/VOCABULARY.md section 10 and process/PROCESS.md section 2; FAILURES APC-LAW-1 is the miss it
     fixes (the rule rested on memory and the reader). Same exemptions as B (quotes, banned-ok, locked files).
     `python3 tools/banned_words.py --law-all` lists every such use already in the repo (information only).

Exempt: text inside backticks, straight double quotes or curly quotes (the word is
quoted, not used); a line with `<!-- banned-ok: reason -->` (reviewable escape);
and, in process/PROCESS.md, process/VOCABULARY.md and process/FAILURES.md only,
table rows, lines that list two or more of the words, and lines that say the
word is banned.
"""
from __future__ import annotations

import hashlib
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

WORD = re.compile(r"\b(puzzles?|bills?|billed|billing|kill(?:s|ed|ing)?|dead|verdicts?)\b", re.I)
PUZZLE = re.compile(r"\bpuzzles?\b", re.I)
QUOTED = re.compile(r"`[^`]*`|\"[^\"]*\"|“[^”]*”|‘[^’]*’")
ESCAPE = re.compile(r"<!--\s*banned-ok:\s*\S.*?-->")
RULE_FILES = {"process/PROCESS.md", "process/VOCABULARY.md", "process/FAILURES.md"}
RULE_SAYS = re.compile(r"\b(banned|bans?|never say|do not say|don't say|not say|wording rule|no \w+ wording)\b", re.I)


HYPOTHESIS = "The law of adaptive organization (hypothesis): Across adaptive systems that qualify ahead of time, measured costs, mistakes, and survival limits predict which reachable designs are favored. Independently measured reachability and selection dynamics predict how often those designs appear and how fast. With strong selection and enough time, observed costs settle within a calculable distance of the best reachable safe design."
LEGACY_HYPOTHESIS = "The law of adaptive organization (hypothesis): strongly selected systems minimize the cost of judgment."  # frozen pages
LAW = re.compile(r"\blaws?\b", re.I)
_NAMED = (r"power|area|volume|inverse[- ]square|conservation|gas|"
          r"Arrhenius|Zipf|Kleiber|Benford|Moore|Amdahl|Gustafson|Pareto|Heaps|Hick|Fitts|Stevens|Weber|Fechner|"
          r"Weber[-–]Fechner|Ohm|Fick|Fourier|Newton|Kepler|Hooke|Boyle|Charles|Snell|Stokes|Darcy|Gauss|Faraday|"
          r"Coulomb|Amp[eè]re|Hubble|Curie|Hess|Henry|Raoult|Wien|Planck|Stefan[-–]Boltzmann|Kirchhoff|Lenz|"
          r"Metcalfe|Goodhart|Campbell|Liebig|Hardy[-–]Weinberg|Yerkes[-–]Dodson|Lotka|Bradford|Okun|Gresham|"
          r"Taylor|Ashby|Bergmann|Allen|Gutenberg[-–]Richter|Omori|Horton|Murray|Poiseuille|Beer[-–]Lambert|Malus|"
          r"Brooks|Conway|Parkinson|Little|Rent|Kolmogorov|Wiedemann[-–]Franz|Dulong[-–]Petit|Gibbs|Boltzmann")
LAW_NAMES = re.compile(
    r"(?i:\b(?:%s)(?:['’]s?)?[- ]laws?\b)" % _NAMED +                # listed names: power law, Zipf's law, Fitts' law
    r"|(?i:\b(?:zeroth|first|second|third)[- ]laws?\b(?!\s+of\s+adaptive))"      # thermodynamics, Newton
    r"|(?i:\blaws?\s+of\s+(?:large numbers|small numbers|total (?:probability|expectation|variance)|"
    r"the iterated logarithm|requisite variety|mass action|motion|thermodynamics|physics|nature|"
    r"corresponding states|cosines|sines|the unconscious statistician)\b)")
LAW_ID = re.compile(r"\b[A-Z0-9]+(?:-[A-Z0-9]+)*-LAWS?(?:-[A-Z0-9]+)*\b")   # a ledger id such as APC-LAW-1
LINK_TEXT = re.compile(r"\[[^\]]*\]\(https?://[^)]*\)")   # a cited title in a Markdown link


def law_hits(line, path=""):
    """Uses of "law"/"laws" outside the hypothesis sentence and prior-art or physics names, or []."""
    if ESCAPE.search(line):
        return []
    s = line.replace(HYPOTHESIS, " ").replace(LEGACY_HYPOTHESIS, " ")
    s = LINK_TEXT.sub(" ", s)
    s = LAW_ID.sub(" ", s)
    s = unquoted(s)
    s = LAW_NAMES.sub(" ", s)
    found = [m.group(0).lower() for m in LAW.finditer(s)]
    if found and path in RULE_FILES and (line.lstrip().startswith("|") or RULE_SAYS.search(line)):
        return []
    return found


def unquoted(line):
    return QUOTED.sub(" ", line)


def hits(line, path=""):
    """The banned words used (not quoted) on this line, or []."""
    if ESCAPE.search(line):
        return []
    found = [m.group(0).lower() for m in WORD.finditer(unquoted(line))]
    if not found:
        return []
    if path in RULE_FILES:
        distinct = {re.sub(r"(s|ed|ing)$", "", f) for f in found}
        if line.lstrip().startswith("|") or len(distinct) >= 2 or RULE_SAYS.search(line):
            return []
    return found


def puzzle_hits(line, path=""):
    if ESCAPE.search(line):
        return []
    if path in RULE_FILES and (line.lstrip().startswith("|") or RULE_SAYS.search(line)):
        return []
    return [m.group(0).lower() for m in PUZZLE.finditer(unquoted(line))]


def git(root, *args):
    return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)


def base_ref(root):
    """origin/main if present, else None (shallow or detached checkouts)."""
    r = git(root, "rev-parse", "--verify", "-q", "origin/main")
    return "origin/main" if r.returncode == 0 else None


def added_lines(root, base, globs=("*.md",)):
    """{path: [(lineno, text)]} for .md lines added or changed since the merge base with `base`,
    including uncommitted edits. A line that only rewrites paths through tools/movemap.py (it equals the move-map
    rewrite of a line it replaced, and that rewrite changed the line) is not new text and is dropped."""
    mb = git(root, "merge-base", "HEAD", base)
    if mb.returncode != 0:
        return None
    r = git(root, "diff", "-M", "-U0", "--no-color", mb.stdout.strip(), "--", *globs)
    if r.returncode != 0:
        return None
    out, removed, path, ln = {}, {}, None, 0
    for line in r.stdout.splitlines():
        if line.startswith("+++ "):
            path = line[6:] if line.startswith("+++ b/") else None
        elif line.startswith("--- "):
            continue
        elif line.startswith("@@"):
            m = re.match(r"@@ -\S+ \+(\d+)", line)
            ln = int(m.group(1)) if m else 0
        elif line.startswith("+") and path:
            out.setdefault(path, []).append((ln, line[1:]))
            ln += 1
        elif line.startswith("-") and path is not None:
            removed.setdefault(path, []).append(line[1:])
    return _drop_path_only(out, removed)


def _archive_rewrite(text):
    """Rewrite the root-relative old paths of the 2 Dec 2026 archive move (archive/MOVES.tsv) to their new paths."""
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    f = os.path.join(root, "archive", "MOVES.tsv")
    if not os.path.isfile(f):
        return text
    pre = {}
    for line in open(f, encoding="utf-8").read().splitlines()[1:]:
        a, _, b = line.partition("\t")
        if b.startswith("archive/physics-tabled/tools/"):
            pre[a] = b
        elif b.startswith("archive/physics-tabled/"):
            top = b[len("archive/physics-tabled/"):].split("/")[0]
            pre["theory/" + top] = "archive/physics-tabled/" + top
        else:
            pre[a] = b
    keys = sorted(pre, key=len, reverse=True)
    rx = re.compile(r"(?<![\w./\-])(" + "|".join(re.escape(k) for k in keys) + ")")
    return rx.sub(lambda m: pre[m.group(1)], text)


def _drop_path_only(out, removed):
    """Drop added lines that are the move-map rewrite of a removed line. Only a base line that the rewrite changes
    counts, so copying an old line unchanged into a new place is still new text."""
    try:
        import movemap
    except ImportError:  # a copy of the tools without the map: nothing moves
        return out
    res = {}
    for p, rows in out.items():
        def rw(x):
            return _archive_rewrite(movemap.rewrite(x))
        moved = {rw(x) for x in removed.get(p, []) if rw(x) != x}
        keep = [(n, t) for n, t in rows if t not in moved]
        if keep:
            res[p] = keep
    return res


LOCKED_BLOBS = "process/LOCKED_BLOBS.txt"


def parse_blob_list(text):
    """{path: blob id} from the contents of LOCKED_BLOBS.txt."""
    out = {}
    for line in (text or "").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(None, 2)
        if len(parts) >= 3 and re.fullmatch(r"[0-9a-f]{40}", parts[1]):
            out[parts[0]] = parts[1]
    return out


def blob_list_ref(root):
    """origin/main if that ref exists, else None.

    There is no merge-base fallback: if origin/main is missing,
    `git merge-base HEAD origin/main` also fails.
    """
    if git(root, "rev-parse", "--verify", "-q", "origin/main").returncode == 0:
        return "origin/main"
    return None


def blob_list(root, ref=None):
    """{path: blob id} from process/LOCKED_BLOBS.txt at origin/main, not the working tree.

    A new exemption only takes effect after it is on main.
    """
    ref = ref or blob_list_ref(root)
    if not ref:
        return {}
    r = git(root, "show", "%s:%s" % (ref, LOCKED_BLOBS))
    if r.returncode != 0:
        return {}
    return parse_blob_list(r.stdout)


LOCK_FILE_RE = re.compile(r"(\.sha256|SHA256SUMS[^/]*|LOCK[^/]*\.txt)$")
LOCK_LINE_RE = re.compile(r"^\s*([0-9a-f]{64})\s+\*?(\S.*?)\s*$")
SKIP_DIRS = {".git", ".lake", "node_modules", "__pycache__"}
SCRUB_MAP = ((b"<repo>", b"/workspace/theory-of-adaptive-organization"), (b"<local>", b"/workspace"))


def git_blob(b):
    return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()


def locked_paths(root):
    """Paths that are locked and whose bytes still match their lock (hash lines or the blob list).
    Same reading of lock files as tools/verify_locks.py."""
    exempt = set()
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in fn:
            if not LOCK_FILE_RE.search(f):
                continue
            lf = os.path.relpath(os.path.join(dp, f), root).replace(os.sep, "/")
            d = os.path.dirname(lf)
            for line in open(os.path.join(root, lf), encoding="utf-8", errors="replace"):
                m = LOCK_LINE_RE.match(line)
                if not m:
                    continue
                hx, p = m.groups()
                p = p[2:] if p.startswith("./") else p
                for cand in (os.path.normpath(os.path.join(d, p)).replace(os.sep, "/"), os.path.normpath(p).replace(os.sep, "/")):
                    fp = os.path.join(root, cand)
                    if os.path.isfile(fp):
                        b = open(fp, "rb").read()
                        un = b
                        for x, y in SCRUB_MAP:
                            un = un.replace(x, y)
                        if hashlib.sha256(b).hexdigest() == hx or hashlib.sha256(un).hexdigest() == hx:
                            exempt.add(cand)
                        break
    for path, blob in blob_list(root).items():
        fp = os.path.join(root, path)
        if os.path.isfile(fp) and git_blob(open(fp, "rb").read()) == blob:
            exempt.add(path)
    return exempt


def check_added(root, base=None):
    """(fails, note). note is a string when the comparison could not run."""
    base = base or base_ref(root)
    if base is None:
        return [], "banned-word check on added lines skipped: no origin/main to compare with (run `git fetch origin main`)"
    added = added_lines(root, base)
    if added is None:
        return [], "banned-word check on added lines skipped: could not diff against %s" % base
    fails = []
    locked = locked_paths(root)
    for path, rows in sorted(added.items()):
        if path in locked:
            continue
        for ln, text in rows:
            h = hits(text, path)
            if h:
                fails.append("banned word %s added at %s:%d: %s" % (sorted(set(h)), path, ln, text.strip()[:140]))
    # C. "law" outside the hypothesis sentence and prior-art or physics names, in added .md and .lean lines
    for path, rows in sorted((added_lines(root, base, ("*.md", "*.lean")) or {}).items()):
        if path in locked:
            continue
        for ln, text in rows:
            if law_hits(text, path):
                fails.append("\"law\" outside the hypothesis sentence or a prior-art/physics name added at %s:%d "
                             "(process/VOCABULARY.md section 10; say distribution, form, exponent or rule): %s"
                             % (path, ln, text.strip()[:140]))
    return fails, None


def law_all(root):
    """[(path, lineno, text)] for every use of "law" in tracked .md and .lean files that check C would flag if the
    line were added (information only: old lines are not rescanned, and locked files are skipped)."""
    r = git(root, "ls-files", "--", "*.md", "*.lean")
    locked = locked_paths(root)
    out = []
    for p in r.stdout.split("\n"):
        if not p or p in locked or not os.path.isfile(os.path.join(root, p)):
            continue
        for i, text in enumerate(open(os.path.join(root, p), encoding="utf-8", errors="replace"), 1):
            if law_hits(text, p):
                out.append((p, i, text.rstrip("\n")))
    return out


def check_puzzle(root, maintained):
    fails = []
    for p in maintained:
        fp = os.path.join(root, p)
        if not os.path.exists(fp):
            continue
        for i, text in enumerate(open(fp, encoding="utf-8", errors="replace"), 1):
            if puzzle_hits(text, p):
                fails.append("puzzle in maintained doc %s:%d: %s" % (p, i, text.strip()[:140]))
    return fails


def main(argv=None):
    """Standalone entry point: checks A, B and C above. Exit 0 = PASS, 1 = FAIL, 2 = PARTIAL."""
    argv = sys.argv if argv is None else argv
    if len(argv) > 1 and argv[1] == "--law-all":
        root = argv[2] if len(argv) > 2 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        rows = law_all(root)
        for p, i, text in rows:
            print("  INFO %s:%d: %s" % (p, i, text.strip()[:160]))
        print("law-all: %d line(s) in %d file(s) (information only; not a FAIL)" % (len(rows), len({r[0] for r in rows})))
        return 0
    root = argv[1] if len(argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from check_consistency import MAINTAINED_DOCS
    fails = check_puzzle(root, MAINTAINED_DOCS)
    added, note = check_added(root)
    fails += added
    for f in fails:
        print("  FAIL " + f)
    if note:
        print("  PARTIAL " + note)
    print("banned words: maintained docs %d, %d FAIL(s)" % (len(MAINTAINED_DOCS), len(fails)))
    if fails:
        print("RESULT: FAIL")
        return 1
    if note:
        print("RESULT: PARTIAL (not everything was checked)")
        return 2
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
