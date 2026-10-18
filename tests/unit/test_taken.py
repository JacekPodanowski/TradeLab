"""T-183: a new file whose version, job or formation id origin/main already holds is refused (strategy/taken.py)."""
import subprocess
from pathlib import Path

from tradelab.research import draftcheck as D
from tradelab.strategy.taken import Main


def git(root, *a):
    subprocess.run(["git", "-C", str(root), *a], check=True, capture_output=True,
                   env={"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
                        "GIT_COMMITTER_EMAIL": "t@t", "PATH": "/usr/bin:/bin:/usr/local/bin"})


def put(root, rel, text="x: 1\n"):
    p = Path(root) / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def repo(tmp_path, files):
    root = tmp_path / "repo"
    root.mkdir()
    git(root, "init", "-q", "-b", "main")
    for f in files:
        put(root, f)
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "m")
    git(root, "update-ref", "refs/remotes/origin/main", "HEAD")
    return root


def test_a_new_version_main_already_holds_is_taken(tmp_path):
    root = repo(tmp_path, ["strategies/fam/v1.tsf.yaml", "strategies/fam/v2.tsf.yaml"])
    git(root, "reset", "-q", "--hard")
    git(root, "checkout", "-q", "-b", "other")
    git(root, "rm", "-q", "--cached", "strategies/fam/v2.tsf.yaml")       # here v2 is new (untracked), main holds it
    git(root, "commit", "-q", "-m", "drop v2")
    msg = Main.load(root).check(root / "strategies/fam/v2.tsf.yaml")
    assert msg == "v2 of fam exists on main: take v3"


def test_a_free_version_passes(tmp_path):
    root = repo(tmp_path, ["strategies/fam/v1.tsf.yaml"])
    put(root, "strategies/fam/v2.tsf.yaml")
    assert Main.load(root).check(root / "strategies/fam/v2.tsf.yaml") is None


def test_an_edit_of_a_file_in_head_passes(tmp_path):
    root = repo(tmp_path, ["strategies/fam/v1.tsf.yaml"])
    put(root, "strategies/fam/v1.tsf.yaml", "x: 2\n")
    assert Main.load(root).check(root / "strategies/fam/v1.tsf.yaml") is None


def test_the_archive_holds_the_same_version(tmp_path):
    root = repo(tmp_path, ["strategies/archive/fam/v1.tsf.yaml"])
    put(root, "strategies/fam/v1.tsf.yaml")
    assert "v1 of fam exists on main" in Main.load(root).check(root / "strategies/fam/v1.tsf.yaml")


def test_a_job_and_a_formation_id_main_holds_are_taken(tmp_path):
    root = repo(tmp_path, ["control/jobs/a.yaml", "formations/f.yaml"])
    git(root, "checkout", "-q", "-b", "other")
    git(root, "rm", "-q", "--cached", "control/jobs/a.yaml", "formations/f.yaml")
    git(root, "commit", "-q", "-m", "drop")
    m = Main.load(root)
    assert "exists on main" in m.check(root / "control/jobs/a.yaml")
    assert "exists on main" in m.check(root / "formations/f.yaml")


def test_without_git_or_origin_the_check_is_skipped(tmp_path):
    put(tmp_path, "strategies/fam/v1.tsf.yaml")
    m = Main.load(tmp_path)
    assert not m.available and m.check(tmp_path / "strategies/fam/v1.tsf.yaml") is None
    root = tmp_path / "r"
    root.mkdir()
    git(root, "init", "-q", "-b", "main")
    assert not Main.load(root).available


def test_the_draft_check_names_a_taken_id(tmp_path):
    root = repo(tmp_path, ["formations/f.yaml"])
    git(root, "checkout", "-q", "-b", "other")
    git(root, "rm", "-q", "--cached", "formations/f.yaml")
    git(root, "commit", "-q", "-m", "drop")
    (root / "brief").mkdir()
    (root / "brief" / "costs.md").write_text("| symbol | spread | commission | slippage | swap |\n|---|---|---|---|---|\n"
                                             "| XAUUSD | 0.1 | 0 | 0.05 | 0 / 0 |\n", encoding="utf-8")
    errs, _ = D.check(root / "formations/f.yaml", root)
    assert errs and "exists on main" in errs[0]
