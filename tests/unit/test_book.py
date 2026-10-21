"""research/book.py: the book's daily R streams, its map, the marginal test, the exam and the panel's card (PLAN.md direction 11
parts 1-3, 5, 6)."""
import math
import random
from datetime import date, datetime, timezone

import pytest

from tradelab.evolver.score import score, sd_day
from tradelab.research import book as B

D0 = (date(2016, 1, 4) - date(1970, 1, 1)).days          # a Monday
GOLD = [(d - date(1970, 1, 1)).days for d in B.WINDOWS["gold fall 2020-08..2022-09"]]


def weekdays(years=10):
    return [D0 + i for i in range(365 * years) if (D0 + i + 3) % 7 < 5]      # 1970-01-01 was a Thursday


def lib(seed=1):
    """a, b: one bet (a shared daily drift); c, d: independent edges, except that c and d move together only in
    gold's 2020-22 fall (one bet there, not over 10Y)."""
    rnd = random.Random(seed)
    s = {n: {} for n in ("a@v1", "b@v1", "c@v1", "d@v1")}
    for d in weekdays():
        drift = rnd.gauss(0.05, 1)
        s["a@v1"][d] = drift + rnd.gauss(0, 0.5)
        s["b@v1"][d] = drift + rnd.gauss(0, 0.5)
        if GOLD[0] <= d <= GOLD[1]:
            shock = rnd.gauss(-0.05, 1)
            s["c@v1"][d], s["d@v1"][d] = 0.9 * shock + rnd.gauss(0, 0.45), 0.9 * shock + rnd.gauss(0, 0.45)
        else:
            s["c@v1"][d], s["d@v1"][d] = rnd.gauss(0.05, 1), rnd.gauss(0.05, 1)
    return s


ROLES = {"a@v1": "demo", "b@v1": "demo", "c@v1": "demo", "d@v1": "candidate"}


def test_the_daily_csv_keeps_zero_days_and_leaves_days_without_bars_blank(tmp_path):
    s = {"x@v1": {D0: 0.0, D0 + 1: 1.25}, "y@v2": {D0 + 1: -0.5, D0 + 2: 0.0}}
    text = B.daily_csv(s)
    assert text.splitlines() == ["date,x@v1,y@v2", "2016-01-04,0,", "2016-01-05,1.25,-0.5", "2016-01-06,,0"]
    (tmp_path / B.DAILY).parent.mkdir(parents=True)
    (tmp_path / B.DAILY).write_text(text, encoding="utf-8")
    assert B.read_daily(tmp_path) == s


def test_drawdown_in_own_swing_and_days_under_water():
    s = {D0: 1.0, D0 + 1: -1.0, D0 + 2: -1.0, D0 + 5: 3.0, D0 + 6: -0.5}
    dd, days = B.drawdown(s)
    assert dd == pytest.approx(2.0 / sd_day(s))
    assert days == 2                                      # the high of day 0, below it until day 2; day 5 is a new high
    assert B.drawdown({}) == (None, 0)


def test_scaled_is_equal_swing_and_keeps_the_score():
    s = lib()["a@v1"]
    z = B.scaled(s)
    assert sd_day(z) == pytest.approx(1.0) and score(z) == pytest.approx(score(s))
    assert B.scaled({D0: 0.0, D0 + 1: 0.0}) is None


def test_one_bet_is_one_cluster_and_independent_edges_gain_together():
    res = B.analyse(sorted(lib()), ROLES, lib())
    w = res["windows"]["10Y"]
    groups = [c["members"] for c in w["clusters"]]
    assert ["a@v1", "b@v1"] in groups and ["c@v1"] in groups and ["d@v1"] in groups
    one = next(c for c in w["clusters"] if len(c["members"]) == 2)
    assert one["gain"] < 1.15                             # a duplicate adds almost nothing
    assert w["books"]["wide"]["members"] == sorted(lib()) and w["books"]["demo"]["members"] == ["a@v1", "b@v1", "c@v1"]
    assert res["members"]["d@v1"]["role"] == "candidate"
    rnd = random.Random(7)
    ind = {n: {d: rnd.gauss(0.05, 1) for d in weekdays()} for n in ("e@v1", "f@v1")}
    two = B._book(sorted(ind), {n: B.scaled(v) for n, v in ind.items()}, ind)
    assert two["gain"] == pytest.approx(math.sqrt(2), abs=0.25)  # √2 for two independent edges


def test_a_pair_that_is_one_bet_only_in_a_bad_window_is_named_there():
    res = B.analyse(sorted(lib()), ROLES, lib())
    gold = res["windows"]["gold fall 2020-08..2022-09"]
    assert ("c@v1", "d@v1") in gold["new_pairs"] and ("a@v1", "b@v1") not in gold["new_pairs"]
    assert ["c@v1", "d@v1"] in [c["members"] for c in gold["clusters"]]
    assert all(len(p) == 2 for p in gold["new_pairs"])


def test_a_member_without_swing_or_series_is_left_out():
    s = lib()
    s["z@v1"] = {D0: 0.0, D0 + 1: 0.0}
    res = B.analyse(sorted(s) + ["missing@v1"], ROLES, s)
    assert set(res["members"]) == set(lib())


def test_write_once_a_day_and_only_when_changed(tmp_path, monkeypatch):
    s = lib()
    monkeypatch.setattr(B, "streams", lambda root, data: (sorted(s), ROLES, s, {n: 500 for n in s}))
    now = datetime(2026, 10, 18, 3, tzinfo=timezone.utc)
    assert B.write(tmp_path, tmp_path, now) is True
    md = (tmp_path / B.MD).read_text(encoding="utf-8")
    assert md.startswith("# BOOK · 2026-10-18 03:00 UTC · book v3") and "## bear 2022" in md and "| C1 | a@v1, b@v1 |" in md
    assert B.read_daily(tmp_path)["a@v1"] == pytest.approx(s["a@v1"], abs=1e-4)
    rows = (tmp_path / B.CSV).read_text(encoding="utf-8").splitlines()
    assert rows[0] == ",".join(B.COLS) and any(r.startswith("10Y,cluster,C1,a@v1;b@v1,") for r in rows)
    assert B.write(tmp_path, tmp_path, now) is False                 # done today
    assert B.write(tmp_path, tmp_path, now, force=True) is False     # the same numbers


def test_an_empty_library_writes_an_empty_map(tmp_path, monkeypatch):
    monkeypatch.setattr(B, "streams", lambda root, data: ([], {}, {}, {}))
    assert B.write(tmp_path, tmp_path, datetime(2026, 10, 18, tzinfo=timezone.utc)) is True
    assert "## The members: 0" in (tmp_path / B.MD).read_text(encoding="utf-8")
    assert (tmp_path / B.DAILY).read_text(encoding="utf-8") == "date\n"


def edges(drifts: dict[str, float], seed=3):
    """Independent daily edges: {name: drift} at a daily sd of 1."""
    rnd = random.Random(seed)
    return {n: {d: rnd.gauss(mu, 1) for d in weekdays()} for n, mu in drifts.items()}


def test_a_strong_independent_edge_raises_the_book_and_noise_or_a_duplicate_does_not():
    s = edges({"a@v1": 0.05, "b@v1": 0.05, "c@v1": 0.05, "good@v1": 0.15, "noise@v1": 0.0})
    s["copy@v1"] = {d: r + random.Random(d).gauss(0, 0.1) for d, r in s["a@v1"].items()}
    roles = {n: "demo" if n in ("a@v1", "b@v1", "c@v1") else "candidate" for n in s}
    rows = {r["name"]: r for r in B.marginal(sorted(s), roles, s, {n: 500 for n in s})}
    good, noise, copy = rows["good@v1"], rows["noise@v1"], rows["copy@v1"]
    assert good["ok"] and good["z"] >= 1.3 and good["score_with"] > good["score_without"] and good["against"] == 3
    assert not noise["ok"] and noise["z"] < 0
    assert not copy["ok"] and copy["z"] < 1.3            # one bet with a member: it only doubles a's swing
    assert rows["a@v1"]["against"] == 2                  # a demo member: against the other two (leave one out)
    order = [r["name"] for r in B.marginal(sorted(s), roles, s)]
    assert order[0] == "good@v1" and order[-1] == "noise@v1"


def test_the_trade_floor_and_a_book_too_small_to_join():
    s = edges({"a@v1": 0.05, "b@v1": 0.05, "good@v1": 0.15})
    roles = {"a@v1": "demo", "b@v1": "candidate", "good@v1": "candidate"}
    rows = {r["name"]: r for r in B.marginal(sorted(s), roles, s, {"a@v1": 500, "b@v1": 500, "good@v1": 60})}
    assert not rows["good@v1"]["ok"] and "60 trades < 100" in rows["good@v1"]["why"] and rows["good@v1"]["z"] > 1.3
    assert rows["a@v1"]["z"] is None and "no book to join" in rows["a@v1"]["why"]    # the only demo member
    assert not rows["a@v1"]["fdr"] and rows["a@v1"]["p"] is None


def test_bh_over_the_batch():
    assert B.bh_cut([0.001, 0.02, 0.5, None], 0.10) == 0.02          # 0.02 ≤ 0.10 × 2/4
    assert B.bh_cut([0.2, 0.5, None], 0.10) == -1.0
    s = edges({"a@v1": 0.05, "b@v1": 0.05, "good@v1": 0.2, "noise@v1": 0.0})
    roles = {"a@v1": "demo", "b@v1": "demo", "good@v1": "candidate", "noise@v1": "candidate"}
    rows = {r["name"]: r for r in B.marginal(sorted(s), roles, s)}
    assert rows["good@v1"]["fdr"] and not rows["noise@v1"]["fdr"]


def test_the_report_ranks_the_marginal_test(tmp_path, monkeypatch):
    s = edges({"a@v1": 0.05, "b@v1": 0.05, "good@v1": 0.15, "noise@v1": 0.0})
    roles = {"a@v1": "demo", "b@v1": "demo", "good@v1": "candidate", "noise@v1": "candidate"}
    monkeypatch.setattr(B, "streams", lambda root, data: (sorted(s), roles, s, {n: 500 for n in s}))
    assert B.write(tmp_path, tmp_path, datetime(2026, 10, 19, tzinfo=timezone.utc)) is True
    md = (tmp_path / B.MD).read_text(encoding="utf-8")
    assert "## The marginal test (10Y)" in md and "**Raise the demo book by ≥ 1.3 se:** good@v1 (" in md
    assert "| 1 | good@v1 | candidate |" in md and "(1 of 2 candidates)" in md
    assert "| marginal |" in md and " ✓" in md.split("| good@v1 | candidate |")[1].split("\n")[0]
    rows = (tmp_path / B.CSV).read_text(encoding="utf-8").splitlines()
    assert rows[0].endswith(",note,marginal")
    good = next(r for r in rows if r.startswith("10Y,member,good@v1,"))
    assert "pass; fdr" in good and float(good.rsplit(",", 1)[1]) >= 1.3


def test_the_placebo_passes_an_edge_and_fails_noise_and_is_repeatable():
    s = edges({"a@v1": 0.08, "b@v1": 0.08, "n1@v1": 0.0, "n2@v1": 0.0})
    good = B.placebo([s["a@v1"], s["b@v1"]], draws=400)
    assert good["ok"] and good["beat"] >= 0.95 and good["score"] > good["q95"] and good["p"] < 0.05
    assert good["q95"] == pytest.approx(1.645, abs=0.35)                 # no edge: the null is about N(0, 1)
    noise = B.placebo([s["n1@v1"], s["n2@v1"]], draws=400)
    assert not noise["ok"] and noise["p"] > 0.05
    assert B.placebo([s["a@v1"], s["b@v1"]], draws=400) == good          # the same seed, the same numbers
    assert B.placebo([{D0: 0.0}]) is None and B.placebo([{D0: 1.0, D0 + 1: 1.0}]) is None


def test_the_worst_drawdown_from_its_high_to_its_recovery():
    s = {D0: 2.0, D0 + 1: -1.0, D0 + 2: 1.5, D0 + 3: -1.0, D0 + 4: -2.0, D0 + 7: -0.5, D0 + 9: 4.0, D0 + 10: -0.5}
    w = B.worst_drawdown(s)
    assert w["dd"] == pytest.approx(3.5 / sd_day(s))                     # 2.5 → -1.0 at day 7
    assert (w["peak"], w["trough"], w["back"], w["days"]) == (D0 + 2, D0 + 7, D0 + 9, 7)
    still = B.worst_drawdown({D0: 1.0, D0 + 1: -0.5, D0 + 3: -1.0})
    assert still["back"] is None and still["days"] == 3                   # still under water: to the last day
    assert B.worst_drawdown({D0: 1.0, D0 + 1: 2.0}) is None and B.worst_drawdown({}) is None


def test_the_exam_of_both_books_at_equal_swing_and_hrp():
    s = edges({"a@v1": 0.05, "b@v1": 0.05, "c@v1": 0.05})
    bad = {d for d in weekdays() if B.to_date(d).year == 2018}
    for n in s:                                                          # every member loses in 2018
        s[n] = {d: (r - 0.4 if d in bad else r) for d, r in s[n].items()}
    roles = {"a@v1": "demo", "b@v1": "candidate", "c@v1": "candidate"}
    rows = {(e["book"], e["scheme"]): e for e in B.exam(sorted(s), roles, s)}
    assert set(rows) == {("demo", "equal_swing"), ("wide", "equal_swing"), ("wide", "hrp")}   # hrp needs two
    wide = rows["wide", "equal_swing"]
    assert wide["members"] == sorted(s) and wide["placebo"]["draws"] == B.EXAM_DRAWS
    assert wide["years"][2018] < -1
    assert set(wide["years"]) == {*B.TREND_FELL, "all"} and wide["years"][2018] < wide["years"][2020]
    assert sum(rows["wide", "hrp"]["weights"].values()) > 0 and wide["worst"]["days"] > 0


def test_the_report_shows_the_exam_of_the_demo_and_the_wide_book(tmp_path, monkeypatch):
    s = edges({"a@v1": 0.05, "b@v1": 0.05, "good@v1": 0.15})
    roles = {"a@v1": "demo", "b@v1": "demo", "good@v1": "candidate"}
    monkeypatch.setattr(B, "streams", lambda root, data: (sorted(s), roles, s, {n: 500 for n in s}))
    assert B.write(tmp_path, tmp_path, datetime(2026, 10, 20, tzinfo=timezone.utc)) is True
    md = (tmp_path / B.MD).read_text(encoding="utf-8")
    exam = md.split("## The book's exam (10Y)")[1].split("\n## ")[0]
    for bk in ("demo", "wide"):
        part = exam.split(f"**The {bk} book**")[1].split("**The ")[0]
        for line in ("- Placebo: equal_swing ", "; hrp ", "- Worst drawdown: equal_swing ", "- The years the trend fell: "):
            assert line in part, (bk, line)
        assert "**pass**" in part.split("- Placebo:")[1].split("\n")[0]
    rows = (tmp_path / B.CSV).read_text(encoding="utf-8").splitlines()
    assert any(r.startswith("10Y,exam,demo hrp,a@v1;b@v1,") and "placebo q95" in r and "2018 " in r for r in rows)


def test_the_card_reads_back_the_report_it_was_written_from(tmp_path, monkeypatch):
    s = edges({"a@v1": 0.05, "b@v1": 0.05, "good@v1": 0.15})
    s["copy@v1"] = {d: r + random.Random(d).gauss(0, 0.1) for d, r in s["a@v1"].items()}   # one bet with a
    roles = {"a@v1": "demo", "b@v1": "demo", "good@v1": "candidate", "copy@v1": "candidate"}
    monkeypatch.setattr(B, "streams", lambda root, data: (sorted(s), roles, s, {n: 500 for n in s}))
    assert B.write(tmp_path, tmp_path, datetime(2026, 10, 21, 0, 9, tzinfo=timezone.utc)) is True
    c = B.card(tmp_path)
    assert (c["at"], c["v"], c["z"]) == ("2026-10-21 00:09 UTC", B.BOOK_V, 1.3)
    books = {b["name"]: b for b in c["books"]}
    assert books["demo"]["k"] == 2 and books["wide"]["k"] == 4 and books["demo"]["gain"] > 1
    res = B.analyse(sorted(s), roles, s, {n: 500 for n in s})                 # the same numbers as BOOK.md
    assert books["wide"]["score"] == pytest.approx(res["windows"]["10Y"]["books"]["wide"]["score"], abs=1e-4)
    exam = {(e["book"], e["scheme"]): e for e in c["exam"]}
    assert set(exam) == {(e["book"], e["scheme"]) for e in res["exam"]}
    es = exam["demo", "equal_swing"]
    assert es["ok"] and es["beat"] >= 0.95 and es["days"] > 0 and es["fell"] is not None
    assert [y for y, _ in es["years"]] == list(B.TREND_FELL) and (es["peak"], es["back"]) != (None, None)
    m = {x["name"]: x for x in c["members"]}
    assert m["good@v1"]["ok"] and m["good@v1"]["z"] >= 1.3 and [x["name"] for x in c["up"]] == ["good@v1"]
    assert m["copy@v1"]["bet"] == ["a@v1"] and m["a@v1"]["bet"] == ["copy@v1"] and m["b@v1"]["bet"] == []
    assert c["bets"] == [["a@v1", "copy@v1"]] and c["drag"] == []


def test_the_card_is_none_without_a_book_or_with_a_file_it_cannot_read(tmp_path):
    assert B.card(tmp_path) is None
    (tmp_path / B.CSV).parent.mkdir(parents=True)
    (tmp_path / B.CSV).write_text("window,kind\n10Y,member\n", encoding="utf-8")       # an older or broken shape
    assert B.card(tmp_path) is None
    (tmp_path / B.CSV).write_text(",".join(B.COLS) + "\n", encoding="utf-8")         # a header, no rows
    assert B.card(tmp_path) is None
