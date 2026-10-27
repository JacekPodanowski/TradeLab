"""The Event Lab part 3 (formations/eventlab.py): event studies filed per covered kind, news-avoid jobs per family."""
from datetime import date, datetime, timezone
from pathlib import Path

import pytest
import yaml

from tradelab import events as ev
from tradelab.formations import eventlab
from tradelab.formations.spec import detect_doc
from tradelab.strategy.validate import validate_file

ROOT = Path(__file__).resolve().parents[2]
NOW = datetime(2026, 10, 27, tzinfo=timezone.utc)          # the 10Y period: 2016-04 .. 2026-04
YEARS = range(2016, 2027)


def _cal(**kinds) -> ev.Calendar:
    """kind=years: an event on the 15th of every month (a weekday is not needed here) of those years."""
    out = []
    for kind, years in kinds.items():
        for y in years:
            out += [ev.make_event(kind, date(y, m, 15), "14:00" if ev.KINDS[kind].time is None else None)
                    for m in range(1, 13)]
    return ev.Calendar(out)


def test_covered_kinds_needs_every_year_of_the_period():
    cal = _cal(OPEX=YEARS, FOMC=[2026], CPI=range(2017, 2027))
    s, e = eventlab._period(NOW)
    assert eventlab.covered_kinds(cal, s, e) == ["OPEX"]


def test_files_only_what_the_calendar_can_answer(tmp_path):
    assert eventlab.file_formations(tmp_path, NOW, _cal(OPEX=YEARS, FOMC=[2026])) == ["event_opex_pre"]
    assert eventlab.file_formations(tmp_path, NOW, _cal(OPEX=YEARS)) == []          # never written twice
    got = eventlab.file_formations(tmp_path, NOW, _cal(OPEX=YEARS, FOMC=YEARS))
    assert got == ["event_fomc_pre", "event_fomc_post"]
    doc = yaml.safe_load((tmp_path / "formations" / "event_fomc_pre.yaml").read_text(encoding="utf-8"))
    assert doc["status"] == "untested" and doc["source"]["type"] == "paper"


def test_an_archived_study_is_not_filed_again(tmp_path):
    (tmp_path / "formations" / "archive").mkdir(parents=True)
    (tmp_path / "formations" / "archive" / "event_opex_pre.yaml").write_text("id: event_opex_pre\n")
    assert eventlab.file_formations(tmp_path, NOW, _cal(OPEX=YEARS)) == []


def test_too_few_events_spend_no_trial(tmp_path):
    few = ev.Calendar([ev.make_event("OPEX", date(y, 6, 15)) for y in YEARS])           # 10 x 2 symbols < 100
    assert eventlab.file_formations(tmp_path, NOW, few) == []


@pytest.mark.parametrize("kind,window", [(k, w) for k, (_, ws) in eventlab.STUDIES.items() for w in ws])
def test_every_study_compiles_in_the_engine(kind, window, tmp_path):
    f = eventlab.formation_doc(kind, window)
    assert f["id"] == f"event_{kind.lower()}_{window}"
    p = tmp_path / "v1.tsf.yaml"
    p.write_text(yaml.safe_dump(detect_doc(f), sort_keys=False), encoding="utf-8")
    rep = validate_file(p, root=ROOT)
    assert rep.ok, "\n".join(str(i) for i in rep.errors)


def test_the_pre_window_closes_before_the_event():
    f = eventlab.formation_doc("FOMC", "pre")
    assert f["detect"]["long"] == "minutes_to(FOMC) <= 1440 and minutes_to(FOMC) > 1380"
    assert f["claim"]["horizon"] == "23h"                 # the detect bar's close + 23 h is 0-60 min before it


def test_avoid_filters():
    assert eventlab.avoid_filters(["OPEX", "US_HOLIDAY", "INDEX_REBALANCE"]) == {
        "no_holiday_day": "not event(US_HOLIDAY)", "no_opex_day": "not event(OPEX)"}
    got = eventlab.avoid_filters(["FOMC", "CPI"])
    assert got["avoid_fomc"] == "minutes_to(FOMC) > 30 and minutes_since(FOMC) > 30"
    assert got["avoid_releases"].count("minutes_to") == 2
    assert eventlab.avoid_filters([]) == {}


def _family(tmp_path, monkeypatch, symbols=("NAS100",), tfs=("M5",)):
    d = tmp_path / "strategies" / "fam"
    d.mkdir(parents=True)
    (d / "v2.tsf.yaml").write_text(yaml.safe_dump({"market": {"symbols": list(symbols), "timeframes": list(tfs)}}))
    import tradelab.research.candidates as c
    monkeypatch.setattr(c, "candidates", lambda root: ["fam@v1", "fam@v2"])
    return tmp_path / "control" / "jobs" / "auto-news-fam-v2.yaml"


def test_one_avoid_job_per_family_rewritten_only_when_its_filters_change(tmp_path, monkeypatch):
    p = _family(tmp_path, monkeypatch)
    assert eventlab.write_avoid_jobs(tmp_path, NOW, _cal(OPEX=YEARS)) == ["auto-news-fam-v2"]   # the newest one
    doc = yaml.safe_load(p.read_text(encoding="utf-8"))
    assert doc["job"] == "filter" and doc["strategies"] == ["fam@v2"] and doc["periods"] == ["5Y", "10Y"]
    assert doc["filters"] == {"no_opex_day": "not event(OPEX)"}
    assert eventlab.write_avoid_jobs(tmp_path, NOW, _cal(OPEX=YEARS)) == []
    assert eventlab.write_avoid_jobs(tmp_path, NOW, _cal(OPEX=YEARS, FOMC=YEARS)) == ["auto-news-fam-v2"]
    assert "avoid_fomc" in yaml.safe_load(p.read_text(encoding="utf-8"))["filters"]


def test_a_big_family_gets_one_combined_filter(tmp_path, monkeypatch):
    p = _family(tmp_path, monkeypatch, symbols=[f"S{i}" for i in range(10)], tfs=("M5", "M15"))
    eventlab.write_avoid_jobs(tmp_path, NOW, _cal(OPEX=YEARS, US_HOLIDAY=YEARS, FOMC=YEARS, CPI=YEARS))
    doc = yaml.safe_load(p.read_text(encoding="utf-8"))
    assert list(doc["filters"]) == ["avoid_events"] and doc["periods"] == ["10Y"]


def test_no_covered_kind_writes_no_job(tmp_path, monkeypatch):
    _family(tmp_path, monkeypatch)
    assert eventlab.write_avoid_jobs(tmp_path, NOW, _cal(FOMC=[2026])) == []
