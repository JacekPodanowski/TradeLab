"""The settings bundle: what the Trader should trade, sent by the Lab (PUT /bundle).

It holds control/bot.yaml, control/safety.yaml, control/portfolio.yaml, control/symbols.yaml (the
symbol policy: the Trader trades only its active symbols), the strategy files the portfolio uses
(enabled families, without pruned versions), the broker profiles and the symbol groups, packed as one JSON with a sha256 over the files. The Trader validates it, keeps it as
"pending" and applies it at the next bar close (the next whole minute). A bad bundle is refused and
the old one stays.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
from datetime import datetime, timezone
from pathlib import Path

import yaml

UTC = timezone.utc
REQUIRED = ("control/bot.yaml", "control/safety.yaml", "control/portfolio.yaml")


def files_sha(files: dict[str, str]) -> str:
    return hashlib.sha256(json.dumps(files, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def _read(root: Path, rel: str) -> str:
    return (root / rel).read_text(encoding="utf-8").replace("\r\n", "\n")


def strategy_files(root: Path, proven: set[str] | None = None) -> list[str]:
    """Strategy files of enabled portfolio families, without pruned versions; with `proven` ({"family@vN"}),
    only those versions (the Lab sends only what its 10Y backtest proved, research/backfill.py)."""
    portfolio = yaml.safe_load(_read(root, "control/portfolio.yaml")) or {}
    out = []
    for family, entry in (portfolio.get("families") or {}).items():
        entry = entry or {}
        if entry.get("enabled", True) is False:
            continue
        pruned = set(entry.get("prune") or [])
        for p in sorted((root / "strategies" / family).glob("v*.tsf.yaml")):
            v = p.name.split(".")[0]
            if v not in pruned and (proven is None or f"{family}@{v}" in proven):
                out.append(p.relative_to(root).as_posix())
    return out


def build(root: Path, proven: set[str] | None = None) -> dict:
    rels = list(REQUIRED) + strategy_files(root, proven) + ["config/symbol_groups.yaml", "control/symbols.yaml", "control/sizing.yaml"]
    rels += sorted(p.relative_to(root).as_posix() for p in (root / "config" / "brokers").glob("*.yaml"))
    files = {rel: _read(root, rel) for rel in rels if (root / rel).exists()}
    return {"version": 1, "created_at": datetime.now(UTC).isoformat(timespec="seconds"), "files": files,
            "sha256": files_sha(files)}


def validate(bundle: dict) -> list[str]:
    """Problems that make the Trader refuse the bundle ([] = fine)."""
    errors: list[str] = []
    files = bundle.get("files")
    if not isinstance(files, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in files.items()):
        return ["files must be an object of path -> text"]
    if bundle.get("sha256") != files_sha(files):
        errors.append("sha256 does not match the files (damaged in transit?)")
    for rel in files:
        if rel.startswith(("/", "\\")) or ".." in Path(rel).parts:
            errors.append(f"{rel}: unsafe path")
    for rel in REQUIRED:
        if rel not in files:
            errors.append(f"{rel} is missing")
    parsed = {}
    for rel, text in files.items():
        try:
            parsed[rel] = yaml.safe_load(text)
        except yaml.YAMLError as e:
            errors.append(f"{rel}: not valid YAML ({str(e).splitlines()[0]})")
    bot = parsed.get("control/bot.yaml") or {}
    if bot and bot.get("mode") not in {"demo", "paper", "live"}:
        errors.append("control/bot.yaml: mode must be demo, paper or live")
    safety = parsed.get("control/safety.yaml") or {}
    if safety:
        for key, hi in (("max_open_risk_pct", 50), ("kill_drawdown_pct", 50)):
            v = safety.get(key)
            if not isinstance(v, (int, float)) or not 0 < v <= hi:
                errors.append(f"control/safety.yaml: {key} must be in (0, {hi}]")
    for rel, doc in parsed.items():
        if rel.startswith("strategies/") and not (isinstance(doc, dict) and doc.get("meta", {}).get("id") and doc.get("market")):
            errors.append(f"{rel}: not a strategy file (meta.id and market are required)")
    if not any(rel.startswith("strategies/") for rel in files):
        errors.append("no strategy files (is every family disabled in control/portfolio.yaml?)")
    return errors


class BundleStore:
    """data/bundle/: pending.json (waiting for the next bar close) and current/ (the applied files)."""

    def __init__(self, data: Path):
        self.dir = Path(data) / "bundle"
        self.dir.mkdir(parents=True, exist_ok=True)

    def _write(self, name: str, obj: dict) -> None:
        tmp = self.dir / (name + ".tmp")
        tmp.write_text(json.dumps(obj), encoding="utf-8")
        os.replace(tmp, self.dir / name)

    def _load(self, name: str) -> dict | None:
        try:
            return json.loads((self.dir / name).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None

    def set_pending(self, bundle: dict) -> None:
        self._write("pending.json", bundle)

    def pending(self) -> dict | None:
        return self._load("pending.json")

    def current(self) -> dict | None:
        """{sha256, applied_at, created_at} of the applied bundle."""
        return self._load("current.json")

    @property
    def files_dir(self) -> Path:
        return self.dir / "current"

    def apply_pending(self) -> dict | None:
        bundle = self.pending()
        if bundle is None:
            return None
        tmp = self.dir / "current.new"
        shutil.rmtree(tmp, ignore_errors=True)
        for rel, text in bundle["files"].items():
            p = tmp / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
        old = self.dir / "current.old"
        shutil.rmtree(old, ignore_errors=True)
        if self.files_dir.exists():
            os.replace(self.files_dir, old)
        os.replace(tmp, self.files_dir)
        meta = {"sha256": bundle["sha256"], "created_at": bundle.get("created_at"),
                "applied_at": datetime.now(UTC).isoformat(timespec="seconds")}
        self._write("current.json", meta)
        (self.dir / "pending.json").unlink(missing_ok=True)
        return meta

    def profile_file(self, broker: str) -> Path | None:
        p = self.files_dir / "config" / "brokers" / f"{broker}.yaml"
        return p if p.exists() else None
