import json

from tradelab.research import gate


def test_years_and_their_share():
    st = gate.year_stats(gate.years_of([("2020-03-01T00:00:00Z", 10.0), ("2020-09-01T00:00:00Z", -2.0),
                                        ("2021-01-01T00:00:00Z", 4.0), ("2022-01-01T00:00:00Z", -1.0)]))
    assert st == {"years": 3, "years_pos": 2, "best_year": "2020", "best_share": round(8.0 / 11.0, 3)}


def test_holdout_verdict():
    assert gate.holdout_verdict(9, 5.0) == "few"
    assert gate.holdout_verdict(10, 0.5) == "pass"
    assert gate.holdout_verdict(30, 0.0) == "weak"                      # at 0 is inside the noise
    assert gate.holdout_verdict(43, -9.2, 1.1) == "weak"                # -1.3 standard errors: not wholly below 0
    assert gate.holdout_verdict(43, -14.0, 1.1) == "fail"               # -1.94 standard errors
    assert gate.holdout_verdict(43, -9.2) == "weak" and gate.holdout_verdict(40, -12.0) == "fail"   # sd unknown: 1.0


def test_stress_and_yearly_read_what_the_lab_wrote(tmp_path):
    jobs = tmp_path / "results" / "jobs"
    jobs.mkdir(parents=True)
    (jobs / "auto-stress-fam-v2.md").write_text(
        "## By strategy and period (tracks pooled)\n| strategy | variant | period | N | R | m | note |\n|---|---|---|---|---|---|---|\n"
        "| fam@v2 | base | 5Y | 100 | +5.0 | +0.05 ±0.1 |  |\n| fam@v2 | base | 10Y | 300 | -4.5 | -0.01 ±0.1 |  |\n\n## Runs\n",
        encoding="utf-8")
    assert gate.stress(tmp_path) == {"fam@v2": (300, -4.5)}
    d = tmp_path / "data" / "research" / "backfill" / "fam" / "v2"
    d.mkdir(parents=True)
    (d / "EURUSD_H4_10Y.json").write_text(json.dumps({"trade_fields": ["open", "exit", "side", "r"], "trade_log": [
        ["2020-01-01", "2020-01-02", "long", 3.0], ["2021-01-01", "2021-01-02", "long", -1.0]]}), encoding="utf-8")
    assert gate.yearly(tmp_path / "data") == {"fam@v2": {"years": 2, "years_pos": 1, "best_year": "2020", "best_share": 1.5, "r_sd": ""}}


def test_csv_round_trip_and_enable(tmp_path, monkeypatch):
    (tmp_path / "control").mkdir()
    (tmp_path / "control" / "portfolio.yaml").write_text(
        "families:\n  fam: {enabled: false}\n  other: {enabled: false}\n", encoding="utf-8")
    rows = {"fam@v1": {"variant": "fam@v1", "ho_n": 30, "ho_r": 4.0, "ho_verdict": "pass", "ho_at": "2026-10-27"},
            "fam@v2": {"variant": "fam@v2", "ho_n": 30, "ho_r": -20.0, "ho_verdict": "fail", "ho_at": "2026-10-27"},
            "other@v1": {"variant": "other@v1", "ho_n": 3, "ho_r": 1.0, "ho_verdict": "few", "ho_at": "2026-10-27"}}
    (tmp_path / "results" / "data").mkdir(parents=True)
    (tmp_path / gate.CSV).write_text(gate.csv_text(rows), encoding="utf-8")
    assert gate.read(tmp_path)["fam@v1"]["ho_r"] == 4.0
    monkeypatch.setattr(gate, "judged", lambda root, rows: {"fam@v1": ("keep", "ok")})
    out = gate.enable(tmp_path)
    text = (tmp_path / "control" / "portfolio.yaml").read_text(encoding="utf-8")
    assert "fam: {" in text and "enabled: true" in text and "champion: v1" in text and "prune: [v2]" in text
    assert "other: {enabled: false}" in text and len(out) == 2


def test_enable_skips_a_pass_the_rule_would_archive(tmp_path, monkeypatch):
    (tmp_path / "control").mkdir()
    (tmp_path / "control" / "portfolio.yaml").write_text("families:\n  fam: {enabled: false}\n", encoding="utf-8")
    (tmp_path / "results" / "data").mkdir(parents=True)
    (tmp_path / gate.CSV).write_text(gate.csv_text(
        {"fam@v1": {"variant": "fam@v1", "ho_n": 30, "ho_r": 4.0, "ho_verdict": "pass", "ho_at": "2026-10-27"}}), encoding="utf-8")
    monkeypatch.setattr(gate, "judged", lambda root, rows: {"fam@v1": ("archive", "5 of 10 years")})
    out = gate.enable(tmp_path)
    assert "fam: {enabled: false}" in (tmp_path / "control" / "portfolio.yaml").read_text(encoding="utf-8")
    assert out == ["fam@v1: not enabled (the Lab's rule says archive)"]


def test_open_all_lists_every_visible_version(tmp_path):
    for fam, v in (("a", 1), ("a", 2), ("b", 1)):
        d = tmp_path / "strategies" / fam
        d.mkdir(parents=True, exist_ok=True)
        (d / f"v{v}.tsf.yaml").write_text("x: 1\n", encoding="utf-8")
    (tmp_path / "strategies" / "archive" / "c").mkdir(parents=True)
    (tmp_path / "strategies" / "archive" / "c" / "v1.tsf.yaml").write_text("x: 1\n", encoding="utf-8")
    assert gate._visible(tmp_path) == ["a@v1", "a@v2", "b@v1"]
    assert gate._settings(tmp_path) == {}
    (tmp_path / "control").mkdir()
    (tmp_path / "control" / "gate.yaml").write_text("open_all: true\nper_cycle: 8\n", encoding="utf-8")
    assert gate._eligible(tmp_path, {}) == ["a@v1", "a@v2", "b@v1"]
    assert gate._settings(tmp_path)["per_cycle"] == 8


def test_rejudge_and_sd(tmp_path):
    rows = {"a@v1": {"variant": "a@v1", "ho_n": 43, "ho_r": -9.2, "ho_verdict": "fail", "ho_at": "2026-10-27", "r_sd": 1.1},
            "a@v2": {"variant": "a@v2", "ho_n": 43, "ho_r": -14.0, "ho_verdict": "pass", "ho_at": "2026-10-27", "r_sd": 1.1},
            "b@v1": {"variant": "b@v1"}}
    gate.rejudge(tmp_path, rows)
    assert (rows["a@v1"]["ho_verdict"], rows["a@v2"]["ho_verdict"], rows["b@v1"].get("ho_verdict")) == ("weak", "fail", None)
    assert gate._sd([1.0, -1.0] * 15) == 1.017 and gate._sd([1.0] * 5) == ""
    (tmp_path / "control").mkdir()
    (tmp_path / "control" / "gate.yaml").write_text("fail_z: 1.0\n", encoding="utf-8")
    gate.rejudge(tmp_path, rows)
    assert rows["a@v1"]["ho_verdict"] == "fail"


def test_yearly_counts_a_trade_on_two_tracks_once(tmp_path):
    import json
    d = tmp_path / "data" / "research" / "backfill" / "fam" / "v1"
    d.mkdir(parents=True)
    log = [["2020-01-02T09:55:00", "2020-01-02T10:20:00", "short", 1.0]]
    for tf in ("M1", "M5"):
        (d / f"USDJPY_{tf}_10Y.json").write_text(json.dumps({"trade_log": log}))
    assert gate.yearly(tmp_path / "data")["fam@v1"]["years"] == 1
    import tradelab.research.gate as g
    assert g.year_stats(g.years_of([("2020-01-02", 1.0)]))["years"] == 1
