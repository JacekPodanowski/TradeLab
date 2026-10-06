"""Research mode: is heavy research allowed in the Lab right now? A pure function of the config and the time.

Priority: manual override > one-off window > recurring window > default.
- default: on  = always working in the background, unless paused (the everyday control is "Pause for X")
- a window's `state` defaults to the opposite of `default` (with default on, windows are quiet hours)
- a window ending before it starts (22:00-02:00) runs past midnight; "24:00" is allowed
- an override without `until` lasts until the next scheduled change after it was set (`set_at`)
- times are local to `timezone` and converted to UTC, so daylight-saving changes are handled
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

UTC = timezone.utc
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
LOOKAHEAD = timedelta(days=8)


@dataclass(frozen=True)
class Interval:
    start: datetime          # UTC
    end: datetime            # UTC
    on: bool
    source: str              # once | window
    label: str


@dataclass(frozen=True)
class ResearchState:
    on: bool
    source: str              # override | once | window | default
    reason: str
    next_change: datetime | None

    def as_dict(self, tz: str) -> dict:
        z = ZoneInfo(tz)
        return {"state": "on" if self.on else "off", "source": self.source, "reason": self.reason,
                "next_change": self.next_change.isoformat() if self.next_change else None,
                "next_change_local": self.next_change.astimezone(z).strftime("%a %H:%M") if self.next_change else None}


def parse_hm(text) -> int:
    """'16:00' / '16' / 16 -> minutes after midnight; '24:00' -> 1440."""
    s = str(text).strip()
    if ":" not in s:
        s = f"{int(s):02d}:00"
    h, m = s.split(":", 1)
    h, m = int(h), int(m)
    if not (0 <= h <= 24 and 0 <= m < 60) or (h == 24 and m):
        raise ValueError(f"not a time of day: {text!r}")
    return h * 60 + m


def fmt_hm(minutes: int) -> str:
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


def _span(day: date, start: str, end: str, tz: ZoneInfo) -> tuple[datetime, datetime]:
    s, e = parse_hm(start), parse_hm(end)
    t0 = datetime.combine(day, time(0)) + timedelta(minutes=s)
    t1 = datetime.combine(day, time(0)) + timedelta(minutes=e if e > s else e + 1440)
    return t0.replace(tzinfo=tz).astimezone(UTC), t1.replace(tzinfo=tz).astimezone(UTC)


def _days_label(days: list[str]) -> str:
    idx = sorted(DAYS.index(d) for d in days)
    if len(idx) > 2 and idx == list(range(idx[0], idx[-1] + 1)):
        return f"{DAYS[idx[0]].title()}–{DAYS[idx[-1]].title()}"
    return ", ".join(DAYS[i].title() for i in idx)


def window_on(cfg: dict, w: dict) -> bool:
    if w.get("state") in ("on", "off"):
        return w["state"] == "on"
    return cfg.get("default", "on") != "on"


def intervals(cfg: dict, start: datetime, end: datetime) -> list[Interval]:
    """Every window instance overlapping [start, end]."""
    tz = ZoneInfo(cfg.get("timezone", "UTC"))
    out = []
    for w in cfg.get("once") or []:
        d = date.fromisoformat(str(w["date"]))
        a, b = _span(d, w["start"], w["end"], tz)
        if b > start and a < end:
            out.append(Interval(a, b, window_on(cfg, w), "once", f"one-off {d.isoformat()} {w['start']}–{w['end']}"))
    first = start.astimezone(tz).date() - timedelta(days=1)
    for n in range((end - start).days + 3):
        d = first + timedelta(days=n)
        for w in cfg.get("windows") or []:
            if DAYS[d.weekday()] not in w.get("days", DAYS):
                continue
            a, b = _span(d, w["start"], w["end"], tz)
            if b > start and a < end:
                out.append(Interval(a, b, window_on(cfg, w), "window",
                                    f"window {_days_label(w.get('days', DAYS))} {w['start']}–{w['end']}"))
    return out


def base_state(cfg: dict, t: datetime) -> tuple[bool, str, str]:
    """(on, source, label) from the schedule alone, without the manual override."""
    found = [i for i in intervals(cfg, t - timedelta(days=2), t + timedelta(minutes=1)) if i.start <= t < i.end]
    for source in ("once", "window"):
        for i in found:
            if i.source == source:
                return i.on, source, i.label
    on = cfg.get("default", "on") == "on"
    return on, "default", f"default {'on' if on else 'off'}"


def next_base_change(cfg: dict, t: datetime) -> datetime | None:
    cur = base_state(cfg, t)[0]
    edges = sorted({x for i in intervals(cfg, t, t + LOOKAHEAD) for x in (i.start, i.end) if x > t})
    for e in edges:
        if base_state(cfg, e)[0] != cur:
            return e
    return None


def override_end(cfg: dict, o: dict) -> datetime | None:
    if o.get("until"):
        return _utc(o["until"], cfg)
    if o.get("set_at"):
        return next_base_change(cfg, _utc(o["set_at"], cfg))
    return None


def _utc(value, cfg: dict) -> datetime:
    t = value if isinstance(value, datetime) else datetime.fromisoformat(str(value))
    if t.tzinfo is None:
        t = t.replace(tzinfo=ZoneInfo(cfg.get("timezone", "UTC")))
    return t.astimezone(UTC)


def override_active(cfg: dict, now: datetime) -> bool:
    o = cfg.get("override")
    if not o:
        return False
    end = override_end(cfg, o)
    return end is None or now < end


def state(cfg: dict, now: datetime) -> ResearchState:
    tz = ZoneInfo(cfg.get("timezone", "UTC"))
    if override_active(cfg, now):
        o = cfg["override"]
        end = override_end(cfg, o)
        on = o["state"] == "on"
        what = "meditating" if o.get("why") == "meditate" else "running" if on else "paused"
        until = f" until {end.astimezone(tz):%a %H:%M}" if end else " until you change it"
        return ResearchState(on, "override", f"{what}{'' if what == 'meditating' else ' by hand'}{until}", end)
    on, source, label = base_state(cfg, now)
    return ResearchState(on, source, label, next_base_change(cfg, now))


def asleep(root, now: datetime | None = None) -> bool:
    """Research is OFF (the panel's Sleep, meditation, the schedule): the Lab's heavy work waits too (owner,
    2026-10-06: the research service ends its workers, the analyzer's scheduled runs and the WebHarvester's agents
    wait). A control/research.yaml that can't be read never puts the Lab to sleep."""
    from . import config as rc
    try:
        return not state(rc.load(root), now or datetime.now(timezone.utc)).on
    except Exception:                                    # noqa: BLE001
        return False


def prune(cfg: dict, now: datetime) -> tuple[dict, bool]:
    """Remove one-off windows that have ended and an override that has run out."""
    tz = ZoneInfo(cfg.get("timezone", "UTC"))
    keep = [w for w in cfg.get("once") or [] if _span(date.fromisoformat(str(w["date"])), w["start"], w["end"], tz)[1] > now]
    changed = len(keep) != len(cfg.get("once") or [])
    new = {**cfg, "once": keep}
    if cfg.get("override") and not override_active(cfg, now):
        new["override"] = None
        changed = True
    return new, changed
