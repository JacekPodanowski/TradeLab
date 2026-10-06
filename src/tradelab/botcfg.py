"""control/bot.yaml for the Lab's long-running workers, read so that a broken file never stops them.

2026-10-06: during a merge the file held conflict markers for a few minutes; lab-sync's loop read it, crashed on the
YAML error, and after 33 restarts Docker gave up: the Lab stopped syncing for hours. Now a file that doesn't parse
keeps the last good content (logged once per change); a missing file is empty, as before.
"""
from __future__ import annotations

import logging
from pathlib import Path

import yaml

log = logging.getLogger("tradelab.config")
_LAST: dict[str, dict] = {}
_BAD: dict[str, str] = {}


def bot(root: Path) -> dict:
    p = Path(root) / "control" / "bot.yaml"
    key = str(p)
    try:
        doc = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    except OSError:
        return {}
    except yaml.YAMLError as e:
        msg = str(e).splitlines()[0] if str(e) else type(e).__name__
        if _BAD.get(key) != msg:
            _BAD[key] = msg
            log.warning("control/bot.yaml doesn't parse (%s): keeping the last good settings", msg)
        return _LAST.get(key, {})
    if not isinstance(doc, dict):
        return _LAST.get(key, {})
    _BAD.pop(key, None)
    _LAST[key] = doc
    return doc
