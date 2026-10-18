"""results/EVOLVER.md (T-43) and results/EVOLUTIONS.md (T-69): what the evolver did, for cloud sessions and the
Executor, which have no data/.

The research worker writes them after each evolver step (and when the evolver starts or stops waiting), from
data/evolver/: EVOLVER.md = what it waits for, the chain in progress, per family its last chain (state.json `done`)
and the last events; EVOLUTIONS.md = every finished climb chain (chains.jsonl): a row per round (the change, train
total and R a trade before → after, trades, the round's MFE hints, kept or not), each evolution's check, the pick
and why. Only aggregates and R: no trades, no account data. Written only when its content changed, so the hourly
publish commits it only then.
"""
from __future__ import annotations

import logging
from datetime import datetime, timezone
from pathlib import Path

from .store import Store

log = logging.getLogger("tradelab.evolver")
UTC = timezone.utc
EVENTS = 30


def _q(q: dict | None) -> str:
    """{n, total, mean[, score]} as '+12.3R (+0.045R/tr, 274, score 1.85)' (the swing score, T-120)."""
    if not q or not q.get("n"):
        return "-"
    sc = f", score {q['score']:.2f}" if q.get("score") is not None else ""
    return f"{q['total']:+.1f}R ({q['mean']:+.3f}R/tr, {q['n']}{sc})"


def _pct(x) -> str:
    return "-" if x is None else f"{x:.0%}"


def _invented(inv: dict | None) -> str:
    """The round's invented filters (T-144): the cuts tried of all the proposer made."""
    if not inv:
        return ""
    return f" (invented: {', '.join(inv.get('tried') or []) or 'none'}; {inv.get('cuts', 0)} cuts made)"


def _hints(h: dict | None) -> str:
    if not h or not h.get("measured"):
        return "-"
    parts = []
    if "losers_1r" in h:
        parts.append(f"losers at +1R first {_pct(h['losers_1r'])}")
    if "winners_mfe" in h:
        parts.append(f"winners' MFE {h['winners_mfe']:.2f}R")
    if "tp_share" in h:
        parts.append(f"TP {_pct(h['tp_share'])}")
    if "stops_back_1r" in h:
        parts.append(f"stops back +1R {_pct(h['stops_back_1r'])}")
    return ", ".join(parts)


def evolver_md(data: Path, waiting: str | None = None, now: datetime | None = None) -> str:
    now = now or datetime.now(UTC)
    store = Store(data)
    st = store.state()
    events = store.events()
    lines = [f"# EVOLVER · {now:%Y-%m-%d}", "",
             "Written by the research worker after each evolver step (T-43), from data/evolver/ (docs/EVOLUTION.md). "
             "The chains themselves, round by round: results/EVOLUTIONS.md.", ""]
    lines.append(f"- **waits:** {waiting}" if waiting else "- **waits:** no")
    s = st.get("search")
    if s and st.get("parked"):
        lines.append(f"- **noise test:** {_noise_now(st)}")
    if s:
        lines.append(f"- **climbing:** {s.get('id')} {s.get('parent')}, stage {s.get('stage')}, e{s.get('k', 0)}, "
                     f"round {s.get('round', 0)}, since {str(s.get('started_at'))[:16]}, {s.get('units', 0)} backtests"
                     f" ({s.get('reused', 0)} from backfill cells), {len(s.get('todo') or [])} queued")
    else:
        lines.append("- **climbing:** nothing")

    done = st.get("done") or {}
    lines += ["", "## Last search per family", ""]
    if done:
        lines += ["| family | key | at | outcome | hours | backtests | from cells | why |", "|---|---|---|---|---|---|---|---|"]
        for fam, d in sorted(done.items()):
            hours = f"{(d.get('duration_s') or 0) / 3600:.2f}"
            why = str(d.get("why") or "").replace("|", "/")
            lines.append(f"| {fam} | {str(d.get('key')).replace('|', ' · ')} | {str(d.get('at'))[:16]} | {d.get('outcome')} | {hours} | "
                         f"{d.get('backtests', 0)} | {d.get('from_cells', 0)} | {why} |")
    else:
        lines.append("none yet")

    lines += ["", f"## Last {EVENTS} events", ""]
    for e in events[-EVENTS:]:
        extra = " ".join(f"{k}={e[k]}" for k in ("variant", "search", "symbol", "change", "origin") if e.get(k))
        lines.append(f"- {str(e.get('at'))[:16]} {e.get('event')} {e.get('family')} {extra}: "
                     f"{str(e.get('why') or '')[:300]}")
    if not events:
        lines.append("none yet")
    lines.append("")
    return "\n".join(lines)


def _noise_now(st: dict) -> str:
    """The running noise test, one line: whose, which path, how many nulls at least as good so far."""
    p, s = st.get("parked") or {}, st.get("search") or {}
    nt = p.get("noise_test") or {}
    return (f"{p.get('retest') or p.get('id')} {p.get('parent')}: path {(s.get('noise') or {}).get('seed')} of "
            f"{nt.get('paths')}, {nt.get('k', 0)} of {len(nt.get('nulls') or [])} at least as good as its gain "
            f"{_g(nt.get('gain'))}R a trade")


def _g(x) -> str:
    return "?" if x is None else f"{x:+.3f}"


def _noise_line(nt: dict) -> str:
    """A chain's noise test (T-82): the verdict, the gain against the nulls, the cost."""
    nulls = nt.get("nulls") or []
    best = max((x["gain"] for x in nulls), default=None)
    ran = sum(int(x.get("backtests") or 0) for x in nulls)
    return (f"Noise test (the same climb on shuffled prices): **{'passed' if nt.get('ok') else 'failed'}**: gain "
            f"{_g(nt.get('gain'))}{' in score' if nt.get('measure') == 'score' else 'R a base trade'}; {nt.get('k', 0)} of {len(nulls)} paths at least as good (their best "
            f"{_g(best)}), p {nt.get('p')}, needs ≤ {nt.get('alpha')} on {nt.get('paths')}; {ran} backtests on noise.")


def evolutions_md(data: Path, now: datetime | None = None) -> str:
    now = now or datetime.now(UTC)
    store = Store(data)
    chains = store.chains()
    st = store.state()
    cur = st.get("search")
    retests = {e.get("search"): e for e in store.events() if e.get("event") == "NOISE"}
    lines = [f"# EVOLUTIONS · {now:%Y-%m-%d}", "",
             "The evolver's climb (T-69, docs/EVOLUTION.md §4): from a family's best version, every round tries each "
             "tune param one step down and up and each optional filter on or off on **train** (and, T-144, up to 3 "
             "invented filters: cuts of the trades' own features, judged at 1.5 standard errors), keeps the steps better "
             "than the current best (total and R a trade higher, 80-125% of its trades, the gain >= 1 standard error, "
             ">= 60% of the years), combines them, and the round's best is evolution e<k>. **Check** (the last 36 "
             "months before the holdout) is read once, after the chain: the pick is the latest evolution at least the "
             "base's total and R a trade there, on >= 100 trades. Hints = how far the round's starting trades went "
             "(MFE, from the backtest's own record): the why of a change, never its judge.", ""]
    if cur and st.get("parked"):
        lines += [f"**Now:** noise test of {_noise_now(st)}.", ""]
    elif cur and cur.get("retest"):
        lines += [f"**Now:** noise retest of {cur['retest']}.", ""]
    elif cur:
        lines += [f"**Now:** {cur.get('id')} {cur.get('parent')} ({cur.get('qualified', '')}), stage {cur.get('stage')}, "
                  f"e{cur.get('k', 0)} after {cur.get('round', 0)} round(s); each round's numbers below once it ends.", ""]
    if not chains:
        lines += ["No chain has finished yet.", ""]
        return "\n".join(lines)
    for c in reversed(chains):
        w = c.get("window") or {}
        tr, ck = w.get("train") or ["?", "?"], w.get("check") or ["?", "?"]
        lines += [f"## {c.get('family')}: {c.get('id')} from {c.get('base')} · {str(c.get('at'))[:10]} · "
                  f"**{c.get('outcome')}**", "",
                  f"{c.get('why')}. Qualified by {c.get('qualified') or '?'}; train {tr[0][:10]}..{tr[1][:10]}, "
                  f"check {ck[0][:10]}..{ck[1][:10]}; ended: {c.get('ended') or '-'}; {c.get('backtests', 0)} "
                  f"backtests ({c.get('from_cells', 0)} from backfill cells), {c.get('hours', 0)} h.", "",
                  "| round | e | change | train before | train after | tried | better | hints (before) | kept |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for r in c.get("rounds") or []:
            half = " (½ step)" if r.get("half") else ""
            lines.append(f"| {r.get('round')}{half} | e{r.get('k')} | {r.get('change') or '-'} | {_q(r.get('before'))} | "
                         f"{_q(r.get('after'))} | {r.get('tried', 0)}{_invented(r.get('invented'))} | {r.get('better', 0)} | "
                         f"{_hints(r.get('hints'))} | "
                         f"{'yes' if r.get('kept') else 'no'} |")
        evo = c.get("evolutions") or []
        if evo:
            lines += ["", f"Check (base: {_q(c.get('base_check'))}):", ""]
            for e in evo:
                k = e.get("check") or {}
                mark = " ← **the pick**" if e.get("variant") == c.get("pick") else ""
                lines.append(f"- e{e.get('k')} ({e.get('label')}): train {_q(e.get('train'))}, check {_q(k)}: "
                             f"{k.get('why') or '-'}{mark}")
        if c.get("noise"):
            lines += ["", _noise_line(c["noise"])]
        if c.get("id") in retests:
            e = retests[c["id"]]
            lines += ["", f"Noise retest {str(e.get('at'))[:10]} ({e.get('variant') or '-'}): {e.get('why')}"
                          + (f"; {e.get('backtests')} backtests, {e.get('hours')} h." if e.get("backtests") else ".")]
        if c.get("version"):
            lines += ["", f"→ **{c['version']}** (strategies/; the backfill, placebo, stress and the switch rule decide "
                          "whether it trades)."]
        lines.append("")
    return "\n".join(lines)


def _write(p: Path, text: str) -> bool:
    if p.exists() and p.read_text(encoding="utf-8") == text:
        return False
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")
    return True


def write(root: Path, data: Path, waiting: str | None = None) -> bool:
    """Write results/EVOLVER.md and results/EVOLUTIONS.md when their content changed. True when one was written."""
    out = False
    for name, fn in (("EVOLVER.md", lambda: evolver_md(data, waiting)), ("EVOLUTIONS.md", lambda: evolutions_md(data))):
        try:
            out |= _write(Path(root) / "results" / name, fn())
        except OSError as e:
            log.warning("results/%s: %s", name, e)
    return out
