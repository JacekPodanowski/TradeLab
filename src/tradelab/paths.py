"""Where things live. The Lab runs from the repo (/repo in Docker); the Trader runs from its image (/app)
with its data in a volume (/data). Both are set by environment variables, so the code never guesses."""
import os
from pathlib import Path


def repo_root() -> Path:
    """The repo (Lab) or the Trader's baked-in files: config/, and control/ + strategies/ in the Lab."""
    return Path(os.environ.get("TRADELAB_ROOT") or Path.cwd())


def data_dir() -> Path:
    """Runtime data that never goes to git: tokens, the Trader's journal, caches, status files."""
    return Path(os.environ.get("TRADELAB_DATA") or repo_root() / "data")
