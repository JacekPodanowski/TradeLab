"""FINDINGS the reports list: flags (codes in docs/REPORTS.md) and the REVIEW items that need a decision.

Flags describe the current state; the BRIEF compares them with the previous run to find the new ones.
Every threshold follows docs/EVOLUTION.md: nothing is concluded below 100 trades, except retirement, which
looks at the upper end of the 90% interval from 30 trades on (retiring a loser early is the safe direction).
"""
from __future__ import annotations

from datetime import timedelta

from .clean import ts
from .health import GAP_E_MIN_S
from .metrics import Model
from .stats import MIN_TRADES, RETIRE_MIN

DECAY_MIN = 60                   # W-DECAY once E30 is at most half of the sample
SLIP_MIN, SLIP_X = 10, 2.0       # W-SLIP: ≥ 10 recorded fills in 30 days, mean slippage > 2x the model's
COST_MIN, COST_X = 20, 1.5       # W-COST: ≥ 20 trades, median recorded spread > 1.5x config/costs.yaml
SPREAD_MIN, SPREAD_SHARE = 10, 0.30
LOWN_DAYS, LOWN_N = 10, 10


def _r(x) -> str:
    return "—" if x is None else f"{x:+.2f}".replace("+-", "-")


def retire_reason(s: dict) -> str | None:
    """The evolver's retirement rule, the gate commit.retire (control/evidence.yaml): from 30 trades the
    always-valid 90% sequence of E entirely below 0, or the drawdown limit. The same gate decides, so the flag
    and the evolver never disagree."""
    from ..evidence import Sample, gate
    if not s.get("n"):
        return None
    smp = Sample.measured(s["n"], s.get("e"), s.get("se"), s.get("days") or s["n"], s.get("sd"), s.get("max_dd_r"))
    v = gate("commit.retire").test(smp, record=False)
    return v.why if v else None


def flags(m: Model, decisions: list[dict], events: list[dict], registry: list[dict]) -> list[dict]:
    out = []

    def add(code, item, detail, severity="warn"):
        out.append({"code": code, "item": item, "detail": detail, "severity": severity})

    for v, s in sorted(m.variants.items()):
        if s["status"] == "retired":
            continue
        if why := retire_reason(s):
            add("RETIRE?", v, why)
        if s["n"] >= DECAY_MIN and s["e30"] is not None and s["ci_lo"] is not None and s["e30"] < s["ci_lo"]:
            add("W-DECAY", v, f"E30 {_r(s['e30'])} < CI low {_r(s['ci_lo'])}")
    for c in m.costs:
        if c["slip_n"] >= SLIP_MIN and c["slip_model"] and c["slip"] is not None and c["slip"] > SLIP_X * c["slip_model"]:
            add("W-SLIP", c["symbol"], f"slippage {c['slip']:.5g} avg ({c['slip'] / c['slip_model']:.1f}x the cost model)")
        if c["n"] >= COST_MIN and c["spread_model"] and c["spread"] is not None and c["spread"] > COST_X * c["spread_model"]:
            add("W-COST", c["symbol"], f"spread {c['spread']:.5g} median vs {c['spread_model']:.5g} in config/costs.yaml "
                                       f"({c['spread'] / c['spread_model']:.1f}x)")
    since = m.now - timedelta(days=7)
    signals: dict[str, list[str]] = {}
    for d in decisions:
        if "sl" in d and d.get("strategy") and ts(d["time"]) >= since:     # a signal that reached the order checks
            signals.setdefault(d["strategy"], []).append(str(d.get("outcome")))
    for v, outs in sorted(signals.items()):
        n_sp = outs.count("SPREAD")
        if len(outs) >= SPREAD_MIN and n_sp / len(outs) > SPREAD_SHARE:
            add("W-SPREAD", v, f"spread filter blocked {n_sp}/{len(outs)} signals in 7 days")
    first_seen: dict[str, str] = {}
    for r in registry:
        first_seen[r["strategy"]] = min(first_seen.get(r["strategy"], r["first_seen"]), r["first_seen"])
    for v, t0 in sorted(first_seen.items()):
        n = m.variants.get(v, {}).get("n", 0)
        if (m.now - ts(t0)).days >= LOWN_DAYS and n < LOWN_N:
            add("W-LOWN", v, f"{n} trades in {(m.now - ts(t0)).days} days")
    for fam, meta in sorted(m.library.items()):
        archived = {str(x) for x in (m.portfolio.get(fam) or {}).get("prune") or []} - \
            {str(x) for x in (m.portfolio.get(fam) or {}).get("retired") or []}     # NOTE T-06: retired versions count in the cap
        used = sum(1 for v in meta["versions"] if f"v{v}" not in archived)
        if used >= m.cap_max:
            add("W-CAP", fam, f"{used}/{m.cap_max} versions: prune before the evolver can add one")
    for g in m.health.get("gaps") or []:
        if g["duration_s"] >= GAP_E_MIN_S and ts(g["start"]) >= m.now - timedelta(hours=24):
            h, mi = divmod(g["duration_s"] // 60, 60)
            add("E-GAP", g["start"][5:16].replace("T", " "), f"offline {h}h{mi:02d}m, {g['positions']} positions, {g['handled']}",
                "error")
    recon = [e for e in events if e.get("code") in ("STOPS_MISSING_CLOSED", "STOPS_RESENT")
             and ts(e["time"]) >= m.now - timedelta(hours=24)]
    if recon:
        add("E-RECON", f"{len(recon)} positions", "stops missing at the broker: re-sent or closed (HEALTH.md)", "error")
    for h in m.hash_changed:
        add("E-HASH", h["strategy"], f"file changed after {h['traded']} trades: its numbers would mix two strategies",
            "error")
    if m.dropped.get("manual"):
        add("W-MANUAL", f"{m.dropped['manual']} trades", "closed trades without a strategy version (not counted)")
    return out


def _active(fam: str, v: int, portfolio: dict) -> bool:
    entry = portfolio.get(fam) or {}
    return f"v{v}" not in {str(x) for x in entry.get("prune") or []}


def near(m: Model) -> list[str]:
    """Thresholds a few trades away: the retirement check at 30 trades for losers, the 100-trade evidence line."""
    out = []
    for v, s in sorted(m.variants.items(), key=lambda kv: -kv[1]["n"]):
        if s["status"] == "retired":
            continue
        if RETIRE_MIN - 5 <= s["n"] < RETIRE_MIN and s["e"] < 0:
            out.append(f"{v} RETIRE-CHECK ~{RETIRE_MIN - s['n']}tr")
        elif MIN_TRADES - 10 <= s["n"] < MIN_TRADES:
            out.append(f"{v} N100 ~{MIN_TRADES - s['n']}tr")
    return out


def review(m: Model) -> list[dict]:
    """Items that need the owner or the Executor: each with a recommendation (keep / pin / prune)."""
    items = []
    retire = {v for v, s in m.variants.items() if s["status"] != "retired" and retire_reason(s)}
    for fam in sorted({m.variants[v]["family"] for v in retire}):
        active = [v for v, s in m.variants.items() if s["family"] == fam and s["status"] != "retired"]
        if active and set(active) <= retire and len(active) > 1:
            items.append({"id": f"{fam}-family", "title": f"{fam}: every active version meets the retirement rule",
                          "reason": "; ".join(f"{v} {retire_reason(m.variants[v])}" for v in sorted(active)),
                          "recommended": "prune", "target": {"family": fam, "version": None}})
            retire -= set(active)
    for v in sorted(retire):
        s = m.variants[v]
        items.append({"id": f"retire-{s['family']}-v{s['version']}", "title": f"{v}: the retirement rule is met",
                      "reason": f"E {_r(s['e'])}R, {retire_reason(s)}.", "recommended": "prune",
                      "target": {"family": s["family"], "version": s["version"]}})
    for fam, meta in sorted(m.library.items()):
        active = [v for v in meta["versions"] if _active(fam, v, m.portfolio)]
        if len(active) >= m.cap_max:
            scored = [(m.variants.get(f"{fam}@v{v}", {}).get("e") or 0.0, v) for v in active]
            worst = min(scored)[1]
            items.append({"id": f"cap-{fam}", "title": f"{fam}: version cap {len(active)}/{m.cap_max} reached",
                          "reason": f"prune the weakest (v{worst}) so the family can evolve again", "recommended": "prune",
                          "target": {"family": fam, "version": worst}})
    for it in items:
        it["decision"] = decided(it["target"], m.portfolio)
    return items


def decided(target: dict, portfolio: dict) -> str | None:
    """What control/portfolio.yaml already says about the item (the owner's or the Executor's decision)."""
    entry = portfolio.get(target["family"]) or {}
    if target.get("version") is None:
        return "prune" if entry.get("enabled") is False else None
    tag = f"v{target['version']}"
    if tag in {str(x) for x in entry.get("prune") or []}:
        return "prune"
    if tag in {str(x) for x in entry.get("pin") or []}:
        return "pin"
    return None

