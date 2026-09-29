"""Change one KEY=value line in .env, keeping every comment and the order (used after asking you)."""
from __future__ import annotations

import re
from pathlib import Path


def set_value(path: Path, key: str, value: str) -> bool:
    """Set KEY=value; returns True if the file changed. A missing key is appended."""
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    line = f"{key}={value}"
    pattern = re.compile(rf"^{re.escape(key)}=.*$", re.M)
    new = pattern.sub(lambda _m: line, text, count=1) if pattern.search(text) else text.rstrip("\n") + f"\n{line}\n"
    if new == text:
        return False
    path.write_text(new, encoding="utf-8", newline="")
    return True
