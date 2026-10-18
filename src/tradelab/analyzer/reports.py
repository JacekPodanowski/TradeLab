"""REPORT: the Model -> results/*.md and results/data/*.csv (docs/REPORTS.md is the spec).

Fixed line prefixes and column sets, R to 2 decimals, % whole, UTC, codes not sentences, only exceptions,
pointers not copies. Every file has a line budget (BUDGET); a table is cut to fit, with a pointer to the CSV
that has all rows. Money: on the demo account equity and P/L are shown in money too, with the base (the demo's start
equity) stated (owner, 2026-09-30); on a live account results/ shows % change and R only, since it goes to git.
"""
from __future__ import annotations

import csv
import io
import json
from datetime import datetime, timedelta

from . import evidence as evidence_report
from . import evolution
from . import jobs as jobs_report
from .clean import iso, ts
from .flags import near, retire_reason
from .metrics import Model
from .stats import MIN_TRADES, verdict

BUDGET = {"BRIEF.md": 60, "SUMMARY.md": 120, "REVIEW.md": 80, "HEALTH.md": 80, "family": 80}
ST = {"champion": "★", "challenger": "◆", "retired": "✕"}
LEADER_MIN_N = 10


def r2(x, d: int = 2) -> str:
    if x is None:
        return "-"
    s = f"{x:+.{d}f}"
    return "0.00"[: d + 2] if s in (f"+{0:.{d}f}", f"-{0:.{d}f}") else s


def pct(x) -> str:
    return "-" if x is None else f"{x:.0f}"


def ci(s: dict) -> str:
    return "-" if s.get("ci_lo") is None else f"{r2(s['ci_lo'])}..{r2(s['ci_hi'])}"


def ev(s: dict) -> str:
    """The verdict column: no verdict below 100 trades (docs/EVOLUTION.md)."""
    return f"n<{MIN_TRADES}" if s["n"] < MIN_TRADES else verdict(s)


def dur(seconds: float) -> str:
    h, m = divmod(int(round(seconds / 60)), 60)
    return f"{h}h{m:02d}m"


def hm(s: str | None) -> str:
    return "-" if not s else s[5:16].replace("T", " ")


def table(head: list[str], rows: list[list], limit: int, more: str) -> list[str]:
    out = ["|" + "|".join(head) + "|"]
    for r in rows[:limit]:
        out.append("|" + "|".join(str(c) for c in r) + "|")
    if len(rows) > limit:
        out.append(f"(+{len(rows) - limit} more → {more})")
    return out


def fit(lines: list[str], budget: int, name: str) -> str:
    if len(lines) > budget:                          # never over budget: the tables are cut above, this is the net
        lines = lines[: budget - 1] + [f"(cut at {budget} lines → data/)"]
    return "\n".join(lines) + "\n"


def equity_change(eq_rows: list[dict], since: datetime) -> float | None:
    vals = [(ts(r["time"]), r.get("equity") if r.get("equity") is not None else r.get("balance")) for r in eq_rows]
    vals = [(t, v) for t, v in vals if v]
    if not vals:
        return None
    before = [v for t, v in vals if t <= since] or [vals[0][1]]
    return 100.0 * (vals[-1][1] / before[-1] - 1)


def money(x: float | None, signed: bool = False) -> str:
    if x is None:
        return "-"
    return f"{x:+,.0f}" if signed else f"{x:,.0f}"


def demo_money(m: Model, eq_rows: list[dict]) -> tuple[float, float] | None:
    """(equity now, base = the first recorded equity) on the demo account; None on live (no money in git)."""
    if m.mode != "demo":
        return None
    vals = [r.get("equity") if r.get("equity") is not None else r.get("balance") for r in eq_rows]
    vals = [v for v in vals if v]
    return (vals[-1], vals[0]) if vals else None


def drawdown_pct(eq_rows: list[dict]) -> float | None:
    vals = [r.get("equity") if r.get("equity") is not None else r.get("balance") for r in eq_rows]
    vals = [v for v in vals if v]
    return 100.0 * (1 - vals[-1] / max(vals)) if vals else None


# ---------------- BRIEF (every 4 h) ----------------
def brief(m: Model, window: tuple[datetime, datetime], need: list[str], new_flags: list[dict], eq_rows: list[dict],
          kill_dd: float | None, jobs: dict) -> str:
    a, b = window
    win = [t for t in m.trades if a < t["t_out"] <= b]
    status = "error" if any(f["code"].startswith("E-") for f in m.flags) else \
        "warn" if any(f["code"].startswith("W-") for f in m.flags) else "ok"
    open_risk = m.overview.get("open_risk_pct")
    dd = drawdown_pct(eq_rows)
    mon = demo_money(m, eq_rows)
    eq = (f"eq {money(mon[0])} ({r2(equity_change(eq_rows, a))}% 4h, {money(mon[0] - mon[1], True)} since start; base "
          f"{money(mon[1])} demo)") if mon else         f"eq {r2(equity_change(eq_rows, a))}% 4h, {r2(equity_change(eq_rows, m.now - timedelta(days=36500)))}% since start"
    risk_usd = f" ({money(m.overview.get('open_risk_usd'))})" if mon and m.overview.get("open_risk_usd") is not None else ""
    lines = [f"# BRIEF {b:%Y-%m-%dT%H:%MZ} | window {a:%H:%M}→{b:%H:%M} | {m.mode.upper()}",
             f"STATUS  {status} | {eq}"
             f" | open {len(m.open)} pos, risk {'-' if open_risk is None else f'{open_risk:.2f}'}%{risk_usd} | kill-DD "
             f"{'-' if dd is None else f'{dd:.1f}'}/{'-' if kill_dd is None else f'{kill_dd:g}'}%",
             f"NEEDS_ACTION {'yes' if need else 'no'}"]
    lines += [f"WHY {i} {w}" for i, w in enumerate(need, 1)]
    wins = sum(1 for t in win if t["r"] > 0)
    costs = [t["cost_r"] for t in win if t["cost_r"] is not None]
    lines.append(f"Δ4h     trades {len(win)} | R {r2(sum(t['r'] for t in win))}"
                 + (f" | P/L {money(sum(t['pnl'] or 0.0 for t in win), True)}" if mon else "")
                 + f" | W/L {wins}/{len(win) - wins} | cost {f'{sum(costs) / len(costs):.2f}R/tr' if costs else '-'}")
    tracks: dict = {}
    for t in win:
        k = f"{t['variant']} {t['symbol']}@{t['tf']}"
        tracks[k] = tracks.get(k, 0.0) + t["r"]
    best = sorted(((v, k) for k, v in tracks.items() if v > 0), reverse=True)[:3]
    worst = sorted((v, k) for k, v in tracks.items() if v < 0)[:3]
    lines.append("BEST    " + (" | ".join(f"{k} {r2(v, 1)}" for v, k in best) or "-"))
    lines.append("WORST   " + (" | ".join(f"{k} {r2(v, 1)}" for v, k in worst) or "-"))
    lines.append("NEAR    " + (" | ".join(near(m)[:4]) or "-"))
    tfs: dict = {}
    for t in win:
        tfs[t["tf"]] = tfs.get(t["tf"], 0.0) + t["r"]
    lines.append("TF      " + (f"best {max(tfs, key=tfs.get)} {r2(max(tfs.values()), 1)} | worst {min(tfs, key=tfs.get)} "
                               f"{r2(min(tfs.values()), 1)}" if tfs else "-"))
    old = [f for f in m.flags if f not in new_flags]
    lines.append("FLAGS   new " + (", ".join(f"{f['code']}:{f['item']}" for f in new_flags[:6]) or "-")
                 + " | open " + (", ".join(f"{f['code']}:{f['item']}" for f in old[:6]) or "-")
                 + (f" (+{len(m.flags) - 12} more → SUMMARY.md#flags)" if len(m.flags) > 12 else ""))
    lines.append(evolution.brief_line(getattr(m, "evolution", None), a, b))     # NOTE T-06
    lines.append(jobs_report.brief_line(jobs))                                  # NOTE T-07: jobs, waiting, refused
    if jobs.get("forms"):
        lines.append(jobs["forms"])                                             # NOTE T-08: the Formationer's line
    if jobs.get("evidence"):
        lines.append(jobs["evidence"])                                          # NOTE T-19: the evidence system
    if jobs.get("invert"):
        lines.append(jobs["invert"])                                            # NOTE T-22: invert candidates
    hw = m.health.get("window") or {}
    lines.append(f"HEALTH  gaps {len(hw.get('gaps') or [])} | reconnects {hw.get('reconnects') or 0} | errors "
                 f"{sum(e['count'] for e in hw.get('errors') or [])}")
    last = m.health.get("window_end")
    lines.append(f"DATA    last Trader row {hm(last)} | trades {len(m.trades)} | open {len(m.open)}"
                 + "".join(f" | dropped {k} {v}" for k, v in m.dropped.items() if v))
    return fit(lines, BUDGET["BRIEF.md"], "BRIEF.md")


# ---------------- SUMMARY (nightly) ----------------
def summary(m: Model, eq_rows: list[dict]) -> str:
    h = m.health
    up = h.get("uptime_pct")
    week = m.now.isocalendar()
    open_risk = m.overview.get("open_risk_pct")
    mon = demo_money(m, eq_rows)
    eq = (f"eq {money(mon[0])} ({r2(equity_change(eq_rows, m.now - timedelta(days=7)))}% 7d, {money(mon[0] - mon[1], True)} since start;"
          f" base {money(mon[1])} demo)") if mon else f"eq {r2(equity_change(eq_rows, m.now - timedelta(days=7)))}% 7d"
    lines = [f"# SUMMARY {m.now:%Y-%m-%d} W{week[1]:02d} | {m.mode.upper()} | {eq}"
             f" | open risk {'-' if open_risk is None else f'{open_risk:.2f}'}% | up {'-' if up is None else f'{up:.1f}'}%",
             "LEGEND N=trades WR=win% E=avg R/trade CI=90% CI of E, clustered by exit day PF=profit factor DD=max DD in R",
             f"       E30=last 30 trades cost=spread+slippage+commission in R ★=champion ◆=challenger ✕=retired "
             f"v=verdict (FAV/AVOID/OPEN; n<{MIN_TRADES}: none yet)", "",
             f"## LEADERBOARD (live {m.mode}, sorted by E, N≥{LEADER_MIN_N})"]
    board = sorted((s for s in m.variants.values() if s["n"] >= LEADER_MIN_N), key=lambda s: -s["e"])
    rows = [[s["variant"], ST[s["status"]], s["n"], pct(s["win_rate"]), r2(s["e"]), ci(s),
             "-" if s["pf"] is None else f"{s['pf']:.1f}", f"{s['max_dd_r']:.1f}", r2(s["e30"]),
             "-" if s["cost_r"] is None else f"{s['cost_r']:.2f}", ev(s)] for s in board]
    lines += table(["variant", "st", "N", "WR", "E", "CI", "PF", "DD", "E30", "cost R", "v"], rows, 35, "data/variants.csv")
    hidden = sum(1 for s in m.variants.values() if s["n"] < LEADER_MIN_N)
    if hidden:
        lines.append(f"(N<{LEADER_MIN_N}: {hidden} variants hidden → data/variants.csv)")
    if not m.variants:
        lines.append("(no closed live trades yet)")
    lines += ["", "## FLAGS"]
    lines += table(["code", "item", "detail"], [[f["code"], f["item"], f["detail"]] for f in m.flags], 15,
                   "BRIEF.md FLAGS") if m.flags else ["-"]
    lines += ["", "## COSTS (recorded vs config/costs.yaml, price units; slippage last 30 days; by order type and hour → COSTS.md)"]
    crow = [[c["symbol"], c["n"], _g(c["spread"]), _g(c["spread_model"]),
             "-" if not (c["spread"] and c["spread_model"]) else f"{c['spread'] / c['spread_model']:.1f}x",
             _g(c["slip"]), _g(c["slip_model"]), "-" if c["cost_r"] is None else f"{c['cost_r']:.2f}"] for c in m.costs]
    lines += table(["symbol", "N", "spread", "model", "x", "slip", "model", "cost R"], crow, 8, "data/trades.csv") if crow else ["-"]
    bt = [b for b in m.backtests if b["n"]]
    lines += ["", f"## BACKTESTS (backfill before the holdout; {len(bt)} cells; best 8 / worst 4 by E, N≥30; iid CI)"]
    ranked = sorted((b for b in bt if b["n"] >= 30), key=lambda b: -b["e"])
    pick = ranked[:8] + [b for b in ranked[8:][-4:]]
    brow = [[b["variant"], f"{b['symbol']}@{b['tf']}", b["period"], b["n"], r2(b["e"]), ci(b),
             "-" if b["pf"] is None else f"{b['pf']:.1f}", f"{(b['max_dd_r'] or 0):.1f}", ev(b)] for b in pick]
    lines += table(["variant", "track", "period", "N", "E", "CI", "PF", "DD", "v"], brow, 12, "data/backtests.csv") if brow \
        else ["- (no finished cells with ≥ 30 trades)"]
    lines += ["", "## EVOLUTION 7d", *evolution.summary_lines(getattr(m, "evolution", None), m.now)]     # NOTE T-06
    if getattr(m, "evidence", None):
        lines += ["", "## EVIDENCE", *evidence_report.summary_lines(m.evidence)]                          # NOTE T-19
    week_t = [t for t in m.trades if t["t_out"] >= m.now - timedelta(days=7)]
    days: dict = {}
    for t in week_t:
        days[t["day"]] = days.get(t["day"], 0.0) + t["r"]
    e7 = sum(t["r"] for t in week_t) / len(week_t) if week_t else None
    lines += ["", "## ACCOUNT 7d",
              f"trades {len(week_t)} | E {r2(e7)}"
              + (f" | P/L {money(sum(t['pnl'] or 0.0 for t in week_t), True)}" if mon else "") + f" | best day {r2(max(days.values()) if days else None, 1)}R | worst "
              f"{r2(min(days.values()) if days else None, 1)}R | gaps {len(h.get('gaps') or [])} (total {dur(h.get('gap_s') or 0)})"
              f" | errors {sum(e['count'] for e in h.get('errors') or [])} (see HEALTH)"]
    return fit(lines, BUDGET["SUMMARY.md"], "SUMMARY.md")


def _g(x) -> str:
    return "-" if x is None else f"{x:.5g}"


# ---------------- REVIEW / HEALTH ----------------
def review(m: Model) -> str:
    items = [it for it in m.review if not it["decision"]]
    lines = [f"# REVIEW {m.now:%Y-%m-%d} | {len(items)} open items | decide in control/portfolio.yaml or the panel's Review page"]
    rows = [[i, it["target"]["family"], it["title"], it["recommended"].upper()
             + ("" if it["target"]["version"] is None else f" v{it['target']['version']}"), it["reason"]]
            for i, it in enumerate(items, 1)]
    lines += table(["#", "family", "item", "rec", "reason"], rows, 60, "data/variants.csv") if rows else ["- nothing to decide"]
    return fit(lines, BUDGET["REVIEW.md"], "REVIEW.md")


def health(m: Model) -> str:
    h = m.health
    up = h.get("uptime_pct")
    lines = [f"# HEALTH 7d | uptime {'-' if up is None else f'{up:.1f}'}% | gaps {len(h.get('gaps') or [])} | reconnects "
             f"{h.get('reconnects') if h.get('reconnects') is not None else '-'} | orders {h.get('orders_ok') or 0} ok / "
             f"{h.get('orders_rejected') or 0} rejected",
             f"window {hm(h.get('window_start'))} → {hm(h.get('window_end'))} UTC (ends at the Trader's last collected row)",
             "", "## GAPS (asleep, offline or stopped: bars not evaluated)"]
    rows = [[hm(g["start"]), dur(g["duration_s"]), g["why"], g["positions"], g["handled"]] for g in h.get("gaps") or []]
    lines += table(["start UTC", "dur", "why", "positions affected", "handled"], rows, 25, "the panel's Health page") if rows else ["-"]
    lines += ["", "## ERRORS (grouped)"]
    rows = [[e["code"], e["count"], hm(e["first"]), hm(e["last"]), e["example"]] for e in h.get("errors") or []]
    lines += table(["code", "count", "first", "last", "example"], rows, 25, "the Lab database") if rows else ["-"]
    j = h.get("journal") or {}
    lines += ["", "## JOURNAL",
              f"trades {len(m.trades)} | open {len(m.open)} | dropped " + (", ".join(f"{k} {v}" for k, v in m.dropped.items() if v) or "0")
              + f" | hash changes {len(m.hash_changed)} | versions loaded {j.get('versions', 0)}"]
    lines += jobs_report.lab_lines(h.get("lab"))                                  # the VPS: disk, workers, containers
    lines += jobs_report.health_lines(h.get("bars"), h.get("topup"))            # NOTE T-07: the Lab's bar cache
    return fit(lines, BUDGET["HEALTH.md"], "HEALTH.md")


# ---------------- families/<x>.md ----------------
def family(m: Model, fam: str) -> str:
    meta = m.library.get(fam) or {}
    vs = sorted((s for s in m.variants.values() if s["family"] == fam), key=lambda s: s["version"])
    entry = m.portfolio.get(fam) or {}
    archived = {str(x) for x in entry.get("prune") or []} - {str(x) for x in entry.get("retired") or []}   # NOTE T-06: retired count in the cap
    used = sum(1 for v in meta.get("versions") or {} if f"v{v}" not in archived)
    lines = [f"# FAMILY {fam} | {str(meta.get('scope', 'general')).upper()} | versions {used}/{m.cap_max}",
             (meta.get("description") or "")[:300], "", "## LINEAGE (live)"]
    rows = [[s["variant"], ST[s["status"]], s["n"], pct(s["win_rate"]), r2(s["e"]), ci(s),
             "-" if s["pf"] is None else f"{s['pf']:.1f}", f"{s['max_dd_r']:.1f}", r2(s["e30"]), ev(s)] for s in vs]
    lines += table(["variant", "st", "N", "WR", "E", "CI", "PF", "DD", "E30", "v"], rows, 10, "data/variants.csv") if rows else ["-"]
    lines += ["", "## TRACKS (live, by E)"]
    tr = sorted(((k, s) for k, s in m.tracks.items() if k[0].startswith(fam + "@")), key=lambda x: -x[1]["e"])
    rows = [[k[0], f"{k[1]}@{k[2]}", s["n"], r2(s["e"]), ci(s), ev(s)] for k, s in tr]
    lines += table(["variant", "track", "N", "E", "CI", "v"], rows, 16, "data/trades.csv") if rows else ["-"]
    lines += ["", "## EXITS (live)"]
    ex: dict = {}
    for s in vs:
        for t in s["trades"]:
            ex.setdefault((s["variant"], t["exit"]), []).append(t["r"])
    rows = [[v, e, len(rs), r2(sum(rs) / len(rs))] for (v, e), rs in sorted(ex.items())]
    lines += table(["variant", "exit", "N", "avg R"], rows, 12, "data/trades.csv") if rows else ["-"]
    lines += ["", "## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)"]
    rows = [[s["variant"], h["n"], r2(h["e"]), r2(h["static"]), r2(h["no_manage"]), r2(h["sd"]), r2(h["sd_static"]),
             r2(h["sd_no_manage"])] for s in vs if (h := s["shadow"])["n"]]
    lines += table(["variant", "N", "E real", "E bracket", "E no-manage", "SD real", "SD bracket", "SD no-manage"], rows,
                   10, "data/trades.csv") if rows else         ["- (no shadow outcomes yet: the Lab's M1 cache must cover the trades)"]
    if vs and any(s["n"] for s in vs):                                       # NOTE T-10: the charts (analyzer/charts.py)
        lines += ["", f"![equity](../charts/{fam}_equity.svg) ![hours](../charts/{fam}_hours.svg)"]
    lines += ["", "## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)"]   # NOTE T-10
    fs = [f for f in getattr(m, "findings", None) or [] if f["family"] == fam and f["kept"]]
    fs.sort(key=lambda f: (f["kind"], -abs(f["effect"])))
    rows = [[f["variant"], f"{f['dim']}={f['value']}" if f["kind"] == "segment" else f["dim"], f["n"], r2(f["e"]),
             r2(f["effect"]), "-" if f["q"] is None else f"{f['q']:.3f}", f["note"] or "-"] for f in fs]
    tested = sum(1 for f in getattr(m, "findings", None) or [] if f["family"] == fam)
    lines += (table(["variant", "segment", "N", "E", "effect", "q", "note"], rows, 8, "data/findings.csv") if rows else
              [f"- (none kept of {tested} tested → data/findings.csv)" if tested else "- (fewer than 15 trades per segment yet)"])
    bts = sorted((b for b in m.backtests if b["family"] == fam and b["n"]), key=lambda b: -(b["e"] or 0))
    lines += ["", "## BACKTESTS (backfill, iid CI)"]
    rows = [[b["variant"], f"{b['symbol']}@{b['tf']}", b["period"], b["n"], r2(b["e"]), ci(b),
             "-" if b["pf"] is None else f"{b['pf']:.1f}", ev(b)] for b in bts]
    lines += table(["variant", "track", "period", "N", "E", "CI", "PF", "v"], rows, 20, "data/backtests.csv") if rows else ["-"]
    return fit(lines, BUDGET["family"], f"families/{fam}.md")


# ---------------- CSV ----------------
TRADES_COLS = ["id", "variant", "sym", "side", "t_in", "t_out", "px_in", "px_out", "sl0", "risk", "r", "mfe_r", "mae_r", "bars",
               "exit", "slip_r", "spread_r", "hour", "wd", "vol_reg", "trend_reg", "ctx",
               "tf", "cost_r", "static_bracket_r", "no_manage_r", "outlier", "pnl"]  # added after the spec's columns


def _num(x, d: int = 4):
    return "" if x is None else round(x, d)


def trades_csv(m: Model) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(TRADES_COLS)
    demo = m.mode == "demo"                                   # money only while on the demo account
    for t in m.trades:
        ctx = t["context"]
        w.writerow([t["id"], t["variant"], t["symbol"], t["side"], iso(t["t_in"]), iso(t["t_out"]), _num(t["px_in"], 6),
                    _num(t["px_out"], 6), _num(t["sl0"], 6),
                    _num(abs(t["px_in"] - t["sl0"]) if t["px_in"] is not None and t["sl0"] is not None else None, 6),
                    _num(t["r"]), _num(t.get("mfe_r")), _num(t.get("mae_r")), t["bars"], t["exit"], _num(t["slip_r"]),
                    _num(t["spread_r"]), t["t_out"].hour, t["t_out"].weekday(), t.get("vol_reg") or ctx.get("vol_reg", ""),
                    t.get("trend_reg") or ctx.get("trend_reg", ""),                          # NOTE T-10: the Lab's tags
                    json.dumps(ctx, sort_keys=True, separators=(",", ":"), default=str) if ctx else "",
                    t["tf"], _num(t["cost_r"]), _num(t["static_bracket_r"]), _num(t["no_manage_r"]), int(t["outlier"]),
                    _num(t["pnl"], 2) if demo else ""])
    return buf.getvalue()


def variants_csv(m: Model) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["variant", "family", "version", "status", "scope", "n", "wr", "e", "sd", "se", "days", "ci_lo", "ci_hi",
                "ci90_hi", "pf", "dd", "e30", "cost_r", "verdict", "retire", "shadow_n", "e_bracket", "e_no_manage",
                "sd_bracket", "sd_no_manage"])
    for v, s in sorted(m.variants.items()):
        w.writerow([v, s["family"], s["version"], s["status"], s["scope"], s["n"], _num(s["win_rate"], 1), _num(s["e"]),
                    _num(s["sd"]), _num(s["se"]), s["days"], _num(s["ci_lo"]), _num(s["ci_hi"]), _num(s["ci90_hi"]),
                    _num(s["pf"], 2), _num(s["max_dd_r"], 2), _num(s["e30"]), _num(s["cost_r"]), ev(s), retire_reason(s) or "",
                    s["shadow"]["n"], _num(s["shadow"]["static"]), _num(s["shadow"]["no_manage"]),
                    _num(s["shadow"]["sd_static"]), _num(s["shadow"]["sd_no_manage"])])
    return buf.getvalue()


FINDINGS_COLS = ["variant", "family", "kind", "dim", "value", "n", "e", "n_rest", "e_rest", "effect", "se", "p", "q", "kept",
                 "note"]


def findings_csv(m: Model) -> str:
    """Every segment tested and every MFE/MAE check, kept or not (analyzer/segments.py)."""
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(FINDINGS_COLS)
    for f in getattr(m, "findings", None) or []:
        w.writerow([f["variant"], f["family"], f["kind"], f["dim"], f["value"], f["n"], _num(f["e"]), f["n_rest"] or "",
                    _num(f["e_rest"]), _num(f["effect"]), _num(f["se"]), _num(f["p"], 5), _num(f["q"], 5), int(f["kept"]),
                    f["note"]])
    return buf.getvalue()


def backtests_csv(m: Model) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["variant", "symbol", "tf", "period", "start", "end", "n", "e", "sd", "ci_lo", "ci_hi", "pf", "dd", "skipped",
                "verdict", "data_warning", "score", "sd_day", "tracks", "wins", "be_wr"])
    rows = list(m.backtests) + list(getattr(m, "backtest_versions", None) or [])
    for b in sorted(rows, key=lambda b: (b["variant"], b["symbol"] == "ALL", b["symbol"], b["tf"], b["period"])):
        w.writerow([b["variant"], b["symbol"], b["tf"], b["period"], (b.get("start") or "")[:10], (b.get("end") or "")[:10],
                    b["n"], _num(b["e"]), _num(b["sd"]), _num(b["ci_lo"]), _num(b["ci_hi"]), _num(b["pf"], 2),
                    _num(b["max_dd_r"], 2), json.dumps(b["skipped"]) if isinstance(b.get("skipped"), dict) else (b.get("skipped") or ""),
                    ev(b) if b["n"] else "", b.get("data_warning") or "", _num(b.get("score"), 4), _num(b.get("sd_day"), 5),
                    b.get("tracks") or "", b.get("wins") if b.get("win_rate") is not None else "",
                    _num(b.get("be_wr"), 2)])
    return buf.getvalue()
