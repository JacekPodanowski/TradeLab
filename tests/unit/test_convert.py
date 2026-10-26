"""The one-time converter (research/convert.py): waiting reports -> jobs -> draft files -> imported under the original."""
import json
import os
import shutil
import time
from pathlib import Path

import yaml

from tradelab.research import convert as C
from tradelab.research import harvester as hv

ROOT = Path(__file__).resolve().parents[2]
STRATEGY = (ROOT / "research" / "brief" / "strategy_example.tsf.yaml").read_text(encoding="utf-8")


def _repo(tmp_path):
    root, work = tmp_path / "TradeLab", tmp_path / "WebHarvester"
    shutil.copytree(ROOT / "config", root / "config")
    shutil.copytree(ROOT / "control", root / "control")
    for d in ("research/inbox/free", "results", "formations", "strategies", "knowledge"):
        (root / d).mkdir(parents=True, exist_ok=True)
    (root / "research" / "topics.yaml").write_text("topics: []\n")
    inbox = root / "research" / "inbox" / "free"
    (inbox / "gold-ideas.md").write_text(
        "# gold-ideas\nSearched: x.\n\n## 1 · STRATEGY · Gold channel break\n**Rules:** 30-bar channel\n"
        "## 2 · LEAD · Something\n\n## TradeLab draft check\n\n- old lines\n", encoding="utf-8")
    (inbox / "broker-costs.md").write_text("# broker-costs\n## 1 · RULE · IC is cheap\n", encoding="utf-8")
    work.mkdir()
    (work / "researcher.md").write_text("instructions")
    return root, work


def test_prepare_queues_only_reports_with_strategies_or_formations(tmp_path):
    root, work = _repo(tmp_path)
    r = C.prepare(root, work, root / "data")
    assert r["queued"] == ["gold-ideas"] and "broker-costs" in r["skipped"]
    job = (work / "convert" / "gold-ideas.md").read_text(encoding="utf-8")
    assert "Gold channel break" in job and "results/convert-gold-ideas.md" in job and "Do not search the web" in job
    assert "old lines" not in job                                     # TradeLab's own sections cut off
    assert C.prepare(root, work, root / "data")["queued"] == []        # once


def test_a_catalogue_is_split_into_jobs_of_eight_with_its_context(tmp_path):
    root, work = _repo(tmp_path)
    items = "".join(f"### {n} · Pattern {n}\n**Rules:** shape {n}\n\n" for n in range(1, 21))
    (root / "research" / "inbox" / "free" / "chart-patterns.md").write_text(
        "# chart-patterns\n## How to read this file\nthe evidence backbone\n\n## A · Reversals (20)\n\n" + items,
        encoding="utf-8")
    r = C.prepare(root, work, root / "data")
    assert [j for j in r["queued"] if j.startswith("chart")] == ["chart-patterns__1", "chart-patterns__2", "chart-patterns__3"]
    j2 = (work / "convert" / "chart-patterns__2.md").read_text(encoding="utf-8")
    assert "the evidence backbone" in j2 and "### 9 · Pattern 9" in j2 and "### 16 · Pattern 16" in j2
    assert "### 8 · Pattern 8" not in j2 and "### 17 ·" not in j2 and "catalogue of formations" in j2
    assert C.original("chart-patterns__2") == "chart-patterns"


def test_the_harvester_runs_convert_jobs_before_any_topic(tmp_path, monkeypatch):
    _, work = _repo(tmp_path)
    (work / "convert").mkdir()
    (work / "queue").mkdir()
    (work / "results").mkdir()
    (work / "queue" / "a-real-topic.md").write_text("<!-- order: 1 -->\n# a-real-topic\n")
    for tid in ("a-report", "b-report"):
        (work / "convert" / f"{tid}.md").write_text("job")
    calls = []

    def agent(cmd, w, limit, info=None):
        prompt = cmd[-1]
        calls.append(prompt.split("convert/")[1].split(".md")[0] if "convert/" in prompt else "topic")
        if "convert/a-report" in prompt:
            (w / "results" / "convert-a-report.md").write_text("# convert-a-report\n## 1 · STRATEGY · x\nNo file: vague\n")
        return ""
    monkeypatch.setattr(hv, "_agent", agent)
    assert hv.step(work, models=["m"]) == "done" and calls == ["a-report"]
    assert not (work / "convert" / "a-report.md").exists()
    assert hv.step(work, models=["m"]) == "reset"                       # b-report: its first failed try
    assert hv.step(work, models=["m"]) == "failed" and (work / "convert" / "failed" / "b-report.md").exists()
    st = hv.read_state(work)
    assert st["converts"]["a-report"]["status"] == "done" and st["converts"]["b-report"]["tries"] == 2
    st["limited_until"] = None
    hv._write_state(work, st)
    assert hv.step(work, models=["m"]) == "reset" and calls[-1] == "topic"   # only now the real topic


def test_the_sync_imports_a_converted_report_under_the_original(tmp_path):
    root, work = _repo(tmp_path)
    (work / "results").mkdir()
    d = yaml.safe_load(STRATEGY)
    d["meta"]["id"] = "gold_channel_break"
    d["params"]["channel"] = 30
    p = work / "strategies" / "gold_channel_break" / "v1.tsf.yaml"
    p.parent.mkdir(parents=True)
    p.write_text(yaml.safe_dump(d), encoding="utf-8")
    res = work / "results" / "convert-gold-ideas.md"
    res.write_text("# convert-gold-ideas\n## 1 · STRATEGY · Gold channel break\n**File:** strategies/gold_channel_break/v1.tsf.yaml\n",
                   encoding="utf-8")
    os.utime(res, (time.time() - 60, time.time() - 60))
    assert hv.sync(root, work, root / "data")["collected"] == ["convert-gold-ideas"]
    inbox = root / "research" / "inbox" / "free"
    orig = (inbox / "gold-ideas.md").read_text(encoding="utf-8")
    assert orig.startswith("# gold-ideas") and "## TradeLab import" in orig and "gold_channel_break" in orig
    assert not (inbox / "convert-gold-ideas.md").exists() and not res.exists()
    assert (root / "strategies" / "gold_channel_break" / "v1.tsf.yaml").exists()
    row = json.loads((root / "research" / "intake.jsonl").read_text().splitlines()[-1])
    assert row["source"] == "gold-ideas#1" and row["state"] == "imported"
    assert C.prepare(root, work, root / "data")["queued"] == []        # converted: not queued again


def test_a_catalogue_parts_import_lands_under_the_original(tmp_path):
    root, work = _repo(tmp_path)
    (work / "results").mkdir()
    (root / "research" / "inbox" / "free" / "chart-patterns.md").write_text("# chart-patterns\n### 9 · Pattern\n",
                                                                           encoding="utf-8")
    res = work / "results" / "convert-chart-patterns__2.md"
    res.write_text("# convert-chart-patterns__2\n## 9 · FORMATION · Pattern\nNo file: too vague to code\n", encoding="utf-8")
    os.utime(res, (time.time() - 60, time.time() - 60))
    assert hv.sync(root, work, root / "data")["collected"] == ["convert-chart-patterns__2"]
    assert not (root / "research" / "inbox" / "free" / "convert-chart-patterns__2.md").exists()
    assert (root / "research" / "inbox" / "free" / "chart-patterns.md").read_text(encoding="utf-8").startswith("# chart-patterns")


def _result(root, work, name, body):
    res = work / "results" / f"convert-{name}.md"
    res.write_text(body, encoding="utf-8")
    os.utime(res, (time.time() - 60, time.time() - 60))
    return res


def test_a_convert_with_no_draft_is_queued_once_then_reported(tmp_path):
    root, work = _repo(tmp_path)
    (work / "results").mkdir()
    ledger = root / "data" / "research" / "harvester.json"
    body = "# convert-gold-ideas\n## 1 · STRATEGY · Gold channel break\n**File:** strategies/nothere/v1.tsf.yaml\n"
    _result(root, work, "gold-ideas", body)
    hv.sync(root, work, root / "data")
    assert (work / "convert" / "gold-ideas.md").exists()                      # once more
    assert json.loads(ledger.read_text())["convert-gold-ideas"]["status"] == "requeued"
    assert "No draft" not in (root / "research" / "inbox" / "free" / "gold-ideas.md").read_text(encoding="utf-8")
    _result(root, work, "gold-ideas", body)
    hv.sync(root, work, root / "data")                                        # the second answer: reported
    assert "No draft: the converter made no valid draft" in (root / "research" / "inbox" / "free" / "gold-ideas.md").read_text(encoding="utf-8")
    assert json.loads(ledger.read_text())["convert-gold-ideas"]["no_draft"] is True
    assert "gold-ideas" in (root / "results" / "HARVESTER.md").read_text(encoding="utf-8").split("Converter, no draft")[1]


def test_an_explained_no_file_answer_is_not_retried(tmp_path):
    root, work = _repo(tmp_path)
    (work / "results").mkdir()
    _result(root, work, "gold-ideas", "# convert-gold-ideas\n## 1 · STRATEGY · X\nNo file: needs a month-of-year condition\n")
    hv.sync(root, work, root / "data")
    assert not (work / "convert" / "gold-ideas.md").exists()
    assert "nothing codable" in (root / "research" / "inbox" / "free" / "gold-ideas.md").read_text(encoding="utf-8")


def test_again_clears_the_ledger_and_queues_the_job(tmp_path):
    root, work = _repo(tmp_path)
    ledger = root / "data" / "research" / "harvester.json"
    ledger.parent.mkdir(parents=True)
    ledger.write_text(json.dumps({"convert-gold-ideas": {"status": "collected"}, "other": {}}), encoding="utf-8")
    assert C.again(root, work, root / "data", "gold-ideas")
    assert (work / "convert" / "gold-ideas.md").exists() and json.loads(ledger.read_text()) == {"other": {}}
    assert not C.again(root, work, root / "data", "no-such-report")
