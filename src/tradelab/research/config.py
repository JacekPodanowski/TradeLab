"""control/research.yaml: read, change and commit it. The panel, the CLI, you and the AI agent all use this.

Every write rewrites the file with the same header comments and commits ONLY that file.
"""
from __future__ import annotations

import re
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import yaml

from ..gitutil import commit_file
from .schedule import DAYS, fmt_hm, parse_hm

UTC = timezone.utc
REL = "control/research.yaml"
MEDITATION = timedelta(hours=2)
DEFAULT = {"timezone": "Europe/Warsaw", "default": "on", "windows": [], "once": [], "override": None}
HEADER = """\
# Research mode: when heavy research (jobs, evolution, backfill) may run in the Lab.
# Written by the web panel (Research page), by `tradelab research ...`, by you or by the AI agent.
# Priority: override > one-off window > recurring window > default. Times are local to `timezone`.
# default: on = always working in the background unless paused | off = only inside windows.
# A window's `state` defaults to the opposite of `default` (with default on, windows are quiet hours).
# A window ending before it starts (22:00-02:00) runs past midnight; "24:00" is allowed.
# override: {state: on|off, until: <local time>} | {state, set_at} (lasts until the next scheduled change) | null.
# why: meditate marks the panel's 2-hour meditation (research and other heavy work paused, with a countdown).
"""


class ConfigError(ValueError):
    pass


def load(root: Path) -> dict:
    path = root / REL
    try:
        cfg = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except FileNotFoundError:
        cfg = {}
    out = {**DEFAULT, **cfg}
    out["default"] = _onoff(out["default"])
    out["windows"] = [_state(w) for w in out.get("windows") or []]
    out["once"] = [_state({**w, "date": str(w["date"])}) for w in out.get("once") or []]
    if out.get("override"):
        out["override"] = _state(dict(out["override"]))
        for k in ("until", "set_at"):
            if isinstance(out["override"].get(k), datetime):
                out["override"][k] = out["override"][k].isoformat(timespec="minutes")
    return out


def _onoff(v):
    """YAML reads a bare on/off as true/false; the schedule speaks 'on'/'off'."""
    return {True: "on", False: "off"}.get(v, v) if isinstance(v, bool) else v


def _state(w: dict) -> dict:
    if "state" in w:
        w["state"] = _onoff(w["state"])
    for k in ("start", "end"):
        if isinstance(w.get(k), int):             # YAML reads 16:00 unquoted as a sexagesimal number
            w[k] = fmt_hm(w[k] if w[k] > 24 else w[k] * 60)
    return w


def _flow(d: dict) -> str:
    parts = []
    for k, v in d.items():
        if isinstance(v, list):
            v = "[" + ", ".join(v) + "]"
        elif isinstance(v, str) and (":" in v or v in {"on", "off", "yes", "no"}):
            v = f'"{v}"'
        parts.append(f"{k}: {v}")
    return "{" + ", ".join(parts) + "}"


def dump(cfg: dict) -> str:
    lines = [HEADER, f"timezone: {cfg['timezone']}", f"default: \"{cfg['default']}\"", "windows:" + ("" if cfg["windows"] else " []")]
    lines += [f"  - {_flow(w)}" for w in cfg["windows"]]
    lines.append("once:" + ("" if cfg["once"] else " []"))
    lines += [f"  - {_flow({**w, 'date': str(w['date'])})}" for w in cfg["once"]]
    lines.append(f"override: {_flow(cfg['override']) if cfg.get('override') else 'null'}")
    return "\n".join(lines) + "\n"


def save(root: Path, cfg: dict, message: str, commit: bool = True) -> str | None:
    validate(cfg)
    text = dump(cfg)
    assert yaml.safe_load(text)["default"] == cfg["default"]
    path = root / REL
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return commit_file(root, REL, f"research: {message}") if commit else None


# ---------------- validation ----------------
def validate(cfg: dict) -> None:
    try:
        ZoneInfo(cfg["timezone"])
    except Exception as e:
        raise ConfigError(f"unknown timezone {cfg['timezone']!r}") from e
    if cfg["default"] not in ("on", "off"):
        raise ConfigError("default must be on or off")
    for w in cfg["windows"]:
        _check_times(w)
        if not w.get("days") or any(d not in DAYS for d in w["days"]):
            raise ConfigError(f"window {w.get('id')}: days must be from {DAYS}")
    for w in cfg["once"]:
        _check_times(w)
        date.fromisoformat(str(w["date"]))
    o = cfg.get("override")
    if o and o.get("state") not in ("on", "off"):
        raise ConfigError("override state must be on or off")


def _check_times(w: dict) -> None:
    try:
        s, e = parse_hm(w["start"]), parse_hm(w["end"])
    except (KeyError, ValueError) as err:
        raise ConfigError(f"window {w.get('id')}: {err}") from err
    if s == e:
        raise ConfigError(f"window {w.get('id')}: start and end are the same")
    if w.get("state") not in (None, "on", "off"):
        raise ConfigError("window state must be on or off")


# ---------------- changes ----------------
def _next_id(cfg: dict, prefix: str) -> str:
    used = {w["id"] for w in cfg["windows"] + cfg["once"] if w.get("id")}
    n = 1
    while f"{prefix}{n}" in used:
        n += 1
    return f"{prefix}{n}"


def norm_time(text) -> str:
    return fmt_hm(parse_hm(text))


def parse_days(text) -> list[str]:
    """'mon-fri', 'sat,sun', 'mon', ['mon', 'tue'], 'all' -> ['mon', ...]."""
    if isinstance(text, list):
        items = [str(x).lower()[:3] for x in text]
    else:
        s = str(text).lower().replace(" ", "")
        if s in ("all", "every", "daily"):
            return list(DAYS)
        items = []
        for part in s.split(","):
            if "-" in part:
                a, b = part.split("-", 1)
                i, j = DAYS.index(a[:3]), DAYS.index(b[:3])
                items += DAYS[i:j + 1] if i <= j else DAYS[i:] + DAYS[:j + 1]
            elif part:
                items.append(part[:3])
    bad = [d for d in items if d not in DAYS]
    if bad or not items:
        raise ConfigError(f"unknown day(s): {bad or text}")
    return sorted(set(items), key=DAYS.index)


def parse_date(text, tz: str, now: datetime | None = None) -> date:
    today = (now or datetime.now(UTC)).astimezone(ZoneInfo(tz)).date()
    s = str(text).strip().lower()
    if s == "today":
        return today
    if s == "tomorrow":
        return today + timedelta(days=1)
    return date.fromisoformat(s)


def parse_duration(text) -> timedelta:
    m = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*([mhd])\s*", str(text).lower())
    if not m:
        raise ConfigError(f"duration must look like 30m, 2h or 1d, not {text!r}")
    return timedelta(**{{"m": "minutes", "h": "hours", "d": "days"}[m.group(2)]: float(m.group(1))})


def until_local(text, tz: str, now: datetime | None = None) -> datetime:
    """'22:00' -> the next 22:00 local (today or tomorrow); an ISO date-time is taken as local."""
    now = now or datetime.now(UTC)
    z = ZoneInfo(tz)
    s = str(text).strip()
    if "T" in s or len(s) > 5 and "-" in s:
        t = datetime.fromisoformat(s)
        return (t if t.tzinfo else t.replace(tzinfo=z)).astimezone(UTC)
    minutes = parse_hm(s)
    local_now = now.astimezone(z)
    for day in (local_now.date(), local_now.date() + timedelta(days=1)):
        t = (datetime.combine(day, datetime.min.time()) + timedelta(minutes=minutes)).replace(tzinfo=z)
        if t > local_now:
            return t.astimezone(UTC)
    raise AssertionError("unreachable")


def set_override(cfg: dict, state: str, until: datetime | None, now: datetime | None = None) -> dict:
    if state not in ("on", "off"):
        raise ConfigError("state must be on or off")
    now = now or datetime.now(UTC)
    if until is not None and until <= now:
        raise ConfigError("until must be in the future")
    z = ZoneInfo(cfg["timezone"])
    o = {"state": state}
    if until is not None:
        o["until"] = until.astimezone(z).replace(tzinfo=None).isoformat(timespec="minutes")
    else:
        o["set_at"] = now.astimezone(z).replace(tzinfo=None).isoformat(timespec="minutes")
    return {**cfg, "override": o}


def meditate(cfg: dict, now: datetime | None = None) -> dict:
    """Pause research and every other heavy Lab job for MEDITATION; the worker resumes on its own after."""
    now = now or datetime.now(UTC)
    end = (now + MEDITATION).astimezone(ZoneInfo(cfg["timezone"])).replace(tzinfo=None)
    new = set_override(cfg, "off", now + MEDITATION, now)
    return {**new, "override": {**new["override"], "until": end.isoformat(timespec="seconds"), "why": "meditate"}}


def clear_override(cfg: dict) -> dict:
    return {**cfg, "override": None}


def add_window(cfg: dict, days, start, end, state: str | None = None) -> tuple[dict, str]:
    w = {"id": _next_id(cfg, "w"), "days": parse_days(days), "start": norm_time(start), "end": norm_time(end)}
    if state:
        w["state"] = state
    new = {**cfg, "windows": cfg["windows"] + [w]}
    validate(new)
    return new, w["id"]


def add_once(cfg: dict, day, start, end, state: str | None = None, now: datetime | None = None) -> tuple[dict, str]:
    d = day if isinstance(day, date) else parse_date(day, cfg["timezone"], now)
    w = {"id": _next_id(cfg, "o"), "date": d.isoformat(), "start": norm_time(start), "end": norm_time(end)}
    if state:
        w["state"] = state
    new = {**cfg, "once": cfg["once"] + [w]}
    validate(new)
    return new, w["id"]


def remove_window(cfg: dict, wid: str) -> dict:
    new = {**cfg, "windows": [w for w in cfg["windows"] if w.get("id") != wid],
           "once": [w for w in cfg["once"] if w.get("id") != wid]}
    if len(new["windows"]) + len(new["once"]) == len(cfg["windows"]) + len(cfg["once"]):
        raise ConfigError(f"no window {wid!r}")
    return new


def set_default(cfg: dict, value: str) -> dict:
    if value not in ("on", "off"):
        raise ConfigError("default must be on or off")
    return {**cfg, "default": value}
