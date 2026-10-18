"""research/waiting.py: every family that does not trade, its state, its next action and the 3-day clock."""
from datetime import date, datetime, timezone

import pytest

from tradelab.analyzer.stats import breakeven_wr, summarize
from tradelab.research import waiting as W

HEAD = "variant,symbol,tf,period,start,end,n,e,sd,ci_lo,ci_hi,pf,dd,skipped,verdict,data_warning,score,sd_day,tracks,wins,be_wr\n"
EVIDENCE = ("archive:\n  min_trades: {value: 100, min: 100, max: 500}\n"
            "small_sample:\n  min_trades: {value: 30, min: 30, max: 100}\n  conf: {value: 0.90, min: 0.90, max: 0.99}\n"
            "  size: {value: 0.25, min: 0.1, max: 0.5}\n  check_days: {value: 3, min: 1, max: 3}\n")


def row(v, period, n, e, wins="", be=""):
    return f"{v},ALL,ALL,{period},,,{n},{e},,,,,,,,,,,1,{wins},{be}\n"


class Src:
    def __init__(self, files, changed=None):
        self.files, self.changed = files, changed or {}

    def read(self, path):
        return self.files.get(path)

    def list(self, folder):
        return sorted(p for p in self.files if p.startswith(folder + "/"))

    def changed_at(self, path):
        return self.changed.get(path)


def src(portfolio, rows, waiting=None, changed=None, versions=None):
    files = {"control/evidence.yaml": EVIDENCE, "control/portfolio.yaml": portfolio,
             "results/data/backtests.csv": HEAD + "".join(rows)}
    for fam in versions or []:
        files[f"strategies/{fam}/v1.tsf.yaml"] = "x"
    if waiting is not None:
        files[W.WAITING] = waiting
    return Src(files, changed)


def periods(v, n10, e10, wins="", be="", n=20, e=0.1):
    return [row(v, "1Y", 5, e), row(v, "3Y", n, e), row(v, "5Y", n, e), row(v, "10Y", n10, e10, wins, be)]


def test_breakeven_win_rate_is_the_average_loss_over_win_plus_loss():
    assert breakeven_wr([1.0, 1.0, -1.0]) == pytest.approx(50.0)
    assert breakeven_wr([1.0, -3.0]) == pytest.approx(75.0)          # 1R targets, 3R stops: 75% only breaks even
    assert breakeven_wr([1.0, 2.0]) == 0.0 and breakeven_wr([-1.0]) is None
    assert summarize([1.0, -1.0])["be_wr"] == pytest.approx(50.0)


def test_p_wins_is_the_one_sided_binomial():
    assert W.p_wins(20, 30, 0.5) == pytest.approx(0.0494, abs=1e-4)
    assert W.p_wins(0, 10, 0.5) == pytest.approx(1.0)


def test_a_family_still_in_backfill_runs_no_clock():
    s = src("families:\n  a: {enabled: false}\n", [row("a@v1", "1Y", 5, 0.1)], versions=["a"])
    (r,) = W.rows(s, date(2026, 10, 18))
    assert r.state == "backfill" and not r.due


def test_a_high_win_rate_on_few_trades_passes_the_small_sample_route():
    s = src("families:\n  a: {enabled: false}\n", periods("a@v1", 40, 0.3, wins=28, be=50), versions=["a"])
    (r,) = W.rows(s, date(2026, 10, 18))
    assert r.state == "small_pass" and "28 of 40 won" in r.why and "0.25 size" in r.next


def test_a_high_win_rate_below_its_own_break_even_does_not_pass():
    s = src("families:\n  a: {enabled: false}\n", periods("a@v1", 40, 0.3, wins=28, be=75), versions=["a"])
    assert W.rows(s, date(2026, 10, 18))[0].state == "small"


def test_too_few_trades_or_one_losing_period_does_not_pass():
    few = src("families:\n  a: {enabled: false}\n", periods("a@v1", 25, 0.3, wins=24, be=50), versions=["a"])
    assert W.rows(few, date(2026, 10, 18))[0].state == "small"
    rows = periods("a@v1", 40, 0.3, wins=30, be=50)
    rows[1] = row("a@v1", "3Y", 20, -0.1)
    assert W.rows(src("families:\n  a: {enabled: false}\n", rows, versions=["a"]), date(2026, 10, 18))[0].state == "small"


def test_states_with_enough_trades_and_losers():
    rows = periods("a@v1", 300, 0.1, n=150) + periods("b@v1", 300, -0.1, n=150) + periods("c@v1", 40, -0.2)
    s = src("families:\n  a: {enabled: false}\n  b: {enabled: false}\n  c: {enabled: false}\n", rows, versions="abc")
    assert {r.family: r.state for r in W.rows(s, date(2026, 10, 18))} == {"a": "profitable", "b": "judged", "c": "few_losing"}


def test_trading_and_archived_families_are_not_waiting():
    s = src("families:\n  a: {enabled: true}\n  b: {enabled: false}\narchived: [b]\n", [], versions="ab")
    assert W.rows(s, date(2026, 10, 18)) == []


def test_a_family_whose_wide_copy_is_in_backfill_waits_for_it():
    rows = periods("a@v1", 40, 0.3, wins=20, be=60) + [row("a_wide@v1", "1Y", 50, 0.1)]
    s = src("families:\n  a: {enabled: false}\n  a_wide: {enabled: false}\n", rows, versions=["a", "a_wide"])
    st = {r.family: r for r in W.rows(s, date(2026, 10, 18))}
    assert st["a"].state == "widened" and not st["a"].due and st["a_wide"].state == "backfill"


def test_the_clock_is_due_after_the_check_days_from_the_last_action():
    rows = periods("a@v1", 300, 0.1, n=150)
    old = {"strategies/a": datetime(2026, 10, 10, tzinfo=timezone.utc)}
    s = src("families:\n  a: {enabled: false}\n", rows, changed=old, versions=["a"])
    assert W.rows(s, date(2026, 10, 18))[0].due
    s = src("families:\n  a: {enabled: false}\n", rows, "a: {date: '2026-10-16', did: placebo read}\n", old, ["a"])
    (r,) = W.rows(s, date(2026, 10, 18))
    assert not r.due and r.last == date(2026, 10, 16) and r.did == "placebo read"


def formation(status, why=""):
    return f"id: x\nstatus: {status}\nresults: {{why: '{why}'}}\n"


def test_formations_move_too():
    s = src("families:\n  b_f: {enabled: false}\n", [], versions=["b_f"],
            changed={"formations/a.yaml": datetime(2026, 10, 10, tzinfo=timezone.utc)})
    s.files.update({"formations/a.yaml": formation("needs_more_data", "70 events < 100"),
                    "formations/b.yaml": formation("needs_more_data"), "formations/c.yaml": formation("untested"),
                    "formations/d.yaml": formation("needs_more_data"), "formations/d_wide.yaml": formation("testing"),
                    "formations/discovered/e.yaml": formation("confirmed"), "formations/README.md": "x"})
    st = {r.family: r for r in W.rows(s, date(2026, 10, 18)) if r.kind == "formation"}
    assert {k: r.state for k, r in st.items()} == {"a": "f_more_data", "b": "f_strategy", "c": "f_testing",
                                                    "d": "f_widened", "d_wide": "f_testing", "e": "f_confirmed"}
    assert st["a"].due and "70 events" in st["a"].why and not st["b"].due and not st["d"].due and st["e"].due


def test_the_longest_without_an_action_comes_first_and_3_days_is_the_limit():
    rows = periods("a@v1", 300, 0.1, n=150) + periods("b@v1", 300, 0.1, n=150) + periods("c@v1", 300, 0.1, n=150)
    at = lambda d: datetime(2026, 10, d, tzinfo=timezone.utc)
    s = src("families:\n  a: {enabled: false}\n  b: {enabled: false}\n  c: {enabled: false}\n", rows,
            changed={"strategies/a": at(17), "strategies/b": at(10), "strategies/c": at(15)}, versions="abc")
    rs = W.rows(s, date(2026, 10, 18))
    assert [r.family for r in rs] == ["b", "c", "a"] and [r.age for r in rs] == [8, 3, 1]
    assert rs[0].due and not rs[1].due and rs[1].last_day and not rs[2].due and not rs[2].last_day
    text = W.render(rs[:1], date(2026, 10, 18), rs)
    assert "3 strategies and formations" in text and "1 OVER" in text and "1 on their LAST DAY" in text


def test_no_setting_makes_the_limit_longer_than_3_days():
    with pytest.raises(ValueError, match="hard limit"):
        W.rule("small_sample:\n  check_days: {value: 5, min: 1, max: 30}\n")


def test_record_writes_the_last_action(tmp_path):
    W.record(tmp_path, "a", "widened", date(2026, 10, 18))
    W.record(tmp_path, "b", "archived", date(2026, 10, 18))
    W.record(tmp_path, "a", "placebo read", date(2026, 10, 19))
    text = (tmp_path / W.WAITING).read_text(encoding="utf-8")
    assert "placebo read" in text and "widened" not in text and "archived" in text


def test_the_rule_refuses_values_outside_the_owners_bounds():
    with pytest.raises(ValueError):
        W.rule("small_sample:\n  check_days: {value: 7, min: 1, max: 3}\n")
    assert W.rule(EVIDENCE)["full_trades"] == 100 and W.rule(None)["size"] == 0.25
