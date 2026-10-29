"""The Event Lab, part 3 (IDEAS.md D-02, docs/EVENTS.md): the moves around scheduled events, studied and avoided.

    file_formations(root)     an event study per event kind: formations/event_<kind>_<window>.yaml, tested by the
                              Formationer like any formation (each one a ledger trial), on the kind's symbols
    write_avoid_jobs(root)    a news-avoid filter job for every family with a candidate (research/candidates.py:
                              profitable in every period), its pinned or newest such version:
                              control/jobs/auto-news-<family>-v<N>.yaml, does standing aside around the events
                              raise its result?
    covered_kinds(cal, a, b)  the kinds the calendar holds for every year of [a, b)

Both run in the research worker every 10 minutes and write only what is missing, so a kind enters by itself the day
its dates do (T-206: FOMC, CPI, NFP; T-208: the rest): a study before is unknown on every bar (part 2), so a kind
the calendar doesn't cover over the whole study period is never filed, and a kind with fewer than MIN_EVENTS
events over its symbols in that period can't conclude (formations/README.md: 100).

The windows are fixed here, in advance, and never swept (each file is one trial):
    pre    the 23 hours before the event, long, closed before it (Lucca & Moench 2015: the pre-FOMC drift; the
           inverse, the market falling into the event, is the Formationer's own inverse test)
    post   the first hour bar holding the event, then 4 hours in its direction (continuation; the fade is the
           Formationer's inverse)
An existing file is never rewritten (a re-test is `status: untested`), nor one in formations/archive/.
"""
from __future__ import annotations

import logging
from datetime import datetime, timezone
from pathlib import Path

import yaml

from ..events import KINDS, Calendar, load_calendar

log = logging.getLogger("tradelab.eventlab")
UTC = timezone.utc
PERIOD = "10Y"                     # the Formationer's period (formations/run.py)
MIN_EVENTS = 100                   # the Formationer's floor (formations/run.py MIN_EVENTS)
US = ["US500", "NAS100", "XAUUSD", "EURUSD", "USDJPY"]
# kind: (its symbols, its windows). US_HOLIDAY has none: PRE_HOLIDAY (the last trading day before a closure) carries
# the pre-holiday study, since a window counted back from a Monday holiday's midnight finds no bars.
STUDIES: dict[str, tuple[list[str], tuple[str, ...]]] = {
    "FOMC": (US, ("pre", "post")),
    "CPI": (US, ("post",)),
    "NFP": (US, ("post",)),
    "PCE": (US, ("post",)),
    "GDP": (US, ("post",)),
    "ECB": (["EURUSD", "GER40", "EURJPY"], ("pre", "post")),
    "BOE": (["GBPUSD", "UK100", "GBPJPY"], ("pre", "post")),
    "BOJ": (["USDJPY", "JP225", "EURJPY"], ("pre", "post")),
    "OPEX": (["US500", "NAS100"], ("pre",)),
    "PRE_HOLIDAY": (["US500", "NAS100"], ("pre",)),
}
PRE_MIN, POST_MIN = 1440, 60       # pre: the bar closing 23-24 h before the event; post: the bar holding it (H1)
AVOID_MIN = 30                     # the news-avoid filter: no entry this many minutes before or after a release
DAY_AVOID = ("US_HOLIDAY", "OPEX")  # the day kinds: no entry on that local day
JOB_PREFIX = "auto-news-"


def covered_kinds(cal: Calendar, start: datetime, end: datetime) -> list[str]:
    """The kinds with at least one event in every calendar year of [start, end): the only ones a study can read."""
    years = set(range(start.year, (end.year if end.month == 1 and end.day == 1 else end.year + 1)))
    out = []
    for kind in cal.kinds():
        have = {e.day.year for e in cal.of(kind)}
        if years <= have:
            out.append(kind)
    return out


def _count(cal: Calendar, kind: str, start: datetime, end: datetime) -> int:
    return len(cal.between(start.timestamp(), end.timestamp(), (kind,)))


def formation_doc(kind: str, window: str) -> dict:
    """The study of one kind's window as a formation file (formations/README.md)."""
    syms, _ = STUDIES[kind]
    label = KINDS[kind].label
    common = {"formation": "1", "id": f"event_{kind.lower()}_{window}"}
    if window == "pre":
        doc = common | {
            "name": f"The drift into the {label}",
            "kind": "timing",
            "source": {"type": "paper" if kind == "FOMC" else "lead",
                       "ref": "Ariel (1990), A Monthly Turn-of-the-Month and Pre-Holiday Effect, Journal of Finance"
                              if kind == "PRE_HOLIDAY" else
                              "Lucca & Moench (2015), The Pre-FOMC Announcement Drift, Journal of Finance",
                       "summary": "US stocks earned a large share of their return on the trading day before a market "
                                  "holiday (Ariel 1990)" if kind == "PRE_HOLIDAY" else
                                  "US equities earned a large share of their premium in the 24 hours before FOMC "
                                  "decisions, 1994-2011; the Event Lab asks the same of every scheduled event."},
            "description": f"Long from 24 hours before the {label} until just before it; the market falling into "
                           f"it instead is the inverse.",
            "detect": {"long": f"minutes_to({kind}) <= {PRE_MIN} and minutes_to({kind}) > {PRE_MIN - 60}"},
            "claim": {"horizon": "23h", "direction": "with", "move_atr": 2.0},
        }
    elif window == "post":
        since = f"minutes_since({kind}) > 0 and minutes_since({kind}) <= {POST_MIN}"
        doc = common | {
            "name": f"The move after the {label} continues",
            "kind": "continuation",
            "source": {"type": "lead", "ref": "The Event Lab (IDEAS.md D-02, docs/EVENTS.md)",
                       "summary": "A scheduled release reprices the market at once; does its first hour's move run "
                                  "on (continuation) or fade (the inverse)?"},
            "description": f"The hour bar holding the {label} closes up (down): enter its way for 4 hours.",
            "detect": {"long": f"{since} and close > open", "short": f"{since} and close < open"},
            "claim": {"horizon": "4h", "direction": "with", "move_atr": 1.5},
        }
    else:
        raise ValueError(f"window {window!r}: pre or post")
    doc["market"] = {"symbols": list(syms), "timeframes": ["H1"]}
    doc["indicators"] = {"atr": {"fn": "atr", "length": 14}}
    doc["status"] = "untested"
    return {k: doc[k] for k in ("formation", "id", "name", "kind", "source", "description", "market", "indicators",
                                "detect", "claim", "status")}


def _period(now: datetime | None) -> tuple[datetime, datetime]:
    from ..research.backfill import period_range
    return period_range(PERIOD, now or datetime.now(UTC))


def file_formations(root: Path, now: datetime | None = None, cal: Calendar | None = None) -> list[str]:
    """Write every missing event study the calendar can answer; returns the ids written."""
    root = Path(root)
    cal = cal if cal is not None else load_calendar(root=root)
    start, end = _period(now)
    written = []
    for kind in covered_kinds(cal, start, end):
        if kind not in STUDIES:
            continue
        syms, windows = STUDIES[kind]
        if _count(cal, kind, start, end) * len(syms) < MIN_EVENTS:
            continue                                       # can't conclude: no trial spent on it
        for window in windows:
            doc = formation_doc(kind, window)
            fid = doc["id"]
            if any((root / "formations" / sub / f"{fid}.yaml").exists() for sub in ("", "archive", "discovered")):
                continue
            head = (f"# Written by the Lab (formations/eventlab.py, the Event Lab part 3): the {window} window of "
                    f"{kind}, fixed in advance.\n# Never edited by hand; a re-test is `status: untested`.\n")
            p = root / "formations" / f"{fid}.yaml"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(head + yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8")
            written.append(fid)
    if written:
        log.info("event lab: formations filed %s", written)
    return written


def avoid_filters(kinds: list[str]) -> dict[str, str]:
    """The news-avoid filters of the covered kinds: one per release kind, all releases at once, one per day kind."""
    releases = [k for k in kinds if k in KINDS and not KINDS[k].derived]
    out = {f"avoid_{k.lower()}": f"minutes_to({k}) > {AVOID_MIN} and minutes_since({k}) > {AVOID_MIN}"
           for k in releases}
    if len(releases) > 1:
        out["avoid_releases"] = " and ".join(f"minutes_to({k}) > {AVOID_MIN} and minutes_since({k}) > {AVOID_MIN}"
                                             for k in releases)
    out.update({f"no_{k.lower().removeprefix('us_')}_day": f"not event({k})" for k in DAY_AVOID if k in kinds})
    return out


def _avoid_job(name: str, sdoc: dict, syms: list[str], filters: dict[str, str]) -> dict | None:
    """The job on 5Y and 10Y when it fits the run limit, else 10Y alone, else every filter as one, else None."""
    from ..research.candidates import JOB_PERIODS, MAX_RUNS
    tracks = len(syms) * len((sdoc.get("market") or {}).get("timeframes") or [])
    one = {"avoid_events": " and ".join(f"({c})" for c in filters.values())}
    for fs, periods in ((filters, JOB_PERIODS), (filters, JOB_PERIODS[-1:]), (one, JOB_PERIODS[-1:])):
        if 0 < tracks * len(periods) * (1 + 2 * len(fs)) <= MAX_RUNS:
            return {"job": "filter", "question": f"Does {name} earn more standing aside around the scheduled events "
                                                 f"(docs/EVENTS.md)?",
                    "strategies": [name], "symbols": syms, "periods": list(periods), "filters": fs}
    return None


def write_avoid_jobs(root: Path, now: datetime | None = None, cal: Calendar | None = None) -> list[str]:
    """Write (or rewrite, when the covered kinds changed) every candidate's news-avoid job; returns the ids written."""
    from ..research.candidates import _regime_versions, candidates
    from ..symbols import active_symbols, is_active
    root = Path(root)
    cal = cal if cal is not None else load_calendar(root=root)
    start, end = _period(now)
    filters = avoid_filters(covered_kinds(cal, start, end))
    if not filters:
        return []
    active = active_symbols(root)
    jdir = root / "control" / "jobs"
    written = []
    for name in sorted(_regime_versions(root, candidates(root))):     # one a family: its pin, or its newest
        fam, ver = name.split("@v")
        sdoc = yaml.safe_load((root / "strategies" / fam / f"v{ver}.tsf.yaml").read_text(encoding="utf-8")) or {}
        syms = [s for s in (sdoc.get("market") or {}).get("symbols") or [] if is_active(s, active)]
        doc = _avoid_job(name, sdoc, syms, filters)
        if doc is None:
            continue
        jid = f"{JOB_PREFIX}{fam}-v{ver}"
        p = jdir / f"{jid}.yaml"
        if p.exists():
            try:
                if (yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("filters") == doc["filters"]:
                    continue                               # the same question: never re-run for nothing
            except (OSError, yaml.YAMLError):
                pass
        why = (f"# Written by the Lab (formations/eventlab.py, the Event Lab part 3): {name} is a candidate\n"
               f"# (research/candidates.py); rewritten when the calendar covers more kinds (docs/EVENTS.md).\n")
        jdir.mkdir(parents=True, exist_ok=True)
        p.write_text(why + yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8")
        written.append(jid)
    if written:
        log.info("event lab: news-avoid jobs written %s", written)
    return written
