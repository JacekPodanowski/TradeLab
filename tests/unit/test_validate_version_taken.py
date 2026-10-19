"""E_VERSION_TAKEN: a new strategy version file whose family + version origin/main already holds (T-183)."""
import shutil
import subprocess
from pathlib import Path

from tradelab.strategy.validate import validate_file

SRC = Path(__file__).resolve().parents[2] / "strategies" / "xauusd_h4_breakout_ema" / "v1.tsf.yaml"


def git(root, *a):
    subprocess.run(["git", "-C", str(root), *a], check=True, capture_output=True)


def repo(tmp_path):
    root = tmp_path / "r"
    (root / "strategies" / "xauusd_h4_breakout_ema").mkdir(parents=True)
    shutil.copy(SRC, root / "strategies" / "xauusd_h4_breakout_ema" / "v1.tsf.yaml")
    git(root, "init", "-q", "-b", "main")
    git(root, "-c", "user.name=t", "-c", "user.email=t@t", "add", "-A")
    git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "x")
    git(root, "update-ref", "refs/remotes/origin/main", "HEAD")
    return root


def codes(path, root):
    return [i.code for i in validate_file(path, root=root).issues]


def test_a_new_file_for_a_version_on_main_is_refused(tmp_path):
    root = repo(tmp_path)
    d = root / "strategies" / "xauusd_h4_breakout_ema"
    (d / "v1.tsf.yaml").unlink()
    git(root, "rm", "-q", "--cached", "strategies/xauusd_h4_breakout_ema/v1.tsf.yaml")
    shutil.copy(SRC, d / "v1.tsf.yaml")
    assert "E_VERSION_TAKEN" in codes(d / "v1.tsf.yaml", root)


def test_an_edit_of_a_tracked_file_passes(tmp_path):
    root = repo(tmp_path)
    p = root / "strategies" / "xauusd_h4_breakout_ema" / "v1.tsf.yaml"
    p.write_text(p.read_text() + "\n# edit\n")
    assert "E_VERSION_TAKEN" not in codes(p, root)


def test_a_version_not_on_main_passes(tmp_path):
    root = repo(tmp_path)
    p = root / "strategies" / "xauusd_h4_breakout_ema" / "v9.tsf.yaml"
    p.write_text(SRC.read_text().replace("version: 1\n", "version: 9\n", 1))
    assert "E_VERSION_TAKEN" not in codes(p, root)
