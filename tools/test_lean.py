#!/usr/bin/env python3
# premerge: untraced   (the build writes /tmp/gtao-lean, so its PASS is never reused; tracing would only slow it)
"""Build the Lean 4 formalization on the commit under test.

The build runs only in the dedicated checkout at /tmp/gtao-lean (or
$GTAO_LEAN_DIR), never in the clone the test is run from. The test checks that
checkout out at the commit under test; if Lean, the checkout or the match is
missing it fails, because a skipped build must never count as a pass.

Run:  python3 -m pytest -q tools/test_lean.py
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Same token list as tools/check_lean.sh.
FORBIDDEN_RE = re.compile(
    r"(^|[^A-Za-z_])(sorry|admit|axiom|native_decide|unsafe|implemented_by)([^A-Za-z_]|$)"
)
SKIP_DIRS = {".lake", "lake-packages"}


def _lake_on_path() -> str | None:
    found = shutil.which("lake")
    if found:
        return found
    elan_lake = os.path.expanduser("~/.elan/bin/lake")
    if os.path.isfile(elan_lake) and os.access(elan_lake, os.X_OK):
        return elan_lake
    return None


def _strip_lean_comments(src: str) -> str:
    """Replace Lean line comments (`--`) and nested block comments (`/- ... -/`)
    with spaces, keeping newlines so reported line numbers stay aligned.

    `/--` and `/-!` documentation comments are block comments and are
    stripped.  A `--` that is the start of the block-comment closer `-/`
    is not treated as a line comment (that case is only reached at depth > 0).
    """
    out: list[str] = []
    i = 0
    n = len(src)
    depth = 0
    while i < n:
        if depth > 0:
            if src.startswith("/-", i):
                depth += 1
                out.append("  ")
                i += 2
            elif src.startswith("-/", i):
                depth -= 1
                out.append("  ")
                i += 2
            else:
                out.append("\n" if src[i] == "\n" else " ")
                i += 1
        else:
            if src.startswith("/-", i):
                depth = 1
                out.append("  ")
                i += 2
            elif src.startswith("--", i):
                while i < n and src[i] != "\n":
                    out.append(" ")
                    i += 1
            else:
                out.append(src[i])
                i += 1
    return "".join(out)


def test_lean_sources_have_no_sorry():
    """This assertion does not require Lean: no claimed proof may contain
    sorry, admit, axiom, native_decide, unsafe, or implemented_by.

    The name keeps the original test id.  Comments (line and block) are
    stripped before the scan so a word in a docstring is not a hit.
    Cache directories are not walked.
    """
    hits = []
    lean_root = os.path.join(ROOT, "formal", "lean")
    for dirpath, dirnames, filenames in os.walk(lean_root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if not name.endswith(".lean"):
                continue
            path = os.path.join(dirpath, name)
            with open(path, encoding="utf-8") as fh:
                stripped = _strip_lean_comments(fh.read())
            for i, line in enumerate(stripped.splitlines(), 1):
                if FORBIDDEN_RE.search(line):
                    hits.append("%s:%d: %s" % (path, i, line.rstrip()))
    assert hits == [], "forbidden token found in Lean sources:\n" + "\n".join(hits)


# Repo rule: `lake build` runs only in a dedicated checkout at /tmp/gtao-lean
# (override with GTAO_LEAN_DIR), never inside an ordinary clone, because a
# Mathlib cache unpacked into every clone exhausts the disk.
LEAN_HOME = os.environ.get("GTAO_LEAN_DIR", "/tmp/gtao-lean")


def _lean_tree(root: str) -> dict[str, bytes]:
    """Project files under formal/lean, excluding caches, as {relpath: bytes}."""
    base = os.path.join(root, "formal", "lean")
    out: dict[str, bytes] = {}
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            path = os.path.join(dirpath, name)
            with open(path, "rb") as fh:
                out[os.path.relpath(path, base)] = fh.read()
    return out


def _sync_lean_home():
    """Put the dedicated checkout on the commit under test (cloning it there first if it is missing). Fails, never
    skips, if it cannot be made to match. A leftover or interrupted clone is replaced: the clone is made in a
    sibling temp folder, then moved into place, so this does not depend on a hand-made /tmp/gtao-lean."""
    if not os.path.isdir(os.path.join(LEAN_HOME, ".git")):
        parent = os.path.dirname(os.path.abspath(LEAN_HOME)) or "."
        os.makedirs(parent, exist_ok=True)
        tmp = tempfile.mkdtemp(prefix="gtao-lean-clone-", dir=parent)
        try:
            dest = os.path.join(tmp, "repo")
            # --no-local: copy objects instead of inheriting ROOT's alternates, which point into a premerge run folder
            # that is deleted after the run and would leave this checkout unable to fetch (seen 8 Dec 2026).
            r = subprocess.run(["git", "clone", "-q", "--no-local", ROOT, dest], capture_output=True, text=True)
            assert r.returncode == 0, "cannot clone into %s: %s" % (LEAN_HOME, r.stderr.strip())
            os.makedirs(LEAN_HOME, exist_ok=True)
            for name in os.listdir(dest):
                src, dst = os.path.join(dest, name), os.path.join(LEAN_HOME, name)
                if os.path.lexists(dst):
                    if os.path.isdir(dst) and not os.path.islink(dst):
                        shutil.rmtree(dst)
                    else:
                        os.remove(dst)
                os.rename(src, dst)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    for cmd in (["git", "-C", LEAN_HOME, "fetch", "-q", ROOT, "HEAD"],
                ["git", "-C", LEAN_HOME, "checkout", "-q", "--detach", "FETCH_HEAD"]):
        r = subprocess.run(cmd, capture_output=True, text=True)
        assert r.returncode == 0, "cannot put %s on the commit under test: %s" % (LEAN_HOME, r.stderr.strip())


AUDIT_RE = re.compile(r"AxiomAudit: OK \((\d+) GTAO declarations")


def test_lean_build_if_available():
    """A skip is never a pass: if the build cannot run on the commit under test, this test fails. The declaration
    count the audit prints must equal `audit_count` in formal/lean/AUDIT.json, the one place the total is kept.
    Two premerges share /tmp/gtao-lean, so the sync and the build hold a lock on that folder (cloned there if missing)."""
    import fcntl
    import json
    assert _lake_on_path() is not None, ("Lean NOT checked: Lean 4 / lake is not installed, so no Lean proof was built; "
                                         "this test fails rather than skips (install Lean with elan; README.md, How to check it)")
    os.makedirs(LEAN_HOME, exist_ok=True)
    lock = os.open(LEAN_HOME, os.O_RDONLY)     # the lock is on the checkout folder itself: no lock file to delete
    fcntl.flock(lock, fcntl.LOCK_EX)
    try:
        if os.path.realpath(LEAN_HOME) != os.path.realpath(ROOT):
            _sync_lean_home()
            mine, theirs = _lean_tree(ROOT), _lean_tree(LEAN_HOME)
            # .gitignore and build outputs aside, the Lean sources must match byte for byte.
            diff = sorted(k for k in set(mine) | set(theirs) if mine.get(k) != theirs.get(k))
            assert not diff, ("formal/lean in %s still differs from this clone after checking out its commit (%s); "
                              "this clone has uncommitted Lean changes" % (LEAN_HOME, ", ".join(diff[:5])))
        script = os.path.join(LEAN_HOME, "tools", "check_lean.sh")
        assert os.path.isfile(script), "%s is missing from the commit under test" % script
        env = os.environ.copy()
        elan_bin = os.path.expanduser("~/.elan/bin")
        if os.path.isdir(elan_bin):
            env["PATH"] = elan_bin + os.pathsep + env.get("PATH", "")
        r = subprocess.run([script], cwd=LEAN_HOME, capture_output=True, text=True, env=env)
    finally:
        fcntl.flock(lock, fcntl.LOCK_UN)
        os.close(lock)
    assert r.returncode != 2, r.stdout + r.stderr
    assert r.returncode == 0, r.stdout + r.stderr
    assert "check_lean.sh: OK" in r.stdout
    m = AUDIT_RE.search(r.stdout + r.stderr)
    assert m, "the axiom audit printed no declaration count"
    want = json.load(open(os.path.join(ROOT, "formal", "lean", "AUDIT.json"), encoding="utf-8"))["audit_count"]
    assert int(m.group(1)) == want, ("the audit counts %s GTAO declarations; formal/lean/AUDIT.json says %s. Set "
                                     "audit_count to the audit's number" % (m.group(1), want))
