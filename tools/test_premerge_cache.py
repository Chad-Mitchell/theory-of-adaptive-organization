"""Tests for the job reuse in tools/premerge.sh and tools/premerge_cache.py: a local repository, a stand-in gh,
real strace (no network). A reused PASS needs every input the job read to be byte-identical."""
# premerge: untraced   (these tests run premerge.sh, which runs strace; strace cannot run under strace)
import glob
import json
import os
import shutil
import stat
import subprocess
import tempfile

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
PRE = os.path.join(HERE, "premerge.sh")
pytestmark = pytest.mark.skipif(shutil.which("strace") is None,
                                reason="no strace: premerge.sh runs every job and reuses nothing")


@pytest.fixture
def world():
    d = tempfile.mkdtemp()
    repo = os.path.join(d, "repo")
    os.makedirs(os.path.join(repo, "sub"))
    for p, t in (("a.txt", "a\n"), ("b.txt", "b\n"), ("sub/c.txt", "c\n")):
        open(os.path.join(repo, p), "w").write(t)
    g = lambda *a: subprocess.run(["git", *a], cwd=repo, check=True, capture_output=True, text=True).stdout.strip()
    g("init", "-q", "-b", "main")
    g("add", ".")
    g("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "a")
    gh = os.path.join(d, "gh")
    open(gh, "w").write("#!/usr/bin/env bash\ncase \"$1 $2\" in\n  \"pr view\") if [[ \"$*\" == *body* ]]; "
                        "then echo body; else cat %s/head; fi;;\nesac\n" % d)
    os.chmod(gh, os.stat(gh).st_mode | stat.S_IEXEC)
    env = dict(os.environ, GTAO_REPO_URL=repo, GTAO_PREMERGE_DIR=os.path.join(d, "ok"), GTAO_GH=gh, GTAO_JOBS="4")
    env.pop("GTAO_PREMERGE_CACHE", None)

    def commit(path=None, text=None, rm=None):
        if path:
            open(os.path.join(repo, path), "w").write(text)
        if rm:
            os.remove(os.path.join(repo, rm))
        g("add", "-A")
        g("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "c")
        return g("rev-parse", "HEAD")

    def pre(checks, **extra):
        r = subprocess.run([PRE, "--sha", g("rev-parse", "HEAD")], env=dict(env, GTAO_PREMERGE_CHECKS=checks, **extra),
                           capture_output=True, text=True)
        return r

    yield dict(d=d, repo=repo, commit=commit, pre=pre, ok=os.path.join(d, "ok"))
    shutil.rmtree(d)


def line(r, name):
    return [l for l in r.stdout.splitlines() if l.startswith(name)][0]


def reused(r, name):
    return "[reused " in line(r, name)


def test_unchanged_inputs_reuse_and_the_ok_still_lists_every_job_as_pass(world):
    a = world["pre"]("cat a.txt\ntrue")
    assert a.returncode == 0, a.stdout + a.stderr
    assert not reused(a, "cat a.txt")
    b = world["pre"]("cat a.txt\ntrue")
    assert b.returncode == 0 and reused(b, "cat a.txt") and reused(b, "true"), b.stdout
    sha = subprocess.run(["git", "rev-parse", "HEAD"], cwd=world["repo"], capture_output=True, text=True).stdout.strip()
    ok = open(os.path.join(world["ok"], sha + ".ok")).read().splitlines()
    assert ok[0] == "sha " + sha and "checks 2" in ok and "reused 2" in ok
    assert sum(l.endswith(" PASS") for l in ok) == 2


def test_a_change_to_a_file_the_job_read_reruns_it_and_an_unrelated_change_does_not(world):
    checks = "cat a.txt\ngrep -q b b.txt"
    assert world["pre"](checks).returncode == 0
    world["commit"]("a.txt", "a changed\n")
    r = world["pre"](checks)
    assert r.returncode == 0
    assert not reused(r, "cat a.txt") and reused(r, "grep -q b b.txt"), r.stdout
    world["commit"]("b.txt", "no longer\n")                  # the reused job would now fail: it must run and fail
    r = world["pre"](checks)
    assert r.returncode == 1 and "FAIL" in line(r, "grep -q b b.txt") and reused(r, "cat a.txt"), r.stdout


def test_a_file_the_job_found_absent_that_now_exists_reruns_it(world):
    checks = "test ! -e new.txt"
    assert world["pre"](checks).returncode == 0
    world["commit"]("new.txt", "x\n")
    r = world["pre"](checks)
    assert r.returncode == 1 and not reused(r, checks), r.stdout


def test_a_listed_folder_that_gains_a_file_reruns_the_job(world):
    checks = "test \"$(ls sub)\" = c.txt"
    assert world["pre"](checks).returncode == 0
    world["commit"]("sub/d.txt", "d\n")
    r = world["pre"](checks)
    assert r.returncode == 1 and not reused(r, "test "), r.stdout


def test_relative_paths_after_cd_and_in_child_processes_are_tracked(world):
    checks = "cd sub && python3 -c \"import subprocess; subprocess.run(['cat', 'c.txt'], check=True)\""
    assert world["pre"](checks).returncode == 0
    assert reused(world["pre"](checks), "cd sub")
    world["commit"]("sub/c.txt", "c2\n")
    assert not reused(world["pre"](checks), "cd sub")


def test_a_damaged_cache_entry_is_ignored_and_the_job_reruns(world):
    assert world["pre"]("cat a.txt").returncode == 0
    (f,) = glob.glob(os.path.join(world["ok"], "cache", "*", "*", "*.json"))
    doc = json.load(open(f))
    doc["body"]["inputs"] = []                               # a forged "reads nothing" entry: the checksum breaks
    open(f, "w").write(json.dumps(doc))
    r = world["pre"]("cat a.txt")
    assert r.returncode == 0 and not reused(r, "cat a.txt"), r.stdout
    open(glob.glob(os.path.join(world["ok"], "cache", "*", "*", "*.json"))[0], "w").write("{not json")
    r = world["pre"]("cat a.txt")
    assert r.returncode == 0 and not reused(r, "cat a.txt"), r.stdout


def test_failures_and_partials_are_never_stored(world):
    for checks in ("false", "echo 'RESULT: PARTIAL'"):
        assert world["pre"](checks).returncode == 1
        assert world["pre"](checks).returncode == 1
    assert glob.glob(os.path.join(world["ok"], "cache", "*", "*", "*.json")) == []


@pytest.mark.parametrize("checks", [
    "echo x > ../../../../outside.txt",                              # a write outside the job's own folder
    "python3 -c \"import socket; socket.socket().connect_ex(('127.0.0.1', 9))\"",   # a network connection
])
def test_a_job_the_tracer_cannot_account_for_always_reruns(world, checks):
    assert world["pre"](checks).returncode == 0
    r = world["pre"](checks)
    assert r.returncode == 0 and not reused(r, checks.split()[0]), r.stdout


def test_scratch_writes_are_allowed_and_reused(world):
    checks = "echo x > \"$TMPDIR/s\" && cat \"$TMPDIR/s\" a.txt"
    assert world["pre"](checks).returncode == 0
    assert reused(world["pre"](checks), "echo x")


def test_each_job_has_its_own_checkout_so_another_jobs_write_is_never_seen(world):
    checks = "echo changed > b.txt; sleep 2\nsleep 1; grep -qx b b.txt"
    assert world["pre"](checks).returncode == 0
    r = world["pre"](checks)
    assert r.returncode == 0 and reused(r, "echo changed") and reused(r, "sleep 1"), r.stdout


def test_an_outside_input_changed_while_the_job_ran_is_not_stored(world):
    f = os.path.join(world["d"], "outside.txt")
    open(f, "w").write("x\n")
    checks = "cat %s; sleep 3" % f
    # change it while the job runs: wait for the job's own process, then write
    p = subprocess.Popen(["bash", "-c", "until pgrep -f '[c]at %s; sleep 3' > /dev/null; do sleep 0.1; done; "
                                        "sleep 1.5; echo y > %s" % (f, f)])
    assert world["pre"](checks).returncode == 0
    p.wait()
    r = world["pre"](checks)
    assert not reused(r, "cat "), r.stdout


def test_cache_off_runs_everything(world):
    assert world["pre"]("cat a.txt").returncode == 0
    r = world["pre"]("cat a.txt", GTAO_PREMERGE_CACHE="0")
    assert r.returncode == 0 and not reused(r, "cat a.txt")


def test_a_different_command_or_environment_is_a_different_job(world):
    assert world["pre"]("cat a.txt").returncode == 0
    assert not reused(world["pre"]("cat  a.txt"), "cat  a.txt")
    assert not reused(world["pre"]("cat a.txt", TZ="UTC"), "cat a.txt")


def _hx(s):
    return '"' + "".join("\\x%02x" % b for b in s.encode()) + '"'


@pytest.mark.parametrize("line,problem", [
    ('chroot(%s) = 0' % _hx("/x"), "unhandled syscall"),
    ('inotify_add_watch(3, %s, IN_MODIFY) = 1' % _hx("/x"), "unhandled syscall"),
    ('open(%s, O_RDONLY) = 3' % _hx("rel.txt"), None),                 # relative, cwd known from the root
    ('openat(5, %s, O_RDONLY) = 3' % _hx("rel.txt"), "cannot resolve"),  # an fd strace did not name
    ('connect(3, {sa_family=AF_INET, sin_port=htons(443), sin_addr=inet_addr("1.2.3.4")}, 16) = 0', "network"),
])
def test_the_parser_flags_what_it_cannot_account_for(tmp_path, line, problem):
    import sys
    sys.path.insert(0, HERE)
    import premerge_cache
    (tmp_path / "t.100").write_text(line + "\n")
    tr = premerge_cache.parse(str(tmp_path / "t"), "/repo")
    if problem is None:
        assert tr.problems == [] and ("/repo/rel.txt", True) in tr.inputs
    else:
        assert tr.problems and problem in tr.problems[0], tr.problems


def test_a_job_that_rewrites_tree_files_is_reused_and_reruns_when_their_committed_state_changes(world):
    checks = "grep -qx a a.txt && echo z > a.txt && echo out > gen.txt && grep -qx out gen.txt"
    assert world["pre"](checks).returncode == 0
    assert reused(world["pre"](checks), "grep -qx a")
    world["commit"]("gen.txt", "committed\n")            # a file the job only wrote now exists at the start
    r = world["pre"](checks)
    assert r.returncode == 0 and not reused(r, "grep -qx a"), r.stdout
    world["commit"]("a.txt", "x\n")                       # the file it read before rewriting it changed
    r = world["pre"](checks)
    assert r.returncode == 1 and not reused(r, "grep -qx a"), r.stdout


def test_this_file_runs_untraced():
    """premerge.sh must honour the "# premerge: untraced" line above; under strace every reuse test here would
    see premerge's reuse turned off."""
    tracer = [l.split()[1] for l in open("/proc/self/status") if l.startswith("TracerPid:")][0]
    assert tracer == "0", "this test file ran under a tracer: premerge.sh ignored its untraced line"


def test_dotdot_paths_and_a_bare_git_probe_still_allow_reuse_but_git_history_does_not(world):
    checks = "cat sub/../a.txt && test -d .git\ngit log -1 --format=%H"
    assert world["pre"](checks).returncode == 0
    r = world["pre"](checks)
    assert reused(r, "cat sub/../a.txt") and not reused(r, "git log"), r.stdout
    world["commit"]("a.txt", "a2\n")
    assert not reused(world["pre"](checks), "cat sub/../a.txt")


def test_xattr_reads_are_inputs(world):
    checks = "python3 -c \"import os; assert os.listxattr('a.txt') == []\""
    assert world["pre"](checks).returncode == 0
    assert reused(world["pre"](checks), "python3 -c")


# ---- the independent read's adversarial cases (29 Nov 2026): commit A passes, a change breaks the job; a warm run
# ---- must rerun it (and so FAIL), never reuse the old PASS.

def _commit_many(world, files=(), rm=(), links=()):
    repo = world["repo"]
    for p in rm:
        full = os.path.join(repo, p)
        shutil.rmtree(full) if os.path.isdir(full) and not os.path.islink(full) else os.remove(full)
    for p, t in files:
        os.makedirs(os.path.dirname(os.path.join(repo, p)) or repo, exist_ok=True)
        open(os.path.join(repo, p), "w").write(t)
    for p, target in links:
        os.symlink(target, os.path.join(repo, p))
    return world["commit"]()


BROKEN = {   # name: (job, files for A, change to B as (files, rm, links))
    "dotdot": ("python3 -c \"assert open('dd/sub/../x.txt').read() == 'ok'\"",
               [("dd/sub/keep", ""), ("dd/x.txt", "ok")], ([], ["dd/sub"], [])),
    "dtype": ("python3 -c \"import os; assert not [f for r, ds, fs in os.walk('dt') for f in fs if f.endswith('.md')]\"",
              [("dt/notes", "x")], ([("dt/notes/x.md", "BAD")], ["dt/notes"], [])),
    "subprocess": ("python3 -c \"import subprocess; assert subprocess.run(['cat', 's.txt'], capture_output=True, "
                   "text=True).stdout == 'ok'\"", [("s.txt", "ok")], ([("s.txt", "no")], [], [])),
    "import": ("python3 -c \"import sys; sys.path.insert(0, 'imp'); import mymod; assert mymod.OK\"",
               [("imp/mymod.py", "OK = True\n")], ([("imp/mymod/__init__.py", "OK = False\n")], [], [])),
    "mmap": ("python3 -c \"import mmap; f = open('m.bin', 'rb'); assert mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)"
             "[:2] == b'ok'\"", [("m.bin", "ok")], ([("m.bin", "no")], [], [])),
    "symlink": ("python3 -c \"assert open('y/x').read() == 'ok'\"", [("y/x", "ok"), ("y/z", "no")],
                ([], ["y/x"], [("y/x", "z")])),
}


@pytest.mark.parametrize("case", sorted(BROKEN))
def test_a_change_that_breaks_the_job_is_never_covered_by_a_reused_pass(world, case):
    job, a_files, (b_files, b_rm, b_links) = BROKEN[case]
    _commit_many(world, a_files)
    assert world["pre"](job).returncode == 0
    assert reused(world["pre"](job), job[:20]) or case == "symlink"     # (sanity: the A run is reusable)
    _commit_many(world, b_files, b_rm, b_links)
    off = world["pre"](job, GTAO_PREMERGE_CACHE="0")
    assert off.returncode == 1, off.stdout                                # ground truth: B breaks the job
    r = world["pre"](job)
    assert r.returncode == 1 and not reused(r, job[:20]), r.stdout


def test_dotdot_reuse_still_works_while_the_folder_it_steps_out_of_stays_a_folder(world):
    _commit_many(world, [("dd/sub/keep", ""), ("dd/x.txt", "ok")])
    job = "cat dd/sub/../x.txt"
    assert world["pre"](job).returncode == 0
    _commit_many(world, [("unrelated.txt", "u")])
    assert reused(world["pre"](job), "cat dd/sub")


def _outside_world(world, interp_src="/bin/sh"):
    d = world["d"]
    os.makedirs(os.path.join(d, "bin"), exist_ok=True)
    shutil.copy(interp_src, os.path.join(d, "bin", "mysh"))
    open(os.path.join(d, "out.txt"), "w").write("ok")
    old = 1_700_000_000
    for p in ("bin/mysh", "out.txt"):
        os.utime(os.path.join(d, p), (old, old))
    _commit_many(world, [("sb/run.sh", "#!%s/bin/mysh\nexit 0\n" % d)])
    os.chmod(os.path.join(world["repo"], "sb/run.sh"), 0o755)
    world["commit"]()
    import time
    time.sleep(1.2)                     # outside inputs must predate the job by more than a second to be stored
    return d


def test_a_replaced_shebang_interpreter_outside_the_tree_reruns_the_job(world):
    d = _outside_world(world)
    job = "sb/run.sh"
    assert world["pre"](job).returncode == 0
    assert reused(world["pre"](job), job)
    tmp = os.path.join(d, "bin", "mysh.new")
    shutil.copy("/bin/false", tmp)
    os.utime(tmp, (1_700_000_000, 1_700_000_000))                       # same old mtime: only the bytes differ
    os.replace(tmp, os.path.join(d, "bin", "mysh"))
    import time
    time.sleep(1.2)
    r = world["pre"](job)
    assert r.returncode == 1 and not reused(r, job), r.stdout


@pytest.mark.parametrize("how", ["content", "created"])
def test_an_outside_file_that_changes_or_appears_reruns_the_job(world, how):
    d = _outside_world(world)
    target = os.path.join(d, "out.txt" if how == "content" else "flag")
    job = ("grep -qx ok %s" % target) if how == "content" else ("test ! -e %s" % target)
    assert world["pre"](job).returncode == 0
    assert reused(world["pre"](job), job[:12])
    open(target, "w").write("no")
    os.utime(target, (1_700_000_000, 1_700_000_000))
    import time
    time.sleep(1.2)
    r = world["pre"](job)
    assert r.returncode == 1 and not reused(r, job[:12]), r.stdout


@pytest.mark.parametrize("job,why", [
    ("python3 -c \"import ctypes, os; d = os.open('.', os.O_RDONLY); how = (ctypes.c_uint64 * 3)(0, 0, 0x10); "
     "fd = ctypes.CDLL(None, use_errno=True).syscall(437, d, b'/a.txt', how, 24); assert fd >= 0\"",
     "openat2 with RESOLVE_IN_ROOT"),
    ("cat /proc/self/cwd/a.txt", "process path"),
    ("printf '#!/bin/sh\\nexit 0\\n' > \"$TMPDIR/s\" && chmod +x \"$TMPDIR/s\" && \"$TMPDIR/s\"", "runs a file it wrote"),
])
def test_jobs_whose_reads_the_trace_cannot_pin_down_are_never_stored(world, job, why):
    r = world["pre"](job)
    assert r.returncode == 0, r.stdout
    log = glob.glob(os.path.join(world["ok"], "cache-*.log"))
    assert log and why in open(log[0]).read(), open(log[0]).read() if log else r.stdout
    assert not reused(world["pre"](job), job[:12])


def test_interpreters_lists_the_elf_loader_and_a_shebang_chain(tmp_path):
    import sys
    sys.path.insert(0, HERE)
    import premerge_cache
    sh = os.path.realpath(shutil.which("sh"))
    loader = premerge_cache.interpreters(sh, "/")
    assert loader and loader[0].startswith("/") and "ld" in os.path.basename(loader[0])
    (tmp_path / "s").write_text("#!  %s -e\nexit 0\n" % sh)
    assert premerge_cache.interpreters(str(tmp_path / "s"), "/") == [sh] + loader
    (tmp_path / "r").write_text("#!s\n")
    assert premerge_cache.interpreters(str(tmp_path / "r"), str(tmp_path))[0] == str(tmp_path / "s")
    (tmp_path / "b").write_bytes(b"MZ\x90\x00")
    with pytest.raises(ValueError):
        premerge_cache.interpreters(str(tmp_path / "b"), "/")
    assert premerge_cache.interpreters(str(tmp_path / "missing"), "/") == []


def _entry(cache, job, sv, version=None):
    import sys
    sys.path.insert(0, HERE)
    import premerge_cache as pc
    key = pc.key_of(job, sv)
    body = {"v": pc.VERSION if version is None else version, "key": key, "cmd": job["cmd"], "sha": "0" * 40,
            "pr": "none", "created": __import__("time").time(), "created_iso": "x", "seconds": 0, "inputs": []}
    h = __import__("hashlib").sha256(pc.canon(body).encode()).hexdigest()
    os.makedirs(os.path.join(cache, key[:2], key), exist_ok=True)
    f = os.path.join(cache, key[:2], key, h + ".json")
    open(f, "w").write(json.dumps({"body": body, "sha256": h}))
    return pc, f


def test_lookup_skips_untraced_jobs_and_entries_of_an_older_version(tmp_path):
    job = dict(i=0, name="j", cmd="true", repo=str(tmp_path), tree=str(tmp_path / "t"), work=str(tmp_path),
               job=str(tmp_path / "j"), out=str(tmp_path / "out0"), trace=str(tmp_path / "tr"), env={})
    cache = str(tmp_path / "cache")
    pc, f = _entry(cache, job, "sv")
    pc.strace_version = lambda: "sv"
    pc.lookup(cache, [dict(job, trace=None)])
    assert not os.path.exists(job["out"] + ".hit")                       # untraced: never looked up
    pc.lookup(cache, [job])
    assert os.path.exists(job["out"] + ".hit")                           # (the same entry serves a traced job)
    os.remove(job["out"] + ".hit"); os.remove(f)
    _entry(cache, job, "sv", version=pc.VERSION - 1)
    pc.lookup(cache, [job])
    assert not os.path.exists(job["out"] + ".hit")                       # an older format is never trusted


def test_the_parser_refuses_openat2_resolve_flags_and_execveat(tmp_path):
    import sys
    sys.path.insert(0, HERE)
    import premerge_cache
    for ln, why in (('openat2(AT_FDCWD<%s>, %s, {flags=O_RDONLY, resolve=RESOLVE_IN_ROOT}, 24) = 3'
                     % ("".join("\\x%02x" % b for b in b"/repo"), _hx("/etc/hostname")), "RESOLVE_IN_ROOT"),
                    ('openat2(AT_FDCWD<%s>, %s, {flags=O_RDONLY, resolve=RESOLVE_NO_SYMLINKS}, 24) = 3'
                     % ("".join("\\x%02x" % b for b in b"/repo"), _hx("a")), "RESOLVE_NO_SYMLINKS"),
                    ('execveat(3, %s, [], 0x7ffd /* 0 vars */, AT_EMPTY_PATH) = 0' % _hx(""), "execveat")):
        (tmp_path / "t.100").write_text(ln + "\n")
        tr = premerge_cache.parse(str(tmp_path / "t"), "/repo")
        assert tr.problems and why in tr.problems[0], (ln, tr.problems)


def test_a_job_using_io_uring_is_never_stored(world):
    job = "python3 -c \"import ctypes; ctypes.CDLL(None).syscall(425, 4, ctypes.create_string_buffer(120))\""
    assert world["pre"](job).returncode == 0
    log = glob.glob(os.path.join(world["ok"], "cache-*.log"))
    assert log and "unhandled syscall io_uring_setup" in open(log[0]).read(), open(log[0]).read() if log else ""
    assert not reused(world["pre"](job), job[:12])


def test_the_cpu_model_and_flags_are_part_of_the_key(tmp_path):
    import sys
    sys.path.insert(0, HERE)
    import premerge_cache as pc
    a, b, c = (tmp_path / "a"), (tmp_path / "b"), (tmp_path / "c")
    a.write_text("processor\t: 0\nmodel name\t: X\nflags\t\t: fpu avx2\ncpu MHz\t\t: 2000\n")
    b.write_text("processor\t: 0\nmodel name\t: X\nflags\t\t: fpu avx512f\ncpu MHz\t\t: 2000\n")
    c.write_text("processor\t: 0\nmodel name\t: X\nflags\t\t: fpu avx2\ncpu MHz\t\t: 3100\n")
    assert pc.cpu_id(str(a)) != pc.cpu_id(str(b))                        # other flags: another key
    assert pc.cpu_id(str(a)) == pc.cpu_id(str(c))                        # the clock speed is not part of it
    job = dict(cmd="true", env={}, tree="/t", job="/j", work="/w")
    k1 = pc.key_of(job, "sv")
    real = pc.cpu_id
    try:
        pc.cpu_id = lambda path="/proc/cpuinfo": real(str(b))
        assert pc.key_of(job, "sv") != k1
    finally:
        pc.cpu_id = real
