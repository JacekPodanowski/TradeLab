"""The gate (owner, 2026-10-26): three checks a version passes before the Lab keeps it and the demo trades it, written to
results/data/gate.csv (read by archive.judge) and results/GATE.md:

    years    the 10Y profit must not rest on one stretch: `best_share` = the best calendar year's R over the 10Y total,
             `years_pos` of `years` = calendar years with a trade that ended above 0 (from the 10Y cells' trade logs,
             data/research/backfill/). archive.judge: best_share under max_year_share (or the other years still earn
             min_r_trade a trade without it), years_pos >= min_years_pos_share
    stress   the 10Y total and trades at 3x the model's slippage (the auto-stress job, results/jobs/): the +0.03R a
             trade bar is tested on this number when the job answered, else on the normal run
    6months  the sealed holdout opened ONCE per version (Backfill.open_holdout; every opening is recorded): pass =
             at least HO_MIN_TRADES trades and R above 0; fail = the same trades and R so far below 0 that its 90%
             interval is wholly under 0 (R < -1.645 x sd x sqrt(n), sd = the version's own R a trade over 10Y; owner,
             2026-10-27: the Lab's own proof bar, applied to the losing side, so one bad half-year of 40 trades
             cannot kill a 10Y edge); weak = R at or below 0 but inside the noise (kept, not "passed"); few = fewer
             trades (inconclusive: not enabled, not archived). The verdict is re-judged on every write.

    years_of(trades) / holdout_verdict(n, r) / read(root) / write(root, data, backfill, now) / enable(root)
`enable` sets `enabled: true` on a family whose version passed all three (the demo account only), pinning the
passing versions and pruning the failed ones.
"""
from __future__ import annotations

import csv
import io
import json
import logging
import re
from datetime import UTC, datetime
from pathlib import Path

CSV = "results/data/gate.csv"
MD = "results/GATE.md"
FIELDS = ["variant", "years", "years_pos", "best_year", "best_share", "r_sd", "stress_n", "stress_r",
          "ho_n", "ho_r", "ho_verdict", "ho_at"]
HO_MIN_TRADES = 10
FAIL_Z = 1.645                      # a holdout fails only when its 90% interval is wholly below 0 (control/gate.yaml: fail_z)
OPEN_PER_CYCLE = 2                  # versions whose holdout opens in one research cycle
STRESS_ROW = re.compile(r"^\| (?P<v>[a-z0-9_]+@v\d+) \| base \| 10Y \| (?P<n>\d+) \| (?P<r>[+-]\d+\.\d+) \|")
log = logging.getLogger("tradelab.gate")


def years_of(trades: list[tuple[str, float]]) -> dict[str, float]:
    """{calendar year: R} from (exit time ISO, R) pairs."""
    out: dict[str, float] = {}
    for t, r in trades:
        out[t[:4]] = out.get(t[:4], 0.0) + float(r)
    return out


def year_stats(by_year: dict[str, float]) -> dict:
    total = sum(by_year.values())
    best = max(by_year, key=by_year.get) if by_year else ""
    share = by_year[best] / total if best and total > 0 else ""
    return {"years": len(by_year), "years_pos": sum(1 for r in by_year.values() if r > 0), "best_year": best,
            "best_share": round(share, 3) if share != "" else ""}


def yearly(data: Path) -> dict[str, dict]:
    """{family@vN: year_stats + r_sd} over the pooled trades of the version's 10Y cells."""
    pooled: dict[str, list[tuple[str, float]]] = {}
    seen: set[tuple] = set()                            # the same trade on two tracks counts once
    for p in sorted((Path(data) / "research" / "backfill").glob("*/v*/*_10Y.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        f = d.get("trade_fields") or ["open", "exit", "side", "r"]
        if not d.get("trade_log") or "exit" not in f or "r" not in f:
            continue
        ie, ir = f.index("exit"), f.index("r")
        key, sym = f"{p.parts[-3]}@{p.parts[-2]}", p.stem.split("_")[0]
        io, isd = (f.index("open"), f.index("side")) if "open" in f and "side" in f else (None, None)
        for t in d["trade_log"]:
            if io is not None:
                k = (key, sym, t[io], t[isd])
                if k in seen:
                    continue
                seen.add(k)
            pooled.setdefault(key, []).append((t[ie], t[ir]))
    return {k: {**year_stats(years_of(v)), "r_sd": _sd([r for _, r in v])} for k, v in pooled.items()}


def _sd(rs: list[float]) -> float | str:
    """Standard deviation of R a trade (empty when under 30 trades: too few to know it)."""
    if len(rs) < 30:
        return ""
    m = sum(float(r) for r in rs) / len(rs)
    return round((sum((float(r) - m) ** 2 for r in rs) / (len(rs) - 1)) ** 0.5, 3)


def stress(root: Path) -> dict[str, tuple[int, float]]:
    """{family@vN: (trades, R)} over 10Y at 3x slippage, from the auto-stress jobs' answers."""
    out = {}
    for p in sorted((Path(root) / "results" / "jobs").glob("auto-stress-*.md")):
        section = p.read_text(encoding="utf-8").split("## By strategy and period", 1)[-1].split("\n## ", 1)[0]
        for line in section.splitlines():
            m = STRESS_ROW.match(line)
            if m:
                out[m["v"]] = (int(m["n"]), float(m["r"]))
    return out


def holdout_verdict(n: int, r: float, sd: float | None = None, z: float = FAIL_Z) -> str:
    """few (under HO_MIN_TRADES) | pass (R above 0) | fail (R under -z x sd x sqrt(n): wholly below 0) | weak (in between).
    `sd` = R a trade over 10Y; unknown: 1.0, the size of a stop."""
    if n < HO_MIN_TRADES:
        return "few"
    if r > 0:
        return "pass"
    return "fail" if r < -z * float(sd or 1.0) * n ** 0.5 else "weak"


def read(root: Path) -> dict[str, dict]:
    """{variant: row} from results/data/gate.csv; numbers as numbers, empty cells as None."""
    out = {}
    try:
        text = (Path(root) / CSV).read_text(encoding="utf-8")
    except OSError:
        return out
    for row in csv.DictReader(io.StringIO(text)):
        d = {}
        for k, v in row.items():
            if v in ("", None):
                d[k] = None
            elif k in ("years", "years_pos", "stress_n", "ho_n"):
                d[k] = int(v)
            elif k in ("best_share", "stress_r", "ho_r", "r_sd"):
                d[k] = float(v)
            else:
                d[k] = v
        out[row["variant"]] = d
    return out


def _settings(root: Path) -> dict:
    """control/gate.yaml (owner, 2026-10-27): `open_all: true` opens the 6 months of every version on the Strategies page,
    not only the candidates; `per_cycle` raises the number opened in one research cycle. No file: the defaults."""
    import yaml
    try:
        return yaml.safe_load((Path(root) / "control" / "gate.yaml").read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        return {}


def _z(root: Path) -> float:
    return float(_settings(root).get("fail_z") or FAIL_Z)


def rejudge(root: Path, rows: dict[str, dict]) -> None:
    """Re-judge every opened holdout from its stored trades and R (the rule may have changed since the opening)."""
    z = _z(root)
    for r in rows.values():
        if r.get("ho_at") and r.get("ho_n") is not None and r.get("ho_r") is not None:
            r["ho_verdict"] = holdout_verdict(int(r["ho_n"]), float(r["ho_r"]), r.get("r_sd"), z)


def _visible(root: Path) -> list[str]:
    """family@vN of every version in strategies/ (the ones the Strategies page lists; archived ones live elsewhere)."""
    out = []
    for p in sorted((Path(root) / "strategies").glob("*/v*.tsf.yaml")):
        m = re.fullmatch(r"v(\d+)\.tsf\.yaml", p.name)
        if m and p.parent.name not in ("archive", "_inbox"):
            out.append(f"{p.parent.name}@v{m[1]}")
    return out


def _eligible(root: Path, rows: dict[str, dict]) -> list[str]:
    """Candidates (profitable in all four periods) that archive.judge still keeps, with the years and the stress;
    with `open_all` in control/gate.yaml, every version on the Strategies page."""
    if _settings(root).get("open_all"):
        return _visible(root)
    from ..archive import CELL, PERIODS, ROW, _cell, judge, rule
    from .candidates import candidates
    rl, out = rule(root), []
    cells = {}
    for line in (Path(root) / "results" / "BACKFILL.md").read_text(encoding="utf-8").splitlines():
        m = ROW.match(line)
        if m:
            cells[f"{m['fam']}@v{m['v']}"] = {p: _cell(c) for p, c in zip(PERIODS, m["cells"].split("|"))}
    for name in candidates(root):
        if name in cells and judge(cells[name], rl, rows.get(name))[0] == "keep":
            out.append(name)
    return out


def open_pending(root: Path, backfill, rows: dict[str, dict], limit: int | None = None) -> list[str]:
    """Open the holdout of up to `limit` eligible versions never opened (rows is updated in place)."""
    limit = limit or int(_settings(root).get("per_cycle") or OPEN_PER_CYCLE)
    done = []
    for name in _eligible(root, rows):
        if len(done) >= limit:
            break
        row = rows.setdefault(name, {"variant": name})
        if row.get("ho_at"):
            continue
        res = backfill.open_holdout(name)
        cells = [c for c in res["cells"].values() if c["state"] == "done" and c.get("summary")]
        if len(cells) != len(res["cells"]):
            log.warning("gate: %s holdout not finished (%s)", name, ", ".join(c["state"] for c in res["cells"].values()))
            backfill_state = {c["state"] for c in res["cells"].values()}
            if backfill_state == {"no-source"} or "failed" in backfill_state:
                continue
            continue
        n = sum(int(c["summary"].get("trades") or 0) for c in cells)
        r = round(sum(float(c["summary"].get("r") or 0) for c in cells), 2)
        row.update(ho_n=n, ho_r=r, ho_verdict=holdout_verdict(n, r, row.get("r_sd"), _z(root)),
                   ho_at=datetime.now(UTC).strftime("%Y-%m-%d"))
        done.append(name)
    return done


def _num(v):
    return "" if v is None else v


def csv_text(rows: dict[str, dict]) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(FIELDS)
    for k in sorted(rows):
        w.writerow([_num(rows[k].get(f)) for f in FIELDS])
    return buf.getvalue()


def write(root: Path, data: Path, backfill=None, now: datetime | None = None) -> bool:
    """Refresh results/data/gate.csv (years, stress, new holdouts) and results/GATE.md; True when a file changed."""
    root, now = Path(root), now or datetime.now(UTC)
    rows = read(root)
    for k, v in yearly(data).items():
        rows.setdefault(k, {"variant": k}).update(v)
    for k, (n, r) in stress(root).items():
        rows.setdefault(k, {"variant": k}).update(stress_n=n, stress_r=r)
    rejudge(root, rows)
    if backfill is not None:
        for name in open_pending(root, backfill, rows):
            log.info("gate: 6-month check of %s: %s", name, rows[name]["ho_verdict"])
    text = csv_text(rows)
    pc = root / CSV
    try:
        old = pc.read_text(encoding="utf-8")
    except OSError:
        old = ""
    changed = text != old
    if changed:
        pc.parent.mkdir(parents=True, exist_ok=True)
        pc.write_text(text, encoding="utf-8", newline="\n")
    try:
        verdicts = judged(root, rows)
    except Exception as e:                           # noqa: BLE001  the table still gets written
        log.warning("gate: verdicts: %s", e)
        verdicts = {}
    md = _report(rows, now, verdicts)
    pm = root / MD
    if not pm.exists() or pm.read_text(encoding="utf-8").split("\n", 1)[1:] != md.split("\n", 1)[1:]:
        pm.write_text(md, encoding="utf-8", newline="\n")
        changed = True
    return changed


def judged(root: Path, rows: dict[str, dict]) -> dict[str, tuple[str, str]]:
    """{variant: (archive | inventor | keep | wait, why)} by archive.judge with the gate rows: what the Lab will really do
    with each version (the `result` column of GATE.md only shows the 6 months, which is not the whole gate)."""
    from ..archive import PERIODS, ROW, _cell, judge, rule
    out, rl = {}, rule(root)
    try:
        text = (Path(root) / "results" / "BACKFILL.md").read_text(encoding="utf-8")
    except OSError:
        return out
    for line in text.splitlines():
        m = ROW.match(line)
        if m:
            name = f"{m['fam']}@v{m['v']}"
            out[name] = judge({p: _cell(c) for p, c in zip(PERIODS, m["cells"].split("|"))}, rl, rows.get(name))
    return out


def _report(rows: dict[str, dict], now: datetime, verdicts: dict[str, tuple[str, str]] | None = None) -> str:
    lines = [f"# GATE  {now:%Y-%m-%d %H:%M} UTC",
             "the checks a version passes before the demo trades it (research/gate.py; owner, 2026-10-26): "
             "**years** = the best year's share of the 10Y total and the positive years; **3x slip** = the 10Y at three "
             "times the model's slippage; **6 months** = the sealed holdout, opened once (pass: 10+ trades and R above 0; fail: its "
             "90% interval wholly below 0; weak: at or below 0 but inside the noise); **6 months result** is that check alone, "
             "**the Lab does** is the whole rule (archive.judge: years, 3x slippage, 6 months, the periods).", "",
             "| version | best year | positive years | 10Y at 3x slip | 6 months | 6 months result | the Lab does |",
             "|---|---|---|---|---|---|---|"]
    verdicts = verdicts or {}
    for k in sorted(rows):
        r = rows[k]
        if not r.get("ho_at") and r.get("stress_n") is None:
            continue
        yrs = f"{r['best_year']} {r['best_share']:.0%}" if r.get("best_share") not in (None, "") else "-"
        pos = f"{r['years_pos']} of {r['years']}" if r.get("years") else "-"
        st = f"{r['stress_r']:+.1f}R {r['stress_n']}tr" if r.get("stress_n") is not None else "-"
        ho = f"{r['ho_r']:+.1f}R {r['ho_n']}tr" if r.get("ho_at") else "not opened"
        v = verdicts.get(k)
        lines.append(f"| {k} | {yrs} | {pos} | {st} | {ho} | {r.get('ho_verdict') or '-'} | "
                     f"{(v[0] + ': ' + v[1][:70]).replace('|', '/') if v else '-'} |")
    return "\n".join(lines) + "\n"


def enable(root: Path) -> list[str]:
    """Enable (demo) every family with a version that passed the 6-month check: the best passing version becomes its
    champion (one trading version per family), the versions that failed are pruned. A passing version is a champion only
    when the Lab's whole rule (archive.judge) says `keep` (T-209: the 6 months alone must not put a family the rule would
    archive, or one without its backfill row, on the demo). Returns what was changed."""
    from ..evolver import portfolio
    rows, done = read(root), []
    try:
        verdicts = judged(root, rows)
    except Exception as e:                           # noqa: BLE001  no verdicts: nothing is enabled
        log.warning("gate: enable verdicts: %s", e)
        verdicts = {}
    fams: dict[str, dict[str, list[tuple[float, int]]]] = {}
    for name, r in rows.items():
        fam, v = name.split("@v")
        if r.get("ho_verdict") == "pass" and verdicts.get(name, ("",))[0] != "keep":
            done.append(f"{name}: not enabled (the Lab's rule says {verdicts.get(name, ('no backfill row',))[0]})")
        elif r.get("ho_verdict") in ("pass", "fail"):
            fams.setdefault(fam, {"pass": [], "fail": []})[r["ho_verdict"]].append((r.get("ho_r") or 0.0, int(v)))
    for fam, d in sorted(fams.items()):
        try:
            for _, v in d["fail"]:
                portfolio.write(root, fam, "prune", v)
                done.append(f"{fam}@v{v}: pruned (6-month check failed)")
            if d["pass"]:
                best = max(d["pass"])[1]
                portfolio.write(root, fam, "promote", best)
                portfolio._rewrite(root, fam, lambda e: {**e, "enabled": True})
                done.append(f"{fam}@v{best}: champion, family enabled (6-month check passed)")
        except portfolio.PortfolioError as err:
            done.append(f"{fam}: left as it is ({err})")
    return done
