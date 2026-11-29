"""check_post_links.py: live pages state their content and carry no pointer to a post.

Links run one way (Chad, 29 November 2026): posts point at repo pages, never the reverse. A live page
(README.md, CORE.md, THEORY.md, theory/, process/ except process/FAILURES.md, formal/, measurement/) carries
no x.com or twitter.com post URL, or a mirror of one (fxtwitter, vxtwitter, fixupx, xcancel, any nitter
instance; a path with /status/ or /i/status/, also inside an HTML comment), no t.co short link, and no
standalone 17-19 digit post id. Text files are scanned by extension (TEXT), logs and check output included.
A profile URL with no /status/ path (https://x.com/<handle>) is allowed.
A decimal fraction (0.12345678901234567) and a DOI suffix are not ids. Dated history (records/ and the
append-only process/FAILURES.md) is not scanned, so it may still name posts.

  python3 tools/check_post_links.py [ROOT]
"""
from __future__ import annotations

import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["README.md", "CORE.md", "THEORY.md"]
DIRS = ["theory", "process", "formal", "measurement"]
SKIP = {"process/FAILURES.md"}
TEXT = (".md", ".txt", ".lean", ".py", ".tex", ".csv", ".json", ".yaml", ".yml", ".out", ".sh", ".log", ".stdout", ".diff")

# A post host: X, Twitter, their fix-up mirrors, xcancel, and any nitter instance. The left boundary keeps a host
# that merely ends in x.com (dropbox.com) from matching.
HOST = r"(?<![\w.-])(?:https?://)?(?:(?:www|mobile)\.)?(?:x\.com|twitter\.com|fxtwitter\.com|vxtwitter\.com|fixupx\.com|xcancel\.com|nitter(?:\.[\w-]+)+)"
STATUS = re.compile(HOST + r"/[^\s)\]>\"'`]*?/status(?:es)?/\d+", re.I)
# A t.co short link hides which post it opens, so any t.co link is a post pointer.
SHORT = re.compile(r"(?<![\w.-])(?:https?://)?t\.co/[A-Za-z0-9]+", re.I)
BARE_ID = re.compile(r"(?<![\w.\-/])\d{17,19}(?![\w])")
DOI = re.compile(r"\b10\.\d{4,9}/\S+")


def scanned(root):
    """Live-page files, from git when the tree is a repo, else from the folder."""
    r = subprocess.run(["git", "-C", root, "ls-files"], capture_output=True, text=True)
    if r.returncode == 0 and r.stdout.strip():
        files = [x for x in r.stdout.split("\n") if x]
    else:
        files = []
        for dp, dn, fn in os.walk(root):
            dn[:] = [d for d in dn if d not in (".git", "__pycache__", ".lake")]
            files += [os.path.relpath(os.path.join(dp, f), root).replace(os.sep, "/") for f in fn]
    out = []
    for f in sorted(files):
        if f in SKIP or not f.endswith(TEXT):
            continue
        if f in FILES or f.split("/", 1)[0] in DIRS and "/" in f:
            out.append(f)
    return out


def line_fails(line):
    """The post URLs and bare post ids on one line."""
    found = [m.group(0) for m in STATUS.finditer(line)] + [m.group(0) for m in SHORT.finditer(line)]
    rest = DOI.sub(" ", SHORT.sub(" ", STATUS.sub(" ", line)))
    found += ["post id " + m.group(0) for m in BARE_ID.finditer(rest)]
    return found


def check(root=ROOT):
    fails = []
    files = scanned(root)
    for f in files:
        p = os.path.join(root, f)
        if not os.path.isfile(p):
            continue
        try:
            text = open(p, encoding="utf-8").read()
        except UnicodeDecodeError:
            continue
        for n, line in enumerate(text.split("\n"), 1):
            for x in line_fails(line):
                fails.append("%s:%d: %s (state the content; only records/ and process/FAILURES.md may name posts)"
                             % (f, n, x))
    return fails, len(files)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    root = argv[0] if argv else ROOT
    fails, n = check(root)
    for x in fails:
        print("  FAIL " + x)
    print("post links: %d live files scanned; RESULT: %s" % (n, "FAIL" if fails else "PASS"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
