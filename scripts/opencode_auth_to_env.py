"""Put the OpenCode login into .env as OPENCODE_AUTH, so the harvester gets it on the PC and the VPS alike.

The harvester container writes it back to its own auth.json at start (Dockerfile, the harvester stage) and drops
the variable before the free agents run. The value is the whole auth.json in base64; nothing is printed but the
key's name and size. Run it again after `opencode auth login` on the PC; the VPS Manager's tray then pushes .env.

    python scripts/opencode_auth_to_env.py [auth.json] [.env]
"""
from __future__ import annotations

import base64
import sys
from pathlib import Path

KEY = "OPENCODE_AUTH"
ROOT = Path(__file__).resolve().parents[1]


def set_line(env: str, key: str, value: str) -> str:
    """env with key's line replaced (or added), keeping the file's line endings."""
    nl = "\r\n" if "\r\n" in env else "\n"
    lines = env.splitlines()
    out, done = [], False
    for line in lines:
        if line.split("=", 1)[0].strip() == key and "=" in line and not line.lstrip().startswith("#"):
            if not done:
                out.append(f"{key}={value}")
            done = True
        else:
            out.append(line)
    if not done:
        out.append(f"{key}={value}")
    return nl.join(out) + nl


def main(argv: list[str]) -> int:
    auth = Path(argv[0]) if argv else Path.home() / ".local/share/opencode/auth.json"
    env = Path(argv[1]) if len(argv) > 1 else ROOT / ".env"
    if not auth.is_file():
        print(f"no OpenCode login at {auth}: run `opencode auth login` first")
        return 1
    value = base64.b64encode(auth.read_bytes()).decode()
    old = env.read_text(encoding="utf-8") if env.exists() else ""
    with open(env, "w", encoding="utf-8", newline="") as f:
        f.write(set_line(old, KEY, value))
    print(f"{KEY} set in {env.name} ({len(value)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
