"""The execution job (T-159; the Execution Lab, IDEAS.md D-03 parts 3 and 5): does a version pay less with a smarter
entry order, and what does it lose to the trades a limit misses?

    job: execution
    strategies: [index_orb@v2]
    periods: [3Y, 5Y, 10Y]
    orders: {offset_ticks: [0, 2], wait_bars: [1, 3], then: [market, skip]}     # optional: this grid is the default

Each run is the version with its own (market) entry, `base`, or a variant whose every entry is a limit at the signal
price (strategy/orders.py, T-158): `offset_ticks` points better than what the market order would pay, waiting
`wait_bars` bars, then a market order at the next open (`then: market`) or no trade (`skip`). The variants are the
grid's product, named `limit <k>t <n>b <then>`; each is a trial counted for the evolver's FDR like a sweep's
(data/research/jobs/variants.jsonl), keeps its daily R on the luck periods, and carries its swing score.

The runs keep each trade's signal bar (`backtest(twin=True)`), so a variant's trades pair with the version's by
signal (`results`): per variant and period, the R saved a trade on the signals both took (the limit's better price,
or the market fallback's later one), and the base's R on the signals the variant never traded (`missed`: the limit
was never traded through and `then: skip`, or a position from an earlier fill blocked it). A limit that saves a
little on most trades but misses the best breakouts loses; the swing score against the base's decides, and only the
better-version switch (its placebo and 3x slippage) ever makes a winner a version: a version with such an entry can't
trade until the Trader places it (T-160).

results/EXECUTION.md (`report`, rewritten when an execution job closes): per version the costs it pays now (the
model's round trip in R a trade, and the demo's measured market-entry slippage from results/data/costs_measured.csv,
T-157) and the best entry of its last execution job.
"""
from __future__ import annotations

import copy
import csv
import itertools
import math
import os
import statistics
from datetime import datetime, timezone
from pathlib import Path

UTC = timezone.utc
DEFAULT = {"offset_ticks": [0, 2], "wait_bars": [1, 3], "then": ["market", "skip"]}
BOUNDS = {"offset_ticks": (0, 50), "wait_bars": (1, 20)}
MIN_TRADES = 100


class ExecutionError(ValueError):
    """The execution job can't run as written; the message is the reason (jobs.JobError wraps it)."""


# ---------------- the variants ----------------
def grid(orders) -> list[dict]:
    """The `orders:` grid (or the default) as a list of {offset_ticks, wait_bars, then}."""
    spec = DEFAULT if orders is None else orders
    if not isinstance(spec, dict) or not spec:
        raise ExecutionError("orders: {offset_ticks: [..], wait_bars: [..], then: [market, skip]}")
    bad = sorted(set(spec) - set(DEFAULT))
    if bad:
        raise ExecutionError(f"orders: unknown {', '.join(bad)} (allowed: {', '.join(DEFAULT)})")
    axes = {}
    for k in DEFAULT:
        vals = spec.get(k, DEFAULT[k])
        vals = list(dict.fromkeys(vals if isinstance(vals, list) else [vals]))
        if not vals:
            raise ExecutionError(f"orders: {k}: at least one value")
        for v in vals:
            if k == "then":
                if v not in ("market", "skip"):
                    raise ExecutionError(f"orders: then: market or skip, not {v!r}")
            elif isinstance(v, bool) or not isinstance(v, int) or not BOUNDS[k][0] <= v <= BOUNDS[k][1]:
                raise ExecutionError(f"orders: {k}: whole numbers from {BOUNDS[k][0]} to {BOUNDS[k][1]}, not {v!r}")
        axes[k] = vals
    return [dict(zip(axes, combo)) for combo in itertools.product(*axes.values())]


def label(order: dict) -> str:
    return f"limit {order['offset_ticks']}t {order['wait_bars']}b {order['then']}"


def entry_doc(sdoc: dict, order: dict) -> dict:
    """The version with every entry a limit at the signal price (`order`), in the base and every override that sets
    `open`; everything else (triggers, filters, stop, target, exits) as it is."""
    d = copy.deepcopy(sdoc)

    def put(op) -> None:
        if not isinstance(op, dict):
            return
        for side in ("long", "short"):
            if isinstance(op.get(side), dict):
                op[side]["order"] = {"type": "limit", **order}
    put(d.get("open"))
    for over in (d.get("overrides") or {}).values():
        if isinstance(over, dict):
            put(over.get("open"))
    return d


def variants(name: str, sdoc: dict, orders, symbol: str, tf: str) -> dict[str, dict]:
    """base and one variant per grid point. Refused: a version whose own entry isn't a market order (a stop or a
    priced limit is a different signal, not a cheaper fill of the same one), a mirrored side, a python on_bar."""
    from ..strategy.engine import Track
    from ..strategy.orders import entry_orders
    from ..strategy.spec import SpecError
    if "def on_bar" in str(sdoc.get("python") or ""):
        raise ExecutionError(f"{name}: python on_bar emits its own entries; their orders can't be swapped")
    opens = [sdoc.get("open")] + [o.get("open") for o in (sdoc.get("overrides") or {}).values() if isinstance(o, dict)]
    for op in opens:
        for side in ("long", "short"):
            x = (op or {}).get(side) if isinstance(op, dict) else None
            if not isinstance(x, dict):
                continue
            if x.get("mirror_of"):
                raise ExecutionError(f"{name}: a mirror_of side can't take a limit entry; write both sides out first")
            kind = (x.get("order") or {}).get("type", "market")
            if kind != "market":
                raise ExecutionError(f"{name}: its {side} entry is a {kind} order already; the execution job swaps "
                                     "market entries only")
    out = {"base": sdoc}
    for order in grid(orders):
        d = entry_doc(sdoc, order)
        if not d.get("python"):                               # compile it now: refused here, not in 100 runs
            try:
                entry_orders(d, Track(d, symbol, tf), passive_ok=True)
            except (SpecError, ValueError, KeyError, TypeError) as e:
                raise ExecutionError(f"{name} with {label(order)}: {e}") from None
        out[label(order)] = d
    return out


# ---------------- pairing by signal ----------------
def trade_log(s: dict) -> list[list]:
    """[signal bar, side, R] of every trade in a run's summary (a `backtest(twin=True)` one)."""
    fields = s.get("trade_fields") or []
    if "signal" not in fields:
        return []
    k = fields.index("signal")
    return [[t[k], t[2], t[3]] for t in s.get("trade_log") or [] if len(t) > k]


def _mean(xs: list[float]) -> tuple[float | None, float | None]:
    from ..analyzer.stats import Z
    if not xs:
        return None, None
    m = sum(xs) / len(xs)
    return m, (Z * statistics.stdev(xs) / math.sqrt(len(xs)) if len(xs) >= 2 else None)


def compare(job, runs: dict, strategy: str, variant: str, period: str) -> dict:
    """A variant against the version, its tracks pooled: the signals both traded (`paired`, the R saved a trade:
    variant R - base R), the version's trades whose signal the variant never traded (`missed`, their base R), the
    variant's trades the version didn't take (`extra`), and its `limits` filled / turned to market / missed (the
    engine's tally: a limit missed with `then: skip`)."""
    saved, missed, extra = [], [], []
    count = {"filled": 0, "to_market": 0, "missed": 0}
    for sym, tf in dict.fromkeys((r.symbol, r.tf) for r in job.runs if r.strategy == strategy and r.period == period):
        b = runs.get(f"{strategy}|base|{sym}|{tf}|{period}") or {}
        v = runs.get(f"{strategy}|{variant}|{sym}|{tf}|{period}") or {}
        if "error" in b or "error" in v:
            continue
        base = {(x[0], x[1]): x[2] for x in b.get("log") or []}
        mine = {(x[0], x[1]): x[2] for x in v.get("log") or []}
        saved += [mine[k] - r for k, r in base.items() if k in mine]
        missed += [r for k, r in base.items() if k not in mine]
        extra += [r for k, r in mine.items() if k not in base]
        for k in count:
            count[k] += int((v.get("passive") or {}).get(k) or 0)
    sm, sh = _mean(saved)
    mm, mh = _mean(missed)
    em, _ = _mean(extra)
    rnd = lambda x: None if x is None else round(x, 4)      # noqa: E731
    return {"paired": len(saved), "saved": rnd(sm), "saved_half": rnd(sh), "missed": len(missed),
            "missed_mean": rnd(mm), "missed_half": rnd(mh), "extra": len(extra), "extra_mean": rnd(em),
            "limits": count}


def results(job, rec: dict) -> list[dict]:
    """One row per strategy x variant x period (the base first): the pooled trades, R and mean ±90%, the swing score;
    the base's model cost a trade in R (what it pays now: a variant's limit fills pay no slippage, so the model's
    round trip isn't its cost), and for a variant its comparison with the base (compare)."""
    from .jobs import _ci, _pool
    rows = []
    scores = rec.get("scores") or {}
    for strategy, variant, period in dict.fromkeys((r.strategy, r.variant, r.period) for r in job.runs):
        parts = [rec["runs"].get(r.key) or {"error": "missing"} for r in job.runs
                 if (r.strategy, r.variant, r.period) == (strategy, variant, period)]
        p = _pool(parts)
        mean, half = _ci(p) if p["trades"] else (None, None)
        ok = [x for x in parts if "error" not in x and x.get("trades")]
        cost = (sum((x.get("cost_r") or 0.0) * x["trades"] for x in ok) / p["trades"]
                if p["trades"] and variant == "base" else None)
        row = {"strategy": strategy, "variant": variant, "period": period, "trades": p["trades"],
               "r": round(p["r"], 4), "mean": None if mean is None else round(mean, 4),
               "half": None if half is None else round(half, 4), "cost_r": None if cost is None else round(cost, 4),
               "score": scores.get(f"{strategy}|{variant}|{period}"),
               "symbols": sorted({r.symbol for r in job.runs if r.strategy == strategy})}
        if variant != "base":
            row.update(compare(job, rec["runs"], strategy, variant, period))
        rows.append(row)
    return rows


def best(rows: list[dict]) -> dict[str, dict]:
    """{strategy: the variant whose swing score beats the base's in every period, on >= 100 trades and a total above
    0 in each (the switch rule's floor), with the largest smallest gain}, or {"variant": None} when none does. A
    screen for a new version, never a switch."""
    out = {}
    for strategy in dict.fromkeys(r["strategy"] for r in rows):
        mine = [r for r in rows if r["strategy"] == strategy]
        base = {r["period"]: r for r in mine if r["variant"] == "base"}
        pick, gain = None, None
        for v in dict.fromkeys(r["variant"] for r in mine if r["variant"] != "base"):
            vs = {r["period"]: r for r in mine if r["variant"] == v}
            gains = []
            for per, b in base.items():
                x = vs.get(per)
                if (not x or x["score"] is None or b["score"] is None or x["trades"] < MIN_TRADES
                        or x["r"] <= 0 or x["score"] <= b["score"]):
                    gains = None
                    break
                gains.append(x["score"] - b["score"])
            if gains and (gain is None or min(gains) > gain):
                pick, gain = v, min(gains)
        out[strategy] = {"variant": pick, "gain": None if gain is None else round(gain, 2)}
    return out


# ---------------- results/EXECUTION.md ----------------
def measured(root: Path) -> dict[str, dict]:
    """{symbol: the demo's market-entry slippage, all hours: n, median, model, x_model} (results/data/costs_measured.csv,
    analyzer/costs.py); {} when it isn't there yet."""
    out = {}
    try:
        with (Path(root) / "results" / "data" / "costs_measured.csv").open(encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                if row.get("kind") == "slippage" and row.get("type") == "market" and row.get("hour") == "all":
                    out[row["symbol"]] = {k: row.get(k) or "" for k in ("n", "median", "model", "x_model")}
    except OSError:
        pass
    return out


def _num(x, fmt: str = "+.3f") -> str:
    return "-" if x is None else format(x, fmt)


def report(root: Path, data: Path) -> Path:
    """results/EXECUTION.md from every answered execution job (data/research/jobs/state.json), newest first."""
    from .jobs import load_state
    st = load_state(data)
    done = sorted(((k, v) for k, v in st.items() if v.get("kind") == "execution" and v.get("state") == "done"
                   and v.get("execution")), key=lambda kv: kv[1].get("finished_at") or "", reverse=True)
    slip = measured(root)
    now = datetime.now(UTC)
    lines = [f"# EXECUTION {now:%Y-%m-%dT%H:%MZ} (the Execution Lab: what each version pays, and with which entry it "
             "would pay less)", "",
             "From the answered `job: execution` files (research/execution.py; docs/RESEARCH.md → Research jobs). "
             "`cost` = the model's round trip a trade in R (config/costs.yaml); `demo slip` = the demo's measured "
             "market-entry slippage against the model (results/COSTS.md, n < 30 descriptive). A variant is the "
             "version with every entry a limit at the signal price (`limit <k>t <n>b <then>`: k points better, "
             "waiting n bars, then market or skip). `saved` = the R a trade the limit saves on the signals both "
             "took; `missed` = the version's mean R on the signals the variant never traded (often the best "
             "breakouts). **best** = the variant whose swing score beats the version's in every period: a "
             "candidate for a new version, which only the better-version switch (placebo, 3x slippage) makes one; "
             "it trades only once the Trader places such entries (T-160).", ""]
    if not done:
        lines.append("No execution job answered yet.")
    seen = set()
    for jid, rec in done:
        rows, picks = rec["execution"].get("rows") or [], rec["execution"].get("best") or {}
        for strategy in dict.fromkeys(r["strategy"] for r in rows):
            if strategy in seen:                                    # its newest job only
                continue
            seen.add(strategy)
            mine = [r for r in rows if r["strategy"] == strategy]
            syms = mine[0].get("symbols") or []
            demo = "; ".join(f"{s} {slip[s]['median']} vs {slip[s]['model']} (x{float(slip[s]['x_model']):.2f}, "
                             f"n {slip[s]['n']})" if slip.get(s, {}).get("x_model") else f"{s} -" for s in syms)
            pick = picks.get(strategy) or {}
            lines += [f"## {strategy} (job {jid}, {(rec.get('finished_at') or '')[:10]})",
                      f"demo slip (market entries): {demo or '-'}",
                      "best: " + (f"**{pick['variant']}** (score +{pick['gain']:.2f} or more in every period)"
                                  if pick.get("variant") else "none beats its own entry in every period"),
                      "", "| entry | period | N | mean R/tr ±90% | cost R/tr | score | paired | saved R/tr ±90% | "
                          "missed (mean R) | filled / to market / missed |",
                      "|---|---|---|---|---|---|---|---|---|---|"]
            for r in mine:
                mean = "-" if r["mean"] is None else f"{r['mean']:+.3f}" + (f" ±{r['half']:.3f}" if r["half"] is not None else "")
                if r["variant"] == "base":
                    tail = "- | - | - | -"
                else:
                    saved = "-" if r["saved"] is None else f"{r['saved']:+.3f}" + (
                        f" ±{r['saved_half']:.3f}" if r["saved_half"] is not None else "")
                    lim = r.get("limits") or {}
                    tail = (f"{r['paired']} | {saved} | {r['missed']} ({_num(r['missed_mean'])}) | "
                            f"{lim.get('filled', 0)} / {lim.get('to_market', 0)} / {lim.get('missed', 0)}")
                lines.append(f"| {'own (market)' if r['variant'] == 'base' else r['variant']} | {r['period']} | "
                             f"{r['trades']} | {mean} | {_num(r['cost_r'])} | "
                             f"{_num(r['score'], '+.2f')} | {tail} |")
            lines.append("")
    p = Path(root) / "results" / "EXECUTION.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    os.replace(tmp, p)
    return p
