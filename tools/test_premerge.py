"""Tests for tools/premerge.sh and tools/merge.sh with a local repository and a stand-in for gh (no network)."""
import os
import shutil
import signal
import stat
import subprocess
import tempfile
import time

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
PRE, MERGE = os.path.join(HERE, "premerge.sh"), os.path.join(HERE, "merge.sh")


def run(cmd, env):
    return subprocess.run(cmd, env=env, capture_output=True, text=True)


@pytest.fixture
def world():
    d = tempfile.mkdtemp()
    repo = os.path.join(d, "repo")
    os.makedirs(repo)
    g = lambda *a: subprocess.run(["git", *a], cwd=repo, check=True, capture_output=True, text=True).stdout.strip()
    g("init", "-q", "-b", "main")
    open(os.path.join(repo, "a.txt"), "w").write("a\n")
    g("add", "a.txt")
    g("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "a")
    sha = g("rev-parse", "HEAD")
    log = os.path.join(d, "gh.log")
    gh = os.path.join(d, "gh")
    # stand-in gh: `pr view` prints the head in d/head (or a body); `pr merge` and `api` are logged.
    open(gh, "w").write("""#!/usr/bin/env bash
echo "$*" >> %s
case "$1 $2" in
  "pr view") if [[ "$*" == *body* ]]; then echo body; elif [[ "$*" == *headRefName* ]]; then echo main; else cat %s/head; fi;;
  "pr merge") exit 0;;
  "api "*) echo "$HEAD_MAIN";;
esac
""" % (log, d))
    os.chmod(gh, os.stat(gh).st_mode | stat.S_IEXEC)
    open(os.path.join(d, "head"), "w").write(sha + "\n")
    env = dict(os.environ, GTAO_REPO_URL=repo, GTAO_PREMERGE_DIR=os.path.join(d, "ok"), GTAO_GH=gh,
               GTAO_PREMERGE_CHECKS="true\ntest -f a.txt", HEAD_MAIN=sha)
    yield dict(d=d, sha=sha, env=env, log=log)
    shutil.rmtree(d)


def test_pass_writes_ok_for_the_exact_sha_and_removes_the_clone(world):
    before = set(os.listdir("/tmp"))
    r = run([PRE, "7"], world["env"])
    assert r.returncode == 0, r.stdout + r.stderr
    assert os.path.isfile(os.path.join(world["d"], "ok", world["sha"] + ".ok"))
    assert os.listdir(os.path.join(world["d"], "ok", "runs")) == []          # its own clone is gone
    assert not [x for x in set(os.listdir("/tmp")) - before if x.startswith("gtao-premerge")]  # nothing in /tmp


@pytest.mark.parametrize("checks", ["true\nfalse", "echo 'RESULT: PARTIAL'"])
def test_a_fail_or_partial_writes_nothing(world, checks):
    r = run([PRE, "7"], dict(world["env"], GTAO_PREMERGE_CHECKS=checks))
    assert r.returncode == 1 and "RESULT: FAIL" in r.stdout
    assert not [x for x in os.listdir(os.path.join(world["d"], "ok")) if x.endswith(".ok")]


def test_merge_refuses_without_a_pass(world):
    r = run([MERGE, "7"], world["env"])
    assert r.returncode == 1 and "REFUSED" in r.stdout
    assert "pr merge" not in open(world["log"]).read()


def test_merge_refuses_when_the_head_moved_after_the_pass(world):
    assert run([PRE, "7"], world["env"]).returncode == 0
    open(os.path.join(world["d"], "head"), "w").write("f" * 40 + "\n")
    r = run([MERGE, "7"], world["env"])
    assert r.returncode == 1 and "REFUSED" in r.stdout
    assert "pr merge" not in open(world["log"]).read()


def test_merge_uses_a_merge_commit_at_the_checked_head_then_rechecks_main(world):
    assert run([PRE, "7"], world["env"]).returncode == 0
    r = run([MERGE, "7"], world["env"])
    assert r.returncode == 0, r.stdout + r.stderr
    log = open(world["log"]).read()
    assert "pr merge 7 -R Chad-Mitchell/theory-of-adaptive-organization --merge --match-head-commit %s" % world["sha"] in log
    assert "--squash" not in log and "--rebase" not in log
    assert "premerge: RESULT: PASS" in r.stdout
    recheck = r.stdout.split("re-checking it", 1)[1]
    assert "(0 reused, 2 run;" in recheck, recheck                  # the new main is checked with every job run


def test_runs_outside_a_clone(world):
    r = subprocess.run([PRE, "7"], env=world["env"], capture_output=True, text=True, cwd="/")
    assert r.returncode == 0, r.stdout + r.stderr
    assert " -R Chad-Mitchell/theory-of-adaptive-organization" in open(world["log"]).read()


def test_the_list_comes_from_the_commit_being_checked(world):
    d = world["d"]
    repo = os.path.join(d, "repo")
    g = lambda *a: subprocess.run(["git", *a], cwd=repo, check=True, capture_output=True, text=True).stdout.strip()
    os.makedirs(os.path.join(repo, "tools"))
    open(os.path.join(repo, "tools", "premerge_checks.txt"), "w").write("# list\ntest -f a.txt\nfalse $PRARGS\n")
    g("add", ".")
    g("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "list")
    open(os.path.join(d, "head"), "w").write(g("rev-parse", "HEAD") + "\n")
    env = {k: v for k, v in world["env"].items() if k != "GTAO_PREMERGE_CHECKS"}
    r = run([PRE, "7"], env)
    assert r.returncode == 1, r.stdout
    assert "test -f a.txt" in r.stdout and "PASS" in r.stdout
    assert "false --pr 7 --body-file" in r.stdout


def test_scripts_never_rebase_squash_or_force():
    for p in (PRE, MERGE):
        t = open(p).read()
        assert "--force" not in t and "--squash" not in t and "--rebase" not in t and "git rebase" not in t


def test_merge_refuses_a_cut_ok_file(world):
    assert run([PRE, "7"], world["env"]).returncode == 0
    ok = os.path.join(world["d"], "ok", world["sha"] + ".ok")
    assert run([MERGE, "7"], world["env"]).returncode == 0    # the whole file is accepted
    lines = open(ok).read().splitlines()
    for cut in (lines[:4], lines[:5]):                        # header only, or one check of two
        open(ok, "w").write("\n".join(cut) + "\n")
        r = run([MERGE, "7"], world["env"])
        assert r.returncode == 1 and "not a complete premerge pass" in r.stdout
    open(ok, "w").write("")
    assert run([MERGE, "7"], world["env"]).returncode == 1


def test_jobs_run_side_by_side_and_each_failure_is_reported(world):
    import time
    checks = "\n".join(["sleep 2"] * 4 + ["false"])
    t = time.time()
    r = run([PRE, "7"], dict(world["env"], GTAO_PREMERGE_CHECKS=checks, GTAO_JOBS="4"))
    assert r.returncode == 1 and "false" in r.stdout and "4 of 5 jobs passed" in r.stdout
    assert time.time() - t < 7                                    # four 2 s jobs at once, not 8 s in a row


def test_two_runs_at_once_both_pass_and_a_dead_runs_folder_is_removed(world):
    runs = os.path.join(world["d"], "ok", "runs")
    os.makedirs(os.path.join(runs, "999999999"))                  # a run whose process is gone
    env = dict(world["env"], GTAO_PREMERGE_CHECKS="sleep 1\ntest -f a.txt")
    a = subprocess.Popen([PRE, "7"], env=env, stdout=subprocess.PIPE, text=True)
    b = subprocess.Popen([PRE, "8"], env=env, stdout=subprocess.PIPE, text=True)
    assert a.wait(timeout=60) == 0 and b.wait(timeout=60) == 0
    assert os.listdir(runs) == []


def test_the_script_has_no_lock_and_never_touches_tmp():
    t = "\n".join(l for l in open(PRE).read().split("\n") if not l.lstrip().startswith("#"))
    assert "flock" not in t and "/tmp" not in t.replace("/tmp/gtao-lean", "")


def _default_stop_signals():
    # A shell started with SIGINT ignored cannot trap it (POSIX). Pytest inherits
    # that mask when this file runs as a premerge job of a premerge that itself
    # started with SIGINT ignored; set -m does not un-ignore. Reset so an
    # explicit kill -INT can exercise the INT trap (ORPHAN-INT-IGN-1).
    signal.signal(signal.SIGINT, signal.SIG_DFL)
    signal.signal(signal.SIGQUIT, signal.SIG_DFL)


def test_stopping_the_parent_leaves_no_orphan_jobs(world):
    """TERM (and INT) on the parent must stop every job process group and remove the run folder."""
    env = dict(world["env"], GTAO_PREMERGE_CHECKS="sleep 120")
    for sig, label in ((signal.SIGTERM, "TERM"), (signal.SIGINT, "INT")):
        log = os.path.join(world["d"], "orphan-%s.out" % label)
        with open(log, "w") as fh:
            p = subprocess.Popen([PRE, "7"], env=env, stdout=fh, stderr=subprocess.STDOUT,
                                 start_new_session=True, preexec_fn=_default_stop_signals)
        kids = []
        try:
            for _ in range(100):
                out = open(log).read()
                if "on a fresh clone" in out:
                    break
                if p.poll() is not None:
                    raise AssertionError("%s: premerge exited early: %s" % (label, out))
                time.sleep(0.1)
            else:
                raise AssertionError("%s: premerge never reached the check: %s" % (label, open(log).read()))
            time.sleep(0.3)

            def tree(pid):
                r = subprocess.run(["pgrep", "-P", str(pid)], capture_output=True, text=True)
                for c in r.stdout.split():
                    kids.append(int(c))
                    tree(int(c))
            tree(p.pid)
            os.kill(p.pid, sig)
            p.wait(timeout=15)
            time.sleep(0.4)
            alive = []
            for c in kids:
                try:
                    os.kill(c, 0)
                except ProcessLookupError:
                    continue
                else:
                    alive.append(c)
            assert alive == [], "%s left orphan pids %s (log: %s)" % (label, alive, open(log).read()[-400:])
            runs = os.path.join(world["d"], "ok", "runs")
            if os.path.isdir(runs):
                assert os.listdir(runs) == [], "%s left run folders %s" % (label, os.listdir(runs))
        finally:
            if p.poll() is None:
                p.kill()
                p.wait()
            for c in kids:
                try:
                    os.kill(c, signal.SIGKILL)
                except ProcessLookupError:
                    pass


def _push(world):
    """A new commit on the remote branch; returns its sha. The stand-in gh still reports the old head."""
    repo = os.path.join(world["d"], "repo")
    g = lambda *a: subprocess.run(["git", *a], cwd=repo, check=True, capture_output=True, text=True).stdout.strip()
    open(os.path.join(repo, "a.txt"), "a").write("more\n")
    g("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qam", "push")
    return g("rev-parse", "HEAD")


def test_a_stale_head_from_github_is_refused_not_checked(world):
    new = _push(world)                                    # GitHub's API still says the old head
    r = run([PRE, "7"], dict(world["env"], GTAO_HEAD_WAIT="3"))
    assert r.returncode == 2 and "Stale head" in r.stdout and new in r.stdout, r.stdout
    assert "on a fresh clone" not in r.stdout and not os.path.isdir(os.path.join(world["d"], "ok", world["sha"] + ".ok"))
    assert not [f for f in os.listdir(os.path.join(world["d"], "ok")) if f.endswith(".ok")]


def test_the_check_waits_for_github_to_catch_up_then_checks_the_new_head(world):
    new = _push(world)
    p = subprocess.Popen([PRE, "7", "--expect", new], env=dict(world["env"], GTAO_HEAD_WAIT="60"),
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    time.sleep(3)
    open(os.path.join(world["d"], "head"), "w").write(new + "\n")   # the API catches up
    out = p.communicate(timeout=60)[0]
    assert p.returncode == 0 and "waiting for #7's head" in out and "PASS at %s" % new in out, out


def test_expect_refuses_a_head_that_is_not_the_pushed_sha(world):
    r = run([PRE, "7", "--expect", "f" * 40], dict(world["env"], GTAO_HEAD_WAIT="2"))
    assert r.returncode == 2 and "Stale head" in r.stdout and "expected " + "f" * 40 in r.stdout, r.stdout
