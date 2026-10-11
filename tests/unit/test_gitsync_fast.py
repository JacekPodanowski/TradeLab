"""The minute loop (gitsync.fast, T-109): control/ and results/ changes come in at once, code waits for the normal
pull, and an ops answer goes up at once (aside while code waits). A local bare repository, no network."""
import subprocess
from datetime import datetime, timedelta, timezone

import pytest

from tradelab.gitsync import GitLink, GitSettings, fast

UTC = timezone.utc


def sh(cwd, *args):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True).stdout.strip()


@pytest.fixture
def repos(tmp_path, monkeypatch):
    for k, v in {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@x", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@x"}.items():
        monkeypatch.setenv(k, v)
    bare = tmp_path / "remote.git"
    sh(tmp_path, "init", "--bare", "-b", "main", str(bare))
    lab, other = tmp_path / "lab", tmp_path / "other"
    for d in (lab, other):
        sh(tmp_path, "clone", "-q", str(bare), str(d))
        sh(d, "checkout", "-q", "-B", "main")
    (lab / "src").mkdir()
    (lab / "src" / "app.py").write_text("v1")
    (lab / "control").mkdir()
    (lab / "control" / "bot.yaml").write_text("git: {publish: true, pull: true, publish_paths: [results]}\n")
    sh(lab, "add", ".")
    sh(lab, "commit", "-q", "-m", "init")
    sh(lab, "push", "-q", "origin", "main")
    sh(other, "pull", "-q", "origin", "main")
    return lab, other, bare


def push_from(other, rel, text, msg):
    p = other / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    sh(other, "add", rel)
    sh(other, "commit", "-qm", msg)
    sh(other, "push", "-q", "origin", "main")


def answer(lab, oid, text="answer"):
    p = lab / "results" / "ops" / f"{oid}.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)


def test_an_ops_file_comes_in_at_once(repos):
    lab, other, bare = repos
    push_from(other, "control/ops/stats-1.yaml", "kind: stats\n", "ops: ask stats")
    r = fast(lab, GitSettings(), ["results"])
    assert r["pulled"] and (lab / "control" / "ops" / "stats-1.yaml").exists()


def test_new_code_waits_for_the_normal_pull(repos):
    lab, other, bare = repos
    push_from(other, "src/app.py", "v2", "code")
    push_from(other, "control/ops/stats-1.yaml", "kind: stats\n", "ops: ask stats")
    r = fast(lab, GitSettings(), ["results"])
    assert not r["pulled"] and "src/app.py" in r["held"]
    assert (lab / "src" / "app.py").read_text() == "v1" and not (lab / "control" / "ops").exists()


def test_an_answer_is_published_at_once(repos):
    lab, other, bare = repos
    answer(lab, "stats-1")
    (lab / "results" / "BRIEF.md").write_text("waits for the 15-minute publish")
    r = fast(lab, GitSettings(), ["results"])
    assert r["published"] == ["stats-1"]
    assert sh(bare, "log", "-1", "--format=%s", "main") == "lab: ops stats-1"
    remote = sh(bare, "ls-tree", "-r", "--name-only", "main").split()
    assert "results/ops/stats-1.md" in remote and "results/BRIEF.md" not in remote
    assert fast(lab, GitSettings(), ["results"])["published"] == []                 # nothing new: no commit


def test_while_code_waits_the_answer_goes_up_aside(repos):
    lab, other, bare = repos
    push_from(other, "src/app.py", "v2", "code")
    answer(lab, "stats-1")
    r = fast(lab, GitSettings(), ["results"])
    assert r["published"] == ["stats-1"] and r["aside"] == 1
    assert sh(bare, "show", "main:results/ops/stats-1.md") == "answer"
    assert sh(bare, "show", "main:src/app.py") == "v2"                             # on top of main's code
    assert (lab / "src" / "app.py").read_text() == "v1"                           # the Lab's checkout untouched


def test_the_worker_runs_it_every_minute_on_the_vps_only(repos):
    lab, other, bare = repos
    link = GitLink(lab, env={"LAB_MODE": "vps"})
    t0 = datetime(2026, 10, 11, 12, tzinfo=UTC)
    link.tick(t0)                                                                  # the first pull and publish
    answer(lab, "stats-1")
    done = link.tick(t0 + timedelta(seconds=60))
    assert done["git:fast"]["published"] == ["stats-1"]
    answer(lab, "stats-2")
    assert "git:fast" not in link.tick(t0 + timedelta(seconds=80))                 # not again within the minute
    assert link.tick(t0 + timedelta(seconds=125))["git:fast"]["published"] == ["stats-2"]
    pc = GitLink(other, env={"LAB_MODE": "local"})
    answer(other, "stats-3")
    assert "git:fast" not in pc.tick(t0)                                           # the PC never publishes
