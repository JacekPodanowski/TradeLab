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
    assert "research CPU:** at most **6 of the PC" in text and "6 workers under one scheduler" in text   # the default
    (repo / "control" / "bot.yaml").write_text("git: {publish: true, pull: true}\nresearch: {cores: 3}\n")
    assert "at most **3 of the PC" in lab_md(repo, data, cfg) and "cores 1-3 serve their lanes first" in lab_md(repo, data, cfg)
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


def test_the_dashboard_shuts_down_cleanly_when_new_code_lands():
    from tradelab.codeversion import stop_on_new_code

    class Server:
        should_exit = False

    class Watch:
        n = 0

        def check(self):
            self.n += 1
            return "code" if self.n == 3 else None
    s, w = Server(), Watch()
    stop_on_new_code(s, w, poll_s=0)
    assert s.should_exit and w.n == 3                  # uvicorn exits, Docker starts it on the new code
    s2 = Server()
    s2.should_exit = True
    stop_on_new_code(s2, Watch(), poll_s=0)            # a server already stopping: the watcher just ends


def test_lab_md_says_how_much_research_work_waits(tmp_path):
    import json as _json
    from tradelab.codeversion import queue_line
    assert queue_line(tmp_path).startswith("unknown")
    (tmp_path / "research").mkdir()
    for eta, tasks, want in ((0, 0, "empty"), (1800, 4, "under 1 hour"), (4 * 3600, 35, "3-6 hours"),
                             (13 * 3600, 210, "12-24 hours"), (30 * 3600, 400, "more than a day")):
        (tmp_path / "research" / "status.json").write_text(_json.dumps({"left": {"eta_s": eta, "tasks": tasks}}))
        assert want in queue_line(tmp_path)
    (tmp_path / "research" / "status.json").write_text(_json.dumps(                # the PC helper (T-88)
        {"left": {"eta_s": 7200, "tasks": 9, "eta_vps_s": 4 * 3600, "eta_pc_s": 1800}}))
    assert queue_line(tmp_path) == "all done: about under 1 hour with the PC, 3-6 hours VPS only (at the measured speed)"


def test_a_worker_on_the_pinned_known_good_code_records_it_and_never_exits_for_new_code(repo, tmp_path, monkeypatch):
    data = tmp_path / "data"
    monkeypatch.setenv("TRADELAB_CODE_PIN", "abcdef0123456789")                # the entrypoint's, while main crash-loops
    w = CodeWatch(repo, data, "research")
    assert json.loads((data / "lab" / "code" / "research.json").read_text())["commit"] == "abcdef0"
    assert json.loads((data / "lab" / "code" / "research.json").read_text())["pinned"] is True
    commit(repo, "src/a.py", "x = 2\n")
    assert w.check(force=True) is None                                         # the watchdog restarts it on main
    assert "pinned" in lab_md(repo, data, config(repo))
