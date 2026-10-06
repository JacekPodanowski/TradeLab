"""The Formationer's reports: results/formations/<id>.md per formation, INDEX.md over all of them, and the
BRIEF line. Numbers only, R to 2-3 decimals; the Researcher reviews them, the Manager decides.
"""
from __future__ import annotations

from datetime import datetime
from pathlib import Path

from .spec import excess, files, load

ORDER = {"confirmed": 0, "needs_more_data": 1, "testing": 2, "rejected": 3, "untested": 4}


def _n(x, d: int = 3) -> str:
    return "-" if x is None else f"{x:+.{d}f}"


def _ci(s: dict) -> str:
    return "-" if s.get("ci_lo") is None else f"[{s['ci_lo']:+.3f}, {s['ci_hi']:+.3f}]"


def _row(name: str, s: dict) -> str:
    return f"| {name} | {s['n']} | {s['days']} | {_n(s['mean'])} | {_ci(s)} | {_p(s.get('p'))} |"


def write_report(root: Path, f: dict, status: str, results: dict, extra: dict | None) -> Path:
    out = Path(root) / "results" / "formations" / f"{f['id']}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    c = f["claim"]
    horizon = c.get("horizon") or f"{c.get('horizon_bars')} bars"
    lines = [f"# {f['id']} · {status.upper()}", "",
             f"{f['name']} ({f['kind']}). Claim: {c['direction']} the detected side, {c['move_atr']} ATR within {horizon}"
             + (f", in {c['probability']:.0%} of cases" if c.get("probability") is not None else "") + ".",
             f"Tracks: {', '.join(f['market']['symbols'])} × {', '.join(f['market']['timeframes'])}. "
             f"Tested {results.get('tested')}, period {results.get('period', '-')} (the 6-month holdout untouched).", "",
             f"**Verdict:** {status}: {results.get('why') or results.get('error')}", ""]
    if extra is None:
        lines += ["The test failed before any number: see the error above and the research worker's log."]
        out.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return out
    if extra.get("inverse_of"):                                     # written with its original (run.write_inverse)
        o, ci = extra["inverse_of"], results.get("ci") or [None, None]
        lines += ["## How it was tested", "",
                  f"Together with [{o}]({o}.md), on the same events and baseline with the claim reversed, so its event "
                  f"study is that one's, negated: {results.get('events')} events, excess {_n(excess(results))} R, "
                  f"90% CI [{_n(ci[0])}, {_n(ci[1])}], p {_p(results.get('p'))}, BH q {_p(results.get('q'))} (the same "
                  "trial: its p-value is two-sided, so the inverse adds no test to the FDR total)."]
        _backtest(lines, extra.get("backtest"), c)
        out.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return out
    m, ev = extra["main"], extra["events"]
    for w in results.get("warnings") or []:
        lines += [f"**Claim warning:** {w}.", ""]
    lines += ["## Event study", "",
              f"Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target {c['move_atr']} ATR, "
              "closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same "
              "track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars "
              "only): a placebo of random entries. Day-clustered errors.", "",
              "| group | events | days | excess R | 90% CI | p |", "|---|---|---|---|---|---|",
              _row("**all**", m)]
    for key in ("by_regime", "by_side", "by_half", "by_track"):
        for name, s in sorted(extra[key].items()):
            lines.append(_row(name, s))
    h = extra["hits"]
    lines += ["",
              f"Target before stop: {_pct(results.get('hit'))} of events vs {_pct(results.get('baseline_hit'))} "
              f"baseline (excess {_n(h['mean'])}, 90% CI {_ci(h)})"
              + (f"; claimed {c['probability']:.0%}." if c.get("probability") is not None else "."),
              f"FDR: p {_p(m.get('p'))}, BH q {_p(extra['q'])} over {extra['m']} tests (every formation ever tested, "
              "the untested at p = 1).",
              f"Detected on {ev.signals} bars of {ev.bars}; {m['n']} events after the no-overlap rule"
              + (f"; {ev.no_base} left out (too few baseline bars in their stratum)" if ev.no_base else "") + "."]
    if extra.get("inverse"):
        inv = extra["inverse"][0]["id"]
        lines += ["", "## Mini-backtest", "",
                  f"Not run for this claim: the market moves the other way. The inverse was tested as a trade: "
                  f"[{inv}]({inv}.md) ({extra['inverse'][1]})."]
    else:
        _backtest(lines, extra.get("backtest"), c)
    lines += ["", f"_Run time {extra['seconds']:.0f} s._"]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out


def _wide(bt: dict) -> str:
    br = bt.get("bracket") if bt else None
    return f" / {_n(br['e_r'])}R at {br['stop_atr']:g} ATR" if isinstance(br, dict) else ""


def _backtest(lines: list[str], bt: dict | None, c: dict) -> None:
    lines += ["", "## Mini-backtest", ""]
    if bt is None:
        lines.append("Not run: too few events.")
        return
    s = bt["summary"]
    pf = "-" if s["pf"] is None else f"{s['pf']:.2f}"
    if bt.get("screen"):
        lines += ["A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a "
                  "trade; a 90% interval wholly below 0 rejects the formation.", ""]
    lines += [f"The claim as a trade (1-ATR stop, target {c['move_atr']} ATR, closed at the horizon), after costs: "
              f"{s['n']} trades, E {_n(s['e'])}R, 90% CI {_ci({'ci_lo': s['ci_lo'], 'ci_hi': s['ci_hi']})}, "
              f"PF {pf}, total {s['total_r']:+.1f}R.", "",
              "| track | trades | R | PF | skipped | data |", "|---|---|---|---|---|---|"]
    for cell in bt["cells"]:
        lines.append(f"| {cell['track']} | {cell['trades']} | {_n(cell['r'], 1)} | {cell['pf'] or '-'} | "
                     f"{cell['skipped']} | {cell['data_warning'] or 'ok'} |")
    br = bt.get("bracket")
    if isinstance(br, dict):                                      # I-015: the cost-aware stop, one fixed test
        lines += ["", f"Costs {br['cost_atr']} ATR a round trip, so the claim was traded once more with a "
                      f"{br['stop_atr']:g}-ATR stop (5 x the costs): {br['trades']} trades, E {_n(br['e_r'])}R, "
                      f"90% CI [{_n(br['ci'][0])}, {_n(br['ci'][1])}], PF {br['pf']}: {br['status']}."]


def write_index(root: Path, data: Path | None = None) -> Path:
    root = Path(root)
    items = []
    for p in files(root):
        f = load(p)
        items.append((ORDER.get(f.get("status"), 9), -(abs(excess(f.get("results") or {}) or 0)), p, f))
    items.sort(key=lambda x: (x[0], x[1], x[2].stem))
    counts: dict[str, int] = {}
    for _, _, _, f in items:
        counts[f["status"]] = counts.get(f["status"], 0) + 1
    lines = ["# Formations: the Formationer's verdicts", "",
             " · ".join(f"{k} {v}" for k, v in sorted(counts.items(), key=lambda kv: ORDER.get(kv[0], 9))), "",
             "Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and "
             "volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = "
             "Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen "
             "unless the excess passed FDR). Rules: src/tradelab/formations/run.py.", "",
             "| formation | status | events | excess | 90% CI | q | backtest E | why |", "|---|---|---|---|---|---|---|---|"]
    for _, _, p, f in items:
        r = f.get("results") or {}
        ci = r.get("ci") or r.get("ci95") or [None, None]   # ci95: results before 2026-09-30
        bt = r.get("backtest") or {}
        name = f"[{f['id']}]({f['id']}.md)" if r.get("report") else f["id"]
        unit = " R" if "excess_r" in r else (" ATR" if "excess_atr" in r else "")
        lines.append(f"| {name} | {f['status']} | {r.get('events', '-')} | {_n(excess(r))}{unit} | "
                     f"{'-' if ci[0] is None else f'[{ci[0]:+.3f}, {ci[1]:+.3f}]'} | {_p(r.get('q'))} | "
                     f"{_n(bt.get('e_r')) + 'R' if bt else '-'}{_wide(bt)} | {r.get('why') or r.get('error') or ''} |")
    out = root / "results" / "formations" / "INDEX.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out


def brief(root: Path, a: datetime, b: datetime) -> tuple[str | None, list[str]]:
    """(the BRIEF's FORMS line, WHY lines): `FORMS   confirmed a, b | needs data 3 | rejected 5 | untested 24`,
    and one WHY per formation confirmed in the window (a..b], so the gate wakes the Manager. No formations: (None, [])."""
    by: dict[str, list[str]] = {}
    why = []
    for p in files(root):
        f = load(p)
        by.setdefault(f.get("status"), []).append(f["id"])
        rep = Path(root) / "results" / "formations" / f"{f['id']}.md"
        if f.get("status") == "confirmed" and rep.exists() and a.timestamp() < rep.stat().st_mtime <= b.timestamp():
            why.append(f"formation confirmed {f['id']} → formations/{f['id']}.md")
    if not by:
        return None, []
    conf = by.get("confirmed") or []
    line = (f"FORMS   confirmed {', '.join(conf[:3]) or '-'}{' +' + str(len(conf) - 3) if len(conf) > 3 else ''}"
            f" | needs data {len(by.get('needs_more_data') or [])} | rejected {len(by.get('rejected') or [])}"
            f" | untested {len(by.get('untested') or []) + len(by.get('testing') or [])} → formations/INDEX.md")
    return line, why


def _pct(x) -> str:
    return "-" if x is None else f"{x:.0%}"


def _p(x) -> str:
    return "-" if x is None else f"{x:.4f}"
