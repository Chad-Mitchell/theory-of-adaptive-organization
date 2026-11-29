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
