"""The crowd's mood, read once a day (owner, 2026-10-12): CNN's Fear & Greed Index and the crypto one.

The Researcher (RESEARCHER.md) describes the psychology of the market in the compendium and tests its laws against
it, so the mood needs a daily history. We can't compute CNN's index ourselves (five of its seven indicators need NYSE
breadth, options, VIX and bond data we don't have), so the Lab reads it: the JSON feed behind
edition.cnn.com/markets/fear-and-greed (the index since FROM, its seven indicators' raw values over the last year,
their scores today) and alternative.me's crypto Fear & Greed (its whole history since 2018). Stdlib only.

    update(root, data, now)   from AT o'clock Polish time, once a day (a failed read tries again after RETRY):
                              results/data/sentiment.csv (one row a day, merged, kept for good) and
                              results/SENTIMENT.md (today's reading). The research worker calls it every 10 minutes.
    fetch_cnn() / fetch_crypto() / rows(cnn, crypto) / summary(cnn, crypto)
"""
from __future__ import annotations

import csv
import json
import logging
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

log = logging.getLogger("tradelab.sentiment")
UTC = timezone.utc
CNN = "https://production.dataviz.cnn.io/index/fearandgreed/graphdata/{start}"
CRYPTO = "https://api.alternative.me/fng/?limit=0&format=json"
FROM = "2021-01-01"              # the feed's history answers from here (an earlier start: a server error)
AT = 5                           # the hour, Polish time (the US close is in; the Researcher runs at 06:00)
RETRY = timedelta(hours=1)
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
                         "Chrome/129.0 Safari/537.36",
           "Accept": "application/json", "Origin": "https://edition.cnn.com", "Referer": "https://edition.cnn.com/"}
CSV = Path("results") / "data" / "sentiment.csv"
MD = Path("results") / "SENTIMENT.md"
# CNN's seven indicators: the feed's key -> our column (its raw value that day) and its name on CNN's page
INDICATORS = {
    "market_momentum_sp500": ("sp500", "market momentum: S&P 500"),
    "market_momentum_sp125": ("sp500_ma125", "market momentum: its 125-day average"),
    "stock_price_strength": ("strength", "stock price strength: net new 52-week highs, % (NYSE)"),
    "stock_price_breadth": ("breadth", "stock price breadth: McClellan Volume Summation"),
    "put_call_options": ("put_call", "put and call options: 5-day put/call ratio"),
    "market_volatility_vix": ("vix", "market volatility: VIX"),
    "market_volatility_vix_50": ("vix_ma50", "market volatility: VIX 50-day average"),
    "safe_haven_demand": ("safe_haven", "safe haven demand: 20-day stocks minus bonds, %"),
    "junk_bond_demand": ("junk_spread", "junk bond demand: junk minus investment-grade yield, %"),
}
COLS = ("date", "fear_greed", "rating", *(c for c, _ in INDICATORS.values()), "crypto", "crypto_rating")


def _get(url: str, timeout: float = 30) -> dict:
    with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def fetch_cnn(start: str = FROM) -> dict:
    return _get(CNN.format(start=start))


def fetch_crypto() -> dict:
    return _get(CRYPTO)


def _day(ms: float) -> str:
    return datetime.fromtimestamp(ms / 1000, UTC).strftime("%Y-%m-%d")


def _num(v) -> str:
    return "" if v is None else f"{float(v):.4g}" if abs(float(v)) < 1000 else f"{float(v):.2f}"


def rows(cnn: dict | None, crypto: dict | None) -> dict[str, dict]:
    """date -> one row (COLS): CNN's index and its indicators' raw values, the crypto index; a day's latest point."""
    out: dict[str, dict] = {}

    def put(day: str, **kv):
        out.setdefault(day, {"date": day}).update(kv)
    for p in ((cnn or {}).get("fear_and_greed_historical") or {}).get("data") or []:
        put(_day(p["x"]), fear_greed=_num(p["y"]), rating=str(p.get("rating", "")))
    for key, (col, _) in INDICATORS.items():
        for p in ((cnn or {}).get(key) or {}).get("data") or []:
            put(_day(p["x"]), **{col: _num(p["y"])})
    for p in (crypto or {}).get("data") or []:
        put(_day(float(p["timestamp"]) * 1000), crypto=str(p["value"]),
            crypto_rating=str(p.get("value_classification", "")).lower())
    return out


def merge(path: Path, new: dict[str, dict]) -> int:
    """The new rows over the file's (a day's newer values win, columns it lacks kept); returns the row count."""
    old = {}
    if path.exists():
        with path.open(encoding="utf-8", newline="") as f:
            old = {r["date"]: r for r in csv.DictReader(f)}
    for day, r in new.items():
        old[day] = {**old.get(day, {}), **{k: v for k, v in r.items() if v != ""}}
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, extrasaction="ignore")
        w.writeheader()
        w.writerows(old[d] for d in sorted(old))
    return len(old)


def summary(cnn: dict | None, crypto: dict | None, at: str) -> str:
    """results/SENTIMENT.md: today's reading, each indicator's score and rating, the crypto index."""
    lines = [f"# SENTIMENT · {at[:10]}", "",
             "The crowd's mood, read by the Lab once a day (research/sentiment.py): CNN's Fear & Greed Index "
             "(0 extreme fear, 100 extreme greed) and alternative.me's crypto one. History: results/data/sentiment.csv.",
             ""]
    fg = (cnn or {}).get("fear_and_greed") or {}
    if fg:
        past = " · ".join(f"{name} {float(fg[k]):.0f}" for k, name in (("previous_close", "previous close"),
                          ("previous_1_week", "1 week ago"), ("previous_1_month", "1 month ago"),
                          ("previous_1_year", "1 year ago")) if fg.get(k) is not None)
        lines += [f"**Fear & Greed: {float(fg['score']):.0f} ({fg.get('rating', '?')})** · {past}", "",
                  "| CNN indicator | score | rating |", "|---|---|---|"]
        for key, (_, name) in INDICATORS.items():
            if key in ("market_momentum_sp125", "market_volatility_vix_50"):
                continue                                 # the same score as its pair
            ind = (cnn or {}).get(key) or {}
            if "score" in ind:
                lines.append(f"| {name.split(':')[0]} | {float(ind['score']):.0f} | {ind.get('rating', '?')} |")
        lines.append("")
    else:
        lines += ["**Fear & Greed:** not read (CNN's feed did not answer)", ""]
    c = ((crypto or {}).get("data") or [None])[0]
    lines.append(f"**Crypto Fear & Greed: {c['value']} ({str(c.get('value_classification', '?')).lower()})**" if c
                 else "**Crypto Fear & Greed:** not read (alternative.me did not answer)")
    return "\n".join(lines) + "\n"


def due(root: Path, data: Path, now: datetime) -> bool:
    from zoneinfo import ZoneInfo
    local = now.astimezone(ZoneInfo("Europe/Warsaw"))
    if local.hour < AT:
        return False
    try:
        st = json.loads((Path(data) / "research" / "sentiment.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        st = {}
    if st.get("day") == f"{local:%Y-%m-%d}":
        return False
    tried = st.get("tried")
    return not tried or now - datetime.fromisoformat(tried) >= RETRY


def update(root: Path, data: Path, now: datetime | None = None, fetch=None) -> bool:
    """Read both indexes once a day; True when the files were written. `fetch` = (cnn, crypto) for the tests."""
    from zoneinfo import ZoneInfo
    root, data, now = Path(root), Path(data), now or datetime.now(UTC)
    if not due(root, data, now):
        return False
    st_p = data / "research" / "sentiment.json"
    st_p.parent.mkdir(parents=True, exist_ok=True)
    cnn = crypto = None
    get_cnn, get_crypto = fetch or (fetch_cnn, fetch_crypto)
    try:
        cnn = get_cnn()
    except Exception as e:                               # noqa: BLE001  a site down: try again later
        log.warning("sentiment: CNN's Fear & Greed: %s", e)
    try:
        crypto = get_crypto()
    except Exception as e:                               # noqa: BLE001
        log.warning("sentiment: the crypto Fear & Greed: %s", e)
    st = {"tried": now.isoformat(timespec="seconds")}
    if cnn is None and crypto is None:
        st_p.write_text(json.dumps(st), encoding="utf-8")
        return False
    n = merge(root / CSV, rows(cnn, crypto))
    (root / MD).write_text(summary(cnn, crypto, now.isoformat()), encoding="utf-8")
    if cnn is not None:                                  # CNN missing: read again in an hour, the crypto row kept
        st["day"] = f"{now.astimezone(ZoneInfo('Europe/Warsaw')):%Y-%m-%d}"
    st_p.write_text(json.dumps(st), encoding="utf-8")
    log.info("sentiment: %d days in %s", n, CSV)
    return True
