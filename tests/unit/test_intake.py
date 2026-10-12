"""The free agents' drafts into the library (research/intake.py, T-64): judged, stamped, renamed, logged."""
import json
import os
import shutil
import time
from pathlib import Path

import yaml

from tradelab.research import harvester as hv
from tradelab.research import intake as I

ROOT = Path(__file__).resolve().parents[2]
STRATEGY = (ROOT / "research" / "brief" / "strategy_example.tsf.yaml").read_text(encoding="utf-8")
FORMATION = (ROOT / "research" / "brief" / "formation_example.yaml").read_text(encoding="utf-8")
TODAY = "2026-10-09"


def _repo(tmp_path):
    root, work = tmp_path / "TradeLab", tmp_path / "WebHarvester"
    shutil.copytree(ROOT / "config", root / "config")
    shutil.copytree(ROOT / "control", root / "control")
    for d in ("research", "results", "formations", "strategies/archive", "knowledge"):
        (root / d).mkdir(parents=True, exist_ok=True)
    (root / "research" / "topics.yaml").write_text("topics: []\n")
    (root / "knowledge" / "failed.md").write_text("- `rsi2_reversion` (2026-10-02): mean reversion lost after costs\n")
    (root / "research" / "dropped.jsonl").write_text(json.dumps({"fingerprint": "monday-effect", "title": "Monday effect",
                                                                 "reason": "faded"}) + "\n")
    existing = root / "strategies" / "donchian_trend"                 # the example's own rules, already ours
    existing.mkdir()
    (existing / "v1.tsf.yaml").write_text(STRATEGY, encoding="utf-8")
    work.mkdir()
    (work / "researcher.md").write_text("instructions")
    return root, work


def _variant(channel=30, name="donchian_trend") -> str:
    """The example with other rules (a different channel), under `name`."""
    d = yaml.safe_load(STRATEGY)
    d["params"]["channel"] = channel
    d["meta"]["id"] = name
    return yaml.safe_dump(d, sort_keys=False)


def _file(work, rel, text):
    p = work / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def test_a_report_brings_its_linked_files_and_its_draft_blocks(tmp_path):
    _, work = _repo(tmp_path)
    _file(work, "strategies/gold_breakout/v1.tsf.yaml", _variant(name="gold_breakout"))
    report = ("# t\n\n## 1 · STRATEGY · Gold breakout\n**File:** strategies/gold_breakout/v1.tsf.yaml\n"
              "## 2 · FORMATION · Inside bar\n```yaml\n" + FORMATION + "```\n"
              "## 3 · STRATEGY · Missing\n**File:** strategies/not_written/v1.tsf.yaml\n")
    ds = I.drafts(report, work)
    assert [(d.kind, d.name, d.item, d.via) for d in ds] == [("strategy", "gold_breakout", 1, "file"),
                                                              ("formation", "inside_bar_breakout", 2, "block")]
    assert ds[0].title == "Gold breakout"


def test_a_new_draft_is_imported_stamped_and_renamed_on_a_clash(tmp_path):
    root, work = _repo(tmp_path)
    _file(work, "strategies/donchian_trend/v1.tsf.yaml", _variant(30))
    rows = I.take(root, work, "explore-x", "## 4 · STRATEGY · A wider channel\n**File:** strategies/donchian_trend/v1.tsf.yaml\n",
                  today=TODAY)
    assert [(r["name"], r["state"], r["file"]) for r in rows] == [("h_donchian_trend", "imported", "strategies/h_donchian_trend/v1.tsf.yaml")]
    assert rows[0]["why"] == "renamed from donchian_trend" and rows[0]["source"] == "explore-x#4"
    doc = yaml.safe_load((root / "strategies" / "h_donchian_trend" / "v1.tsf.yaml").read_text(encoding="utf-8"))
    assert doc["meta"]["id"] == "h_donchian_trend" and doc["meta"]["source"] == "explore-x#4"
    assert doc["meta"]["author"] == "webharvester" and doc["meta"]["lineage"]["origin"] == "harvester"
    assert "h_donchian_trend: {enabled: false}   # harvested explore-x#4 2026-10-09" in (root / "control" / "portfolio.yaml").read_text()
    assert not (work / "strategies" / "donchian_trend").exists()          # the file left WebHarvester
    assert I.read_log(root)[-1]["state"] == "imported"
    again = I.take_one(root, I.Draft("strategy", "other_name", _variant(30), 1, "x", "block"), "t2", TODAY)
    assert again["state"] == "duplicate" and "h_donchian_trend" in again["why"]     # the same rules, another name


def test_a_drafts_close_aliases_are_renamed_so_they_run(tmp_path):
    root, _ = _repo(tmp_path)
    d = yaml.safe_load(_variant(25, "gold_exit"))
    d["close"].pop("take_profit", None)
    d["close"].update(exit={"trigger": "close < dc.mid[1]"},
                      breakeven={"at_r": 1.0})
    row = I.take_one(root, I.Draft("strategy", "gold_exit", yaml.safe_dump(d), 1, "x", "block"), "t", TODAY)
    assert row["state"] == "imported", row["why"]
    close = yaml.safe_load((root / row["file"]).read_text(encoding="utf-8"))["close"]
    assert "exit" not in close and "breakeven" not in close
    assert isinstance(close["exit_when"], str) and close["break_even"] == {"at_r": 1.0}


def test_a_general_drafts_first_line_names_its_symbols():
    meta = {"scope": {"type": "general"}, "description": "[GENERAL] XRPUSD only. Daily rule.\nMore words."}
    I._works_on(meta, ["XRPUSD"])
    assert meta["description"] == "[GENERAL] Works on: XRPUSD. XRPUSD only. Daily rule.\nMore words."
    ok = {"scope": {"type": "general"}, "description": "[GENERAL] Works on: XRPUSD. Fine."}
    I._works_on(ok, ["XRPUSD"])
    assert ok["description"] == "[GENERAL] Works on: XRPUSD. Fine."


def test_duplicates_refusals_and_invalid_drafts_are_logged_not_imported(tmp_path):
    root, work = _repo(tmp_path)

    def one(text, name="new_idea", title="t", kind="strategy"):
        return I.take_one(root, I.Draft(kind, name, text, 1, title, "block"), "topic", TODAY)

    assert one(STRATEGY)["why"] == "the same rules as donchian_trend@v1"
    assert one(_variant(25), title="Monday effect")["state"] == "duplicate"           # dropped before
    assert "failed.md names it" in one(_variant(26), name="rsi2_reversion")["why"]
    assert one(_variant(27) + "python: |\n  x = 1\n")["state"] == "refused"
    assert one(_variant(28), name="Bad-Name")["state"] == "refused"
    assert one("x" * (I.MAX_BYTES + 1))["state"] == "refused"
    assert one("- just\n- a list\n")["why"] == "not a YAML mapping"
    d = yaml.safe_load(_variant(29))
    d["session"].pop("max_hold")
    bad = one(yaml.safe_dump(d))
    assert bad["state"] == "invalid" and "E_HOLD_FOREVER" in bad["why"]
    assert not (root / "strategies" / "new_idea").exists()
    assert "new_idea" not in (root / "control" / "portfolio.yaml").read_text()


def test_a_formation_is_imported_untested_with_its_source(tmp_path):
    root, work = _repo(tmp_path)
    _file(work, "formations/inside_bar_breakout.yaml", FORMATION)
    (row,) = I.take(root, work, "chart-patterns", "## 7 · FORMATION · Inside bar\n**File:** formations/inside_bar_breakout.yaml\n",
                    today=TODAY)
    assert row["state"] == "imported" and row["file"] == "formations/inside_bar_breakout.yaml"
    doc = yaml.safe_load((root / "formations" / "inside_bar_breakout.yaml").read_text(encoding="utf-8"))
    assert doc["status"] == "untested" and doc["source"]["harvest"] == "chart-patterns#7"
    assert doc["source"]["ref"].startswith("priceaction.com")


def test_a_draft_its_dry_run_refuses_is_not_imported(tmp_path, monkeypatch):
    root, work = _repo(tmp_path)
    _file(work, "formations/inside_bar_breakout.yaml", FORMATION)
    monkeypatch.setattr(I, "_checker", lambda root, data: lambda doc, kind: "never fires: test")
    (row,) = I.take(root, work, "chart-patterns", "## 7 · FORMATION · Inside bar\n**File:** formations/inside_bar_breakout.yaml\n",
                    today=TODAY)
    assert row["state"] == "invalid" and row["why"] == "dry run: never fires: test"
    assert not (root / "formations" / "inside_bar_breakout.yaml").exists()


def test_while_the_lab_is_busy_drafts_wait_and_are_taken_later(tmp_path):
    root, work = _repo(tmp_path)
    data = root / "data"
    status = data / "research" / "status.json"
    status.parent.mkdir(parents=True)
    status.write_text(json.dumps({"left": {"tasks": 40, "eta_s": 13 * 3600}}))
    _file(work, "strategies/slow_idea/v1.tsf.yaml", _variant(40, "slow_idea"))
    (row,) = I.take(root, work, "t", "## 1 · STRATEGY · Slow\n**File:** strategies/slow_idea/v1.tsf.yaml\n", data, TODAY)
    assert row["state"] == "waiting" and not (root / "strategies" / "slow_idea").exists()
    assert I.take_waiting(root, data, TODAY) == []                     # still busy
    status.write_text(json.dumps({"left": {"tasks": 3, "eta_s": 600}}))
    (row,) = I.take_waiting(root, data, TODAY)
    assert row["state"] == "imported" and (root / "strategies" / "slow_idea" / "v1.tsf.yaml").exists()
    assert I.latest(root)["slow_idea"]["state"] == "imported"


def test_sync_imports_a_reports_drafts_and_lists_them(tmp_path):
    root, work = _repo(tmp_path)
    (work / "results").mkdir()
    _file(work, "strategies/gold_breakout/v1.tsf.yaml", _variant(35, "gold_breakout"))
    res = work / "results" / "gold-topic.md"
    res.write_text("# gold-topic\nSearched: x. Result: 1 items.\n\n## 1 · STRATEGY · Gold breakout\n"
                   "**File:** strategies/gold_breakout/v1.tsf.yaml\n" + "text " * 60, encoding="utf-8")
    os.utime(res, (time.time() - 60, time.time() - 60))
    assert hv.sync(root, work, root / "data")["collected"] == ["gold-topic"]
    inbox = (root / "research" / "inbox" / "free" / "gold-topic.md").read_text(encoding="utf-8")
    assert "## TradeLab import" in inbox and "Imported: `strategies/gold_breakout/v1.tsf.yaml`" in inbox
    md = (root / "results" / "HARVESTER.md").read_text(encoding="utf-8")
    assert "## Imports" in md and "| `strategies/gold_breakout/v1.tsf.yaml` | gold-topic#1 | testing |" in md


def test_the_backfill_puts_harvested_versions_behind_the_others(tmp_path):
    from tradelab.research.backfill import Backfill, Cell
    root, _ = _repo(tmp_path)
    for fam, origin in (("ours", "lab"), ("theirs", "harvester")):
        d = yaml.safe_load(_variant(30, fam))
        d["meta"]["lineage"] = {"parent": None, "origin": origin, "changes": []}
        (root / "strategies" / fam).mkdir()
        (root / "strategies" / fam / "v1.tsf.yaml").write_text(yaml.safe_dump(d), encoding="utf-8")
    bf = Backfill(root, root / "data", None)
    old = [Cell("donchian_trend", 1, "BTCUSD", "H1", "1Y", "strategies/donchian_trend/v1.tsf.yaml")]
    bf.note_new_versions(old)
    new = old + [Cell(f, 1, "BTCUSD", "H1", "1Y", f"strategies/{f}/v1.tsf.yaml") for f in ("theirs", "ours")]
    bf.note_new_versions(new)
    assert bf.state["priority"] == ["ours@v1"]                       # a new version jumps the queue, a harvested one doesn't
