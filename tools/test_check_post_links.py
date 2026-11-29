"""Tests for tools/check_post_links.py: live pages carry no post URL or post id."""
import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_post_links as cpl  # noqa: E402


def _tree(files):
    d = tempfile.mkdtemp()
    for rel, text in files.items():
        p = os.path.join(d, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(text)
    return d


def _fails(files):
    d = _tree(files)
    try:
        return cpl.check(d)[0]
    finally:
        shutil.rmtree(d)


def test_the_repo_passes():
    fails, n = cpl.check(cpl.ROOT)
    assert fails == [] and n > 0


def test_a_planted_post_url_on_a_live_page_fails():
    out = _fails({"theory/a.md": "See https://x.com/torusflow/status/2127035714344829187 for the rule.\n"})
    assert len(out) == 1 and out[0].startswith("theory/a.md:1: https://x.com/torusflow/status/")


def test_a_post_url_inside_an_html_comment_fails():
    out = _fails({"CORE.md": "x\n<!-- public-formula: https://twitter.com/i/status/2127035714344829187 -->\n"})
    assert len(out) == 1 and out[0].startswith("CORE.md:2:")


def test_i_status_and_mirror_urls_fail():
    out = _fails({"measurement/m.md": "https://x.com/i/status/123 and nitter.net/u/status/456\n"})
    assert len(out) == 2


def test_a_bare_post_id_fails():
    out = _fails({"formal/lean/README.md": "The reply 2126491271719969274 says so.\n"})
    assert len(out) == 1 and "post id 2126491271719969274" in out[0]


def test_a_profile_url_passes():
    assert _fails({"README.md": "*Chad Mitchell ([@torusflow](https://x.com/torusflow)).*\n",
                   "THEORY.md": "https://twitter.com/torusflow\n"}) == []


def test_floats_dois_hashes_and_short_numbers_pass():
    text = ("p = 0.12345678901234567890; doi 10.1000/12345678901234567; sha 82a803dd5fc266c8778dfb80f35cbd1fe7c294d6;\n"
            "seed 1234567890123456 (16 digits); count 12345678901234567890 (20 digits); v1.12345678901234567\n")
    assert _fails({"theory/b.md": text}) == []


def test_dated_history_is_not_scanned():
    url = "https://x.com/torusflow/status/2126477659165032939\n"
    assert _fails({"records/notes/n.md": url, "process/FAILURES.md": url, "tools/x.py": url}) == []
    assert len(_fails({"process/PROCESS.md": url})) == 1


def test_main_exits_one_on_a_planted_url_and_zero_when_clean(capsys):
    d = _tree({"theory/a.md": "https://x.com/u/status/2125280929967190380\n"})
    try:
        assert cpl.main([d]) == 1
        open(os.path.join(d, "theory", "a.md"), "w").write("Stated directly.\n")
        assert cpl.main([d]) == 0
    finally:
        shutil.rmtree(d)
    assert "RESULT: PASS" in capsys.readouterr().out


def test_a_host_that_merely_ends_in_x_com_passes():
    assert _fails({"theory/c.md": "https://www.dropbox.com/s/abc/status/123 and box.com/a/status/9\n"}) == []


def test_fixupx_and_xcancel_fail():
    out = _fails({"theory/d.md": "https://fixupx.com/u/status/1 and https://xcancel.com/u/status/2\n"})
    assert len(out) == 2


def test_any_nitter_instance_fails():
    out = _fails({"theory/e.md": "https://nitter.poast.org/u/status/3 and nitter.privacydev.net/u/status/4\n"})
    assert len(out) == 2


def test_a_t_co_short_link_fails_and_a_host_ending_in_t_co_passes():
    assert len(_fails({"theory/f.md": "see https://t.co/AbC123xyz\n"})) == 1
    assert _fails({"theory/g.md": "https://www.ercot.com/gridinfo and microsoft.com/x\n"}) == []


def test_logs_check_output_scripts_and_diffs_are_scanned():
    url = "https://x.com/u/status/2125280929967190380\n"
    for name in ("theory/k/run.sh", "theory/k/run.log", "theory/k/run.stdout", "theory/k/a.diff"):
        assert len(_fails({name: url})) == 1, name
