"""The Lab runs main's code: workers notice new src/ and exit for Docker to restart them (docs/GITHUB.md §3)."""
import json
import subprocess

import pytest

from tradelab.codeversion import CodeWatch, fingerprint, lab_md, write_lab_md
from tradelab.gitsync import GitSettings, config, pull


def sh(cwd, *args):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True).stdout.strip()


@pytest.fixture
def repo(tmp_path, monkeypatch):
    for k, v in {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@x", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@x"}.items():
        monkeypatch.setenv(k, v)
    r = tmp_path / "repo"
    (r / "src").mkdir(parents=True)
    (r / "control").mkdir()
    (r / "src" / "a.py").write_text("x = 1\n")
    (r / "pyproject.toml").write_text("[project]\nname = 'x'\n")
    (r / "control" / "bot.yaml").write_text("git: {publish: true, pull: true}\n")
    sh(tmp_path, "init", "-q", "-b", "main", str(r))
    sh(r, "add", ".")
    sh(r, "commit", "-qm", "init")
    return r


def commit(r, rel, text):
    (r / rel).write_text(text)
    sh(r, "commit", "-qam", f"change {rel}")


def test_a_worker_exits_for_new_src_and_only_alerts_for_new_dependencies(repo, tmp_path):
    data = tmp_path / "data"
    w = CodeWatch(repo, data, "research")
    assert json.loads((data / "lab" / "code" / "research.json").read_text())["commit"] == fingerprint(repo)["commit"][:7]
    assert w.check(force=True) is None
    commit(repo, "control/bot.yaml", "git: {publish: true, pull: true}\n# only config\n")
    assert w.check(force=True) is None                                   # no new code: keep running
    assert w.check() is None                                             # asks git at most every minute
    commit(repo, "src/a.py", "x = 2\n")
    assert w.check(force=True) == "code"
    w2 = CodeWatch(repo, data, "analyzer")
    commit(repo, "pyproject.toml", "[project]\nname = 'x'\ndependencies = ['new']\n")
    assert w2.check(force=True) == "deps"                                # a rebuild, never a restart loop
    assert w2.check(force=True) is None                                  # said once
    commit(repo, "control/bot.yaml", "git: {publish: true, pull: true, reload_code: false}\n")
    assert config(repo)["reload_code"] is False
    assert CodeWatch(repo, None, "x").check(force=True) is None
    assert CodeWatch(tmp_path / "not-a-repo", None, "x").check(force=True) is None


def test_lab_md_shows_what_every_worker_runs_and_changes_only_when_that_does(repo, tmp_path):
    data = tmp_path / "data"
    CodeWatch(repo, data, "lab-sync")
    CodeWatch(repo, data, "research")
    cfg = config(repo)
    text = lab_md(repo, data, cfg)
    head = fingerprint(repo)["commit"][:7]
    assert f"main @ {head} (the last src/ change)" in text and f"lab-sync {head} · research {head} · analyzer not started yet" in text
    assert write_lab_md(repo, data, cfg) and not write_lab_md(repo, data, cfg)     # same content: no write
    commit(repo, "control/bot.yaml", "git: {publish: true, pull: true}\n# a publish or a config change\n")
    assert not write_lab_md(repo, data, cfg)                                       # no new code: no write
    commit(repo, "src/a.py", "x = 3\n")
    assert "research " + head + " (older: restarts by itself)" in lab_md(repo, data, cfg)
    assert "research CPU:** at most **5 of the PC" in text and "the evolver up to 1" in text   # the defaults
    (repo / "control" / "bot.yaml").write_text("git: {publish: true, pull: true}\nbackfill: {workers: 4}\n")
    (repo / "control" / "evolution.yaml").write_text("parallel: {workers: 3}\n")
    assert "(a backfill batch or job up to 4, the evolver up to 3)" in lab_md(repo, data, cfg)
    (repo / "control" / "bot.yaml").write_text("git: {publish: true, pull: true}\nresearch: {cores: 3, lanes: false}\n")
    assert "one step at a time, up to 1 backtests side by side" in lab_md(repo, data, cfg)
    assert write_lab_md(repo, data, cfg, last_error="pull: conflict")
    assert "pull: conflict" in (repo / "results" / "LAB.md").read_text()


def test_pull_says_when_it_brought_code(repo, tmp_path):
    bare, lab = tmp_path / "remote.git", tmp_path / "lab"
    sh(tmp_path, "clone", "-q", "--bare", str(repo), str(bare))
    sh(tmp_path, "clone", "-q", str(bare), str(lab))
    sh(repo, "remote", "add", "origin", str(bare))
    commit(repo, "src/a.py", "x = 4\n")
    sh(repo, "push", "-q", "origin", "main")
    r = pull(lab, GitSettings())
    assert r["changed"] and r["code"]
