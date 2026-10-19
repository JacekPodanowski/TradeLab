"""The Lab <-> GitHub link against a local bare repository (no network, no GitHub)."""
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from tradelab.gitsync import GitError, GitLink, GitSettings, _env, _mask_url, follow, publish, pull, status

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
    (lab / "README.md").write_text("x")
    (lab / "control").mkdir()
    (lab / "control" / "bot.yaml").write_text("git: {publish: true, pull: true}\n")
    sh(lab, "add", ".")
    sh(lab, "commit", "-q", "-m", "init")
    sh(lab, "push", "-q", "origin", "main")
    sh(other, "pull", "-q", "origin", "main")
    return lab, other, bare


def test_publish_commits_only_results_and_pushes(repos):
    lab, other, bare = repos
    s = GitSettings("origin", "main", "")
    (lab / "results").mkdir()
    (lab / "results" / "BRIEF.md").write_text("brief")
    (lab / "notes.txt").write_text("private work in progress")
    r = publish(lab, "results: test", ["results"], s)
    assert r["committed"] and r["files"] == 1 and r["pushed"]
    assert sh(bare, "log", "-1", "--format=%s", "main") == "results: test"
    assert "notes.txt" not in sh(bare, "ls-tree", "-r", "--name-only", "main")      # only results/ went up
    assert publish(lab, None, ["results"], s)["committed"] is None                    # nothing changed -> no commit


def test_pull_fast_forwards_and_replays_our_commits_but_never_resolves_a_conflict(repos):
    lab, other, bare = repos
    s = GitSettings()
    (other / "control" / "bot.yaml").write_text("git: {publish: true, pull: true}\n# from the AI\n")
    sh(other, "commit", "-qam", "control: AI change")
    sh(other, "push", "-q", "origin", "main")
    r = pull(lab, s)
    assert r["changed"] and not r["code"] and "from the AI" in (lab / "control" / "bot.yaml").read_text()
    # main moved on and the Lab has an unpushed commit: replayed on top (a rebase), never a merge commit
    (other / "README.md").write_text("theirs")
    sh(other, "commit", "-qam", "theirs")
    sh(other, "push", "-q", "origin", "main")
    (lab / "results").mkdir()
    (lab / "results" / "x.md").write_text("ours")
    sh(lab, "add", ".")
    sh(lab, "commit", "-qm", "ours")
    assert pull(lab, s)["changed"]
    assert (lab / "README.md").read_text() == "theirs" and (lab / "results" / "x.md").read_text() == "ours"
    assert sh(lab, "log", "--format=%s", "-3").splitlines() == ["ours", "theirs", "control: AI change"]
    # both changed the same lines: nothing changes, an error to fix by hand
    sh(lab, "push", "-q", "origin", "main")
    sh(other, "pull", "-q", "origin", "main")
    (other / "README.md").write_text("theirs again")
    sh(other, "commit", "-qam", "theirs again")
    sh(other, "push", "-q", "origin", "main")
    (lab / "README.md").write_text("ours again")
    sh(lab, "commit", "-qam", "ours again")
    head = sh(lab, "rev-parse", "HEAD")
    with pytest.raises(GitError, match="conflict"):
        pull(lab, s)
    assert (lab / "README.md").read_text() == "ours again" and sh(lab, "rev-parse", "HEAD") == head
    assert sh(lab, "status", "--porcelain") == ""                                   # no rebase left half-done


def test_local_changes_main_touches_are_committed_when_the_labs_else_refused(repos):
    lab, other, bare = repos
    s = GitSettings()
    (lab / "formations").mkdir()
    (lab / "formations" / "f.yaml").write_text("".join(f"line {i}\n" for i in range(10)))
    sh(lab, "add", ".")
    sh(lab, "commit", "-qm", "formation")
    sh(lab, "push", "-q", "origin", "main")
    sh(other, "pull", "-q", "origin", "main")
    (other / "formations" / "f.yaml").write_text("the Executor's note\n" + "".join(f"line {i}\n" for i in range(1, 10)))
    sh(other, "commit", "-qam", "Executor: note")
    sh(other, "push", "-q", "origin", "main")
    # the Formationer wrote its verdict at the end, not committed yet; an unrelated file is dirty too
    (lab / "formations" / "f.yaml").write_text("".join(f"line {i}\n" for i in range(10)) + "results: [pass]\n")
    (lab / "notes.txt").write_text("the owner's work in progress")
    (lab / "results").mkdir()
    (lab / "results" / "DRAFT - a name with spaces.md").write_text("x")             # names with spaces work
    r = pull(lab, s, ["results", "formations"])
    assert r["changed"]
    text = (lab / "formations" / "f.yaml").read_text()
    assert text.startswith("the Executor's note") and text.endswith("results: [pass]\n")      # both kept
    assert (lab / "notes.txt").read_text() == "the owner's work in progress"                 # untouched, uncommitted
    assert "notes.txt" not in sh(lab, "ls-tree", "-r", "--name-only", "HEAD")
    # a local change outside the Lab's paths that main also changed: refused, nothing touched
    (other / "README.md").write_text("theirs")
    sh(other, "commit", "-qam", "theirs")
    sh(other, "push", "-q", "origin", "main")
    (lab / "README.md").write_text("owner's edit")
    with pytest.raises(GitError, match="README.md"):
        pull(lab, s, ["results", "formations"])
    assert (lab / "README.md").read_text() == "owner's edit"


def test_publish_brings_main_in_first_and_never_publishes_the_inbox(repos):
    lab, other, bare = repos
    s = GitSettings()
    (other / "control" / "bot.yaml").write_text("git: {publish: true, pull: true}\n# AI\n")
    sh(other, "commit", "-qam", "control: AI change")
    sh(other, "push", "-q", "origin", "main")
    for rel in ("results/BRIEF.md", "strategies/fam/v2.tsf.yaml", "strategies/_inbox/theirs.tsf.yaml",
                "formations/f.yaml", "control/portfolio.yaml"):
        (lab / rel).parent.mkdir(parents=True, exist_ok=True)
        (lab / rel).write_text(rel)
    r = publish(lab, None, None, s)                                  # the default paths: what the Lab writes
    assert r["pushed"] and r["files"] == 4
    up = sh(bare, "ls-tree", "-r", "--name-only", "main").split()
    assert {"results/BRIEF.md", "strategies/fam/v2.tsf.yaml", "formations/f.yaml", "control/portfolio.yaml"} <= set(up)
    assert "strategies/_inbox/theirs.tsf.yaml" not in up                            # waits for the owner's review
    assert sh(bare, "log", "-1", "--format=%s", "main").startswith("lab: ")
    assert sh(bare, "log", "-2", "--format=%s", "main").splitlines()[1] == "control: AI change"   # rebased, no merge


def test_another_checked_out_branch_is_never_published_or_pulled(repos):
    lab, other, bare = repos
    s = GitSettings("origin", "main", "")
    sh(lab, "checkout", "-q", "-b", "feature")
    (lab / "README.md").write_text("unfinished work")
    sh(lab, "commit", "-qam", "wip")
    (lab / "results").mkdir()
    (lab / "results" / "BRIEF.md").write_text("brief")
    with pytest.raises(GitError, match="feature"):
        publish(lab, "results: test", ["results"], s)
    with pytest.raises(GitError, match="feature"):
        pull(lab, s)
    assert sh(bare, "log", "-1", "--format=%s", "main") == "init"                  # main untouched
    assert "BRIEF.md" not in sh(lab, "ls-tree", "-r", "--name-only", "HEAD")        # nothing committed on the branch


def test_the_token_goes_only_into_an_environment_header(monkeypatch):
    monkeypatch.delenv("GIT_CONFIG_COUNT", raising=False)
    env = _env(GitSettings("origin", "main", "ghp_secret123"))
    assert env["GIT_CONFIG_COUNT"] == "1" and env["GIT_CONFIG_KEY_0"] == "http.https://github.com/.extraheader"
    assert "ghp_secret123" not in env["GIT_CONFIG_VALUE_0"] and env["GIT_CONFIG_VALUE_0"].startswith("AUTHORIZATION: basic ")
    assert "GIT_TOKEN" not in env and env["GIT_TERMINAL_PROMPT"] == "0"
    assert "GIT_CONFIG_COUNT" not in _env(GitSettings())
    monkeypatch.setenv("GIT_CONFIG_COUNT", "2")                       # a machine's own entries stay as they are
    monkeypatch.setenv("GIT_CONFIG_KEY_0", "http.sslCAInfo")
    env = _env(GitSettings("origin", "main", "ghp_secret123"))
    assert env["GIT_CONFIG_COUNT"] == "3" and env["GIT_CONFIG_KEY_0"] == "http.sslCAInfo"
    assert env["GIT_CONFIG_KEY_2"] == "http.https://github.com/.extraheader"
    assert _mask_url("https://user:tok@github.com/a/b.git") == "https://***@github.com/a/b.git"


def test_status_and_the_worker_clock(repos, monkeypatch):
    lab, other, bare = repos
    st = status(lab, GitSettings())
    assert st["repo"] and st["branch"] == "main" and st["ahead"] == 0 and st["token"] is False
    (lab / "results").mkdir()
    (lab / "results" / "x.md").write_text("1")
    link = GitLink(lab, env={"LAB_MODE": "vps"})
    t0 = datetime(2026, 9, 29, 12, tzinfo=UTC)
    done = link.tick(t0)
    assert "git:publish" in done
    (lab / "results" / "x.md").write_text("2")
    assert "git:publish" not in link.tick(t0 + timedelta(minutes=10))              # at most hourly
    assert "git:publish" in link.tick(t0 + timedelta(minutes=61))
    (lab / "control" / "bot.yaml").write_text("git: {publish: false, pull: false}\n")
    assert link.tick(t0 + timedelta(hours=5)) == {}                                  # switched off -> nothing


def test_a_failure_is_reported_once(repos):
    lab, other, bare = repos
    link = GitLink(lab, env={"GIT_REMOTE": str(Path(bare).parent / "missing.git")})
    t0 = datetime(2026, 9, 29, 12, tzinfo=UTC)
    assert "git:error" in link.tick(t0)
    assert "git:error" not in link.tick(t0 + timedelta(hours=2))


def test_a_blocked_pull_still_publishes_the_labs_commits_aside(repos):
    """2026-10-06: an agent session's uncommitted edits to a file main changed blocked every pull, so the Lab's
    results stayed on the PC. Now its own commits go up through a temporary worktree; nobody's files move."""
    lab, other, bare = repos
    s = GitSettings()
    (other / "README.md").write_text("theirs")
    sh(other, "commit", "-qam", "theirs")
    sh(other, "push", "-q", "origin", "main")
    (lab / "README.md").write_text("a session's work in progress")               # blocks the rebase
    (lab / "src.py").write_text("an owner commit, not the Lab's")
    sh(lab, "add", "src.py")
    sh(lab, "commit", "-qm", "owner: local work")                                # never pushed by the Lab
    (lab / "results").mkdir()
    (lab / "results" / "BRIEF.md").write_text("brief 1")
    r = publish(lab, "lab: results 1", ["results"], s)
    assert r["pushed"] and r["aside"] == 1 and "README.md" in r["blocked"]
    remote = sh(bare, "ls-tree", "-r", "--name-only", "main").split()
    assert "results/BRIEF.md" in remote and "src.py" not in remote             # only the Lab's own commit
    assert sh(bare, "show", "main:README.md") == "theirs"                         # on top of main
    assert (lab / "README.md").read_text() == "a session's work in progress"     # untouched
    assert sh(lab, "log", "-1", "--format=%s") == "lab: results 1" and not (lab / ".git" / "lab-aside").exists()
    assert publish(lab, None, ["results"], s)["aside"] == 0                       # already up: nothing pushed twice
    (lab / "results" / "BRIEF.md").write_text("brief 2")
    assert publish(lab, "lab: results 2", ["results"], s)["aside"] == 1
    assert sh(bare, "show", "main:results/BRIEF.md") == "brief 2"
    # the session commits its edit: the next pull replays only what main doesn't have yet
    sh(lab, "checkout", "-q", "README.md")
    assert pull(lab, s)["changed"]
    assert sh(lab, "show", "HEAD:results/BRIEF.md") == "brief 2" and (lab / "src.py").exists()
    assert sh(lab, "rev-list", "--count", "origin/main..HEAD") == "1"            # only the owner's commit left


def test_the_worker_publishes_even_when_its_pull_is_blocked(repos):
    lab, other, bare = repos
    (other / "README.md").write_text("theirs")
    sh(other, "commit", "-qam", "theirs")
    sh(other, "push", "-q", "origin", "main")
    (lab / "control" / "bot.yaml").write_text("git: {publish: true, pull: true, publish_paths: [results]}\n")
    sh(lab, "commit", "-qam", "settings")
    (lab / "README.md").write_text("in progress")                                # uncommitted: blocks the pull
    (lab / "results").mkdir()
    (lab / "results" / "BRIEF.md").write_text("brief")
    done = GitLink(lab, {"LAB_MODE": "vps"}).tick()
    assert "git:error" in done and "README.md" in done["git:error"]
    assert done["git:publish"]["aside"] == 1 and "results/BRIEF.md" in sh(bare, "ls-tree", "-r", "--name-only", "main")


def test_the_pcs_lab_never_commits_and_only_fast_forwards(repos):
    """LAB_MODE=local (the PC since 2026-10-10): the VPS's Lab publishes; the PC's follows main and never commits,
    even with publish: true in the shared control/bot.yaml."""
    lab, other, bare = repos
    (lab / "results").mkdir()
    (lab / "results" / "x.md").write_text("the PC's own result")
    link = GitLink(lab, env={})                                                      # no LAB_MODE: local
    t0 = datetime(2026, 10, 11, 12, tzinfo=UTC)
    assert link.tick(t0) == {} and sh(bare, "rev-list", "--count", "main") == "1"   # nothing committed or pushed
    (other / "README.md").write_text("from the VPS")
    sh(other, "commit", "-qam", "vps: results")
    sh(other, "push", "-q", "origin", "main")
    done = link.tick(t0 + timedelta(minutes=10))
    assert done["git:pull"]["changed"] and (lab / "README.md").read_text() == "from the VPS"
    assert (lab / "results" / "x.md").exists() and sh(lab, "rev-list", "--count", "HEAD") == "2"
    # an edit main also changed, or a local commit: only fetched, nothing of anyone's moved
    (other / "README.md").write_text("again")
    sh(other, "commit", "-qam", "vps: again")
    sh(other, "push", "-q", "origin", "main")
    (lab / "README.md").write_text("a session's work")
    r = follow(lab, GitSettings())
    assert not r["changed"] and "README.md" in r["held"] and r["behind"] == 1
    assert (lab / "README.md").read_text() == "a session's work"
    sh(lab, "checkout", "-q", "README.md")
    (lab / "notes.txt").write_text("n")
    sh(lab, "add", "notes.txt")
    sh(lab, "commit", "-qm", "owner: local")
    r = follow(lab, GitSettings())
    assert not r["changed"] and "local commit" in r["held"]
    assert sh(lab, "log", "-1", "--format=%s") == "owner: local"


def test_a_stale_git_lock_is_removed_and_a_fresh_one_is_left(repos):
    import os
    import time

    from tradelab.gitsync import clear_stale_lock

    lab, _, _ = repos
    lock = lab / ".git" / "index.lock"
    lock.write_text("")
    assert clear_stale_lock(lab) == [] and lock.exists()              # just made: a git command may be running
    old = time.time() - 3600
    os.utime(lock, (old, old))
    assert clear_stale_lock(lab) == ["index.lock"] and not lock.exists()
    lock.write_text("")
    os.utime(lock, (old, old))
    s = GitSettings("origin", "main", "")
    assert status(lab, s)["repo"] and not lock.exists()               # every git call of the Lab clears it first


def test_mirror_state_copies_changed_files(tmp_path):
    from tradelab import gitsync
    (tmp_path / "data/evidence").mkdir(parents=True)
    (tmp_path / "data/evidence/ledger.jsonl").write_text("a\n")
    assert gitsync.mirror_state(tmp_path) == ["evidence/ledger.jsonl"]
    assert (tmp_path / "results/state/evidence_ledger.jsonl").read_text() == "a\n"
    assert gitsync.mirror_state(tmp_path) == []
    (tmp_path / "data/evidence/ledger.jsonl").write_text("a\nb\n")
    assert gitsync.mirror_state(tmp_path) == ["evidence/ledger.jsonl"]
