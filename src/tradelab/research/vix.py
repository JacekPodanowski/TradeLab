"""Cboe's volatility indexes, read once a day (I-029, owner-approved 2026-10-27; T-153 part b).

Our broker lists no VIX-like symbol (T-178), so the VIX is the one data source outside the broker the owner allowed:
Cboe's own daily history files (free, no key; research/owner/vix-free-daily-history-source.md), FRED's VIXCLS as the
VIX's backup. Beside the VIX the same files give the indexes that fit our book: VIX3M (the VIX's 3-month term), VXN
(Nasdaq-100), GVZ (gold) and OVX (crude oil). Only the daily close is kept (the VIX's rows before 1992 are flat). Stdlib
only. The `vix` indicator (strategy/indicators.py) reads the file, point in time.

    update(root, data, now)   from AT o'clock Polish time, once a day (a failed read tries again after RETRY):
                              results/data/vix.csv (one row a US trading day, merged, kept for good). The research
                              worker calls it every 10 minutes.
    fetch(url) / parse_cboe(text) / parse_fred(text) / merge(path, cols)
"""
from __future__ import annotations

import csv
import io
import json
import logging
import math
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

from ..strategy.indicators import VIX_CSV, VIX_FIELDS

log = logging.getLogger("tradelab.vix")
UTC = timezone.utc
CBOE = "https://cdn.cboe.com/api/global/us_indices/daily_prices/{name}_History.csv"
FRED = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=VIXCLS"      # the VIX's backup (the same Cboe series)
SERIES = {"vix": "VIX", "vix3m": "VIX3M", "vxn": "VXN", "gvz": "GVZ", "ovx": "OVX"}   # our column -> Cboe's file
AT = 5                           # the hour, Polish time (the US close is in; the Researcher runs at 06:00)
RETRY = timedelta(hours=1)
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
                         "Chrome/129.0 Safari/537.36", "Accept": "text/csv,*/*"}
CSV = VIX_CSV
COLS = ("date", *VIX_FIELDS)
assert set(SERIES) == set(VIX_FIELDS)


def fetch(url: str, timeout: float = 60) -> str:
    with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=timeout) as r:
        return r.read().decode("utf-8-sig")


def _num(v: str) -> str:
    """A positive close as text ("" when it isn't one: FRED's "." on a holiday, a blank)."""
    try:
        x = float(v)
    except (TypeError, ValueError):
        return ""
    return f"{x:.2f}" if math.isfinite(x) and x > 0 else ""


def _date(v: str) -> str:
    v = (v or "").strip()
    for fmt in ("%m/%d/%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(v, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return ""


def parse_cboe(text: str) -> dict[str, str]:
    """date (YYYY-MM-DD) -> the close, from a Cboe history file: `DATE,OPEN,HIGH,LOW,CLOSE` (MM/DD/YYYY) or a single
    value column (`DATE,GVZ`)."""
    out = {}
    r = csv.reader(io.StringIO(text))
    head = [h.strip().upper() for h in next(r, [])]
    if not head or head[0] != "DATE" or len(head) < 2:
        raise ValueError(f"not a Cboe history file (header {head[:5]})")
    col = head.index("CLOSE") if "CLOSE" in head else len(head) - 1
    for row in r:
        if len(row) > col and (d := _date(row[0])) and (v := _num(row[col])):
            out[d] = v
    return out


def parse_fred(text: str) -> dict[str, str]:
    """date -> the close, from FRED's `observation_date,VIXCLS` CSV (holidays are ".")."""
    out = {}
    r = csv.reader(io.StringIO(text))
    head = [h.strip().upper() for h in next(r, [])]
    if len(head) < 2 or head[-1] != "VIXCLS":
        raise ValueError(f"not FRED's VIXCLS file (header {head[:3]})")
    for row in r:
        if len(row) >= 2 and (d := _date(row[0])) and (v := _num(row[1])):
            out[d] = v
    return out


def merge(path: Path, cols: dict[str, dict[str, str]]) -> int:
    """Each column's new closes over the file's (a column not read this time keeps its old values); the row count."""
    old: dict[str, dict] = {}
    if path.exists():
        with path.open(encoding="utf-8", newline="") as f:
            old = {r["date"]: r for r in csv.DictReader(f)}
    for col, days in cols.items():
        for day, v in days.items():
            old.setdefault(day, {"date": day})[col] = v
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, extrasaction="ignore")
        w.writeheader()
        w.writerows(old[d] for d in sorted(old))
    return len(old)


def read_all(get=fetch) -> dict[str, dict[str, str]]:
    """Every series that answered: column -> {date: close}; the VIX from FRED when Cboe's file fails."""
    cols = {}
    for col, name in SERIES.items():
        try:
            cols[col] = parse_cboe(get(CBOE.format(name=name)))
        except Exception as e:                           # noqa: BLE001  a file down: the others still count
            log.warning("vix: Cboe's %s: %s", name, e)
    if not cols.get("vix"):
        try:
            cols["vix"] = parse_fred(get(FRED))
            log.info("vix: the VIX read from FRED (Cboe's file failed)")
        except Exception as e:                           # noqa: BLE001
            log.warning("vix: FRED's VIXCLS: %s", e)
            cols.pop("vix", None)
    return {c: d for c, d in cols.items() if d}


def due(data: Path, now: datetime) -> bool:
    from zoneinfo import ZoneInfo
    local = now.astimezone(ZoneInfo("Europe/Warsaw"))
    if local.hour < AT:
        return False
    try:
        st = json.loads((Path(data) / "research" / "vix.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        st = {}
    if st.get("day") == f"{local:%Y-%m-%d}":
        return False
    tried = st.get("tried")
    return not tried or now - datetime.fromisoformat(tried) >= RETRY


def update(root: Path, data: Path, now: datetime | None = None, get=None) -> bool:
    """Read the indexes once a day; True when the file was written. `get(url) -> text` for the tests."""
    from zoneinfo import ZoneInfo
    root, data, now = Path(root), Path(data), now or datetime.now(UTC)
    if not due(data, now):
        return False
    st_p = data / "research" / "vix.json"
    st_p.parent.mkdir(parents=True, exist_ok=True)
    cols = read_all(get or fetch)
    st = {"tried": now.isoformat(timespec="seconds")}
    if cols:
        n = merge(root / CSV, cols)
        log.info("vix: %d days in %s (%s)", n, CSV, " ".join(sorted(cols)))
    if "vix" in cols:                                    # the VIX missing: read again in an hour, the others kept
        st["day"] = f"{now.astimezone(ZoneInfo('Europe/Warsaw')):%Y-%m-%d}"
    st_p.write_text(json.dumps(st), encoding="utf-8")
    return bool(cols)
