"""Tests for tools/gate.py: the hypothesis lines, prediction before result, and closing keywords."""
import os
import subprocess
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gate  # noqa: E402


class Repo:
    def __init__(self, path):
        self.path = str(path)
        self.git("init", "-q", "-b", "main")

    def git(self, *a):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=self.path, check=True,
                              capture_output=True, text=True).stdout.strip()

    def write(self, rel, text):
        p = os.path.join(self.path, rel)
        os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
        open(p, "w").write(text)

    def commit(self, msg, **files):
        for rel, text in files.items():
            self.write(rel.replace("__", "/")[:-3] + ".md", text)
        self.git("add", "-A")
        self.git("commit", "-q", "-m", msg)
        return self.git("rev-parse", "HEAD")


@pytest.fixture
def repo(tmp_path):
    return Repo(tmp_path)


def test_real_repo_passes():
    assert gate.hypothesis_fails(gate.ROOT) == []
    assert gate.order_fails(gate.ROOT) == []


def test_hypothesis_lines(tmp_path):
    lines = ["x"] * 6 + [gate.HYPOTHESIS_LINE, "y"]
    for name in ("CORE.md", "README.md"):
        open(tmp_path / name, "w").write("\n".join(lines))
    assert gate.hypothesis_fails(str(tmp_path)) == []
    open(tmp_path / "README.md", "w").write("\n".join(lines[:6] + [gate.HYPOTHESIS_LINE.replace("minimize", "minimise")]))
    assert gate.hypothesis_fails(str(tmp_path)) == ["hypothesis: README.md:7 differs from CORE.md:7"]
    open(tmp_path / "CORE.md", "w").write("\n".join(["x"] * 7 + lines[6:]))     # the sentence moved to line 8
    assert "hypothesis: CORE.md:7 is not the locked sentence" in gate.hypothesis_fails(str(tmp_path))


def test_prediction_committed_before_the_result_passes(repo):
    repo.commit("lock", t__PREREG_md="predict 3\n")
    repo.commit("run", t__RESULTS_md="HIT\n")
    repo.commit("reword the result", t__RESULTS_md="open miss, reworded\n")   # rewording a result is not a rescore
    assert gate.order_fails(repo.path, old=set()) == []


def test_prediction_and_result_in_one_commit_fail(repo):
    repo.commit("lock and run", t__PREREG_md="predict 3\n", t__RESULTS_md="HIT\n")
    assert len(gate.order_fails(repo.path, old=set())) == 1


def test_a_prediction_changed_after_the_result_fails(repo):
    repo.commit("lock", t__PREREG_md="predict 3\n")
    repo.commit("run", t__RESULTS_md="HIT\n")
    repo.commit("amend", t__PREREG_md="predict 4\n")
    f = gate.order_fails(repo.path, old=set())
    assert len(f) == 1 and "t/PREREG.md was changed" in f[0]


def test_a_new_prediction_in_a_scored_folder_fails(repo):
    repo.commit("lock", t__PREREG_md="predict 3\n")
    repo.commit("run", t__RESULTS_md="HIT\n")
    repo.commit("second lock", t__PREREG_2_md="predict 5\n")
    assert len(gate.order_fails(repo.path, old=set())) == 1


def test_a_prediction_deleted_after_the_result_fails(repo):
    repo.commit("lock", t__PREREG_md="predict 3\n", t__PREREG_B_md="b\n")
    repo.commit("run", t__RESULTS_md="HIT\n")
    repo.git("rm", "-q", "t/PREREG_B.md")
    repo.git("commit", "-q", "-m", "drop")
    f = gate.order_fails(repo.path, old=set())
    assert len(f) == 1 and "deleted" in f[0]


def test_a_folder_move_is_not_a_change(repo):
    repo.commit("lock", t__PREREG_md="predict 3\n")
    repo.commit("run", t__RESULTS_md="HIT\n")
    repo.git("mv", "t", "u")
    repo.git("commit", "-q", "-m", "move")
    assert gate.order_fails(repo.path, old=set()) == []


def test_a_folder_with_no_prediction_is_not_judged(repo):
    repo.commit("notes", n__RESULTS_md="HIT\n")
    assert gate.order_fails(repo.path, old=set()) == []


def test_an_old_folder_is_judged_against_adoption_and_cannot_be_added_later(repo):
    repo.commit("lock and run", t__PREREG_md="predict 3\n", t__RESULTS_md="HIT\n")
    adopted = repo.commit("unrelated", x_md="x\n")
    assert gate.order_fails(repo.path, old={"t"}, adopted=adopted) == []
    repo.commit("amend after adoption", t__PREREG_md="predict 4\n")
    assert len(gate.order_fails(repo.path, old={"t"}, adopted=adopted)) == 1
    repo.commit("new test after adoption", v__PREREG_md="p\n", v__RESULTS_md="HIT\n")
    assert any("v/PREREG.md" in f for f in gate.order_fails(repo.path, old={"t", "v"}, adopted=adopted))


@pytest.mark.parametrize("text,n", [
    ("fix #12 state", 1), ("Closes Chad-Mitchell/theory-of-adaptive-organization#12", 1),
    ("resolved https://github.com/a/b/pull/12", 1), ("see #12", 0), ("`fix #12`", 0), ("> fix #12", 0),
    ("fix #12\ncloses-ok: #12 it is done", 0), ("fixes #7", 0),
])
def test_closing_keywords(text, n):
    assert len(gate.closing_refs(text, self_number=7)) == n


def test_closing_keywords_in_commits_and_body(repo, tmp_path):
    base = repo.commit("base", a_md="a\n")
    repo.commit("STATUS: fix #253 state", a_md="b\n")
    body = tmp_path / "body.md"
    body.write_text("resolves #9")
    f = gate.closing_fails(repo.path, "%s..HEAD" % base, 7, str(body))
    assert len(f) == 2 and "#253" in f[0] and "PR body" in f[1]


def test_results_added_inside_a_merge_commit_then_prereg_amended_fails(repo):
    repo.commit("lock", t__PREREG_md="predict 3\n")
    repo.git("checkout", "-q", "-b", "side")
    repo.commit("side", s_md="s\n")
    repo.git("checkout", "-q", "main")
    repo.commit("main", m_md="m\n")
    repo.git("merge", "-q", "--no-ff", "--no-commit", "side")
    repo.write("t/RESULTS.md", "HIT\n")
    repo.git("add", "-A")
    repo.git("commit", "-q", "-m", "merge side")
    repo.commit("amend", t__PREREG_md="predict 4\n")
    f = gate.order_fails(repo.path, old=set())
    assert f and "t/PREREG.md was changed" in f[0]


def test_prereg_edited_inside_a_merge_commit_after_results_fails(repo):
    repo.commit("lock", t__PREREG_md="predict 3\n")
    repo.commit("run", t__RESULTS_md="HIT\n")
    repo.git("checkout", "-q", "-b", "side")
    repo.commit("side", s_md="s\n")
    repo.git("checkout", "-q", "main")
    repo.commit("main", m_md="m\n")
    repo.git("merge", "-q", "--no-ff", "--no-commit", "side")
    repo.write("t/PREREG.md", "predict 4\n")
    repo.git("add", "-A")
    repo.git("commit", "-q", "-m", "merge side")
    f = gate.order_fails(repo.path, old=set())
    assert f and "t/PREREG.md was changed" in f[0]


def test_prereg_deleted_inside_a_merge_commit_fails(repo):
    repo.commit("lock", t__PREREG_md="predict 3\n")
    repo.commit("run", t__RESULTS_md="HIT\n")
    repo.git("checkout", "-q", "-b", "side")
    repo.commit("side", s_md="s\n")
    repo.git("checkout", "-q", "main")
    repo.commit("main", m_md="m\n")
    repo.git("merge", "-q", "--no-ff", "--no-commit", "side")
    repo.git("rm", "-q", "t/PREREG.md")
    repo.git("add", "-A")
    repo.git("commit", "-q", "-m", "merge side")
    f = gate.order_fails(repo.path, old=set())
    assert f and "deleted" in f[0]


def test_old_order_equals_the_strict_set_at_adoption():
    """OLD_ORDER is exactly the folders that fail the strict rule at GATE_ADOPTED (b73db4cd)."""
    import shutil
    import tempfile
    wt = tempfile.mkdtemp(prefix="gtao-oldorder-")
    try:
        subprocess.run(["git", "-C", gate.ROOT, "worktree", "add", "--detach", "-q", wt, gate.GATE_ADOPTED],
                       check=True, capture_output=True, text=True)
        fails = gate.order_fails(wt, old=set())
        folders = set()
        for line in fails:
            if " was changed" in line:
                path = line.split("order: ", 1)[1].split(" was changed", 1)[0]
                folders.add(os.path.dirname(path))
            elif " was deleted" in line:
                folders.add(line.split(" in ", 1)[1].split(" was deleted", 1)[0])
        assert folders == gate.OLD_ORDER, "strict set at GATE_ADOPTED differs: extra=%s missing=%s" % (
            sorted(folders - gate.OLD_ORDER), sorted(gate.OLD_ORDER - folders))
    finally:
        subprocess.run(["git", "-C", gate.ROOT, "worktree", "remove", "--force", wt],
                       capture_output=True, text=True)
        shutil.rmtree(wt, ignore_errors=True)
