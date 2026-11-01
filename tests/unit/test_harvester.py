"""The WebHarvester (src/tradelab/research/harvester.py): topics in, one agent at a time, results back to the inbox."""
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone

import pytest

from tradelab.research import harvester as hv

NOW = datetime(2026, 10, 3, 12, 0, tzinfo=timezone.utc)

_NEWS = hv._news


@pytest.fixture(autouse=True)
def _no_daily_news(monkeypatch):
    """The daily news topic follows the real clock: off here, except in its own test (which calls _NEWS)."""
    monkeypatch.setattr(hv, "_news", lambda *a, **k: None)


@pytest.fixture(autouse=True)
def _no_backoff(monkeypatch):
    """The backoff before a failed topic's next attempt is tested on its own; elsewhere it is 0 (the topic is ready again)."""
    monkeypatch.setattr(hv, "BACKOFF_S", (0,))
    monkeypatch.setattr(hv, "MAX_TRIES", 2)              # the older tests count two attempts; the self-healing tests set 3


def _setup(tmp_path):
    root, work = tmp_path / "TradeLab", tmp_path / "WebHarvester"
    (root / "research").mkdir(parents=True)
    (root / "results").mkdir()
    (root / "strategies" / "index_orb").mkdir(parents=True)
    (root / "strategies" / "archive" / "rsi2_reversion").mkdir(parents=True)
    (root / "formations").mkdir()
    (root / "research" / "dropped.jsonl").write_text(json.dumps({"title": "Old dropped idea"}) + "\n")
    (root / "research" / "topics.yaml").write_text(
        "topics:\n  - {id: gold-asia, topic: Gold in Asia}\n  - {id: Bad Id, topic: x}\n"
        "  - {id: oil-eia, topic: Oil, focus: EIA}\n")
    work.mkdir()
    (work / "researcher.md").write_text("instructions")
    return root, work


def _fake_opencode(monkeypatch, answer_on=("m2",)):
    calls = []

    def run(cmd, cwd=None, **kw):
        calls.append(cmd)
        if cmd[1] == "run" and cmd[3] in answer_on:
            tid = cmd[4].split("results/")[1].split(".md")[0]
            (cwd / "results" / f"{tid}.md").write_text("# result\n" + "x" * 300)
        return subprocess.CompletedProcess(cmd, 0, '◈ Exa Web Search "gold asia"\n% WebFetch https://example.org\ndone\n', "")
    monkeypatch.setattr(hv.subprocess, "run", run)
    monkeypatch.setattr(hv, "_agent", lambda cmd, work, timeout_s, info=None: run(cmd, cwd=work).stdout)
    return calls


def test_sync_queues_valid_topics_and_writes_known(tmp_path):
    root, work = _setup(tmp_path)
    r = hv.sync(root, work, root / "data")
    assert r["queued"] == ["gold-asia", "oil-eia"]                     # "Bad Id" is skipped
    assert "**Focus:** EIA" in (work / "queue" / "oil-eia.md").read_text()
    assert "about 10 web searches" in (work / "queue" / "oil-eia.md").read_text()          # no estimate: medium
    assert [hv.searches({"searches": x}) for x in (25, "3", 500, "x")] == [25, 3, 50, 10]
    known = (work / "brief" / "known.md").read_text()
    assert "index_orb" in known and "rsi2_reversion" in known and "Old dropped idea" in known
    assert not (work / "known.md").exists()                              # moved into brief/ (T-67)
    assert hv.sync(root, work, root / "data")["queued"] == []           # once only
    assert "`gold-asia` | queued" in (root / "results" / "HARVESTER.md").read_text()


def test_a_step_tries_models_until_one_answers_then_sync_collects(tmp_path, monkeypatch):
    root, work = _setup(tmp_path)
    hv.sync(root, work, root / "data")
    calls = _fake_opencode(monkeypatch)
    assert hv.step(work, models=["m1", "m2"], now=NOW) == "done"
    assert [c[3] for c in calls if c[1] == "run"] == ["m1", "m2"]
    assert not (work / "queue" / "gold-asia.md").exists()
    st = hv.read_state(work)
    assert st["topics"]["gold-asia"]["status"] == "done" and st["topics"]["gold-asia"]["model"] == "m2"
    assert st["topics"]["gold-asia"]["searches"] == 4 and st["topics"]["gold-asia"]["budget"] == 10   # 2 a run, 2 runs
    res = work / "results" / "gold-asia.md"
    os.utime(res, (time.time() - 60, time.time() - 60))                  # finished writing
    r = hv.sync(root, work, root / "data")
    assert r["collected"] == ["gold-asia"] and not res.exists()
    assert (root / "research" / "inbox" / "free" / "gold-asia.md").read_text().startswith("# result")
    assert "research/inbox/free/gold-asia.md" in (root / "results" / "HARVESTER.md").read_text()
    assert "4 searches of about 10" in (root / "results" / "HARVESTER.md").read_text()
    assert hv.sync(root, work, root / "data")["queued"] == []           # a collected topic is not run again


def test_two_failing_topics_in_a_row_mean_the_limit(tmp_path, monkeypatch):
    root, work = _setup(tmp_path)
    hv.sync(root, work, root / "data")
    _fake_opencode(monkeypatch, answer_on=())
    assert hv.step(work, models=["m1"], now=NOW) == "retry"              # the first failed hour: reset, same topic
    assert hv.step(work, models=["m1"], now=NOW) == "failed"             # its second: out to failed/
    assert len(list((work / "failed").glob("*.md"))) == 1
    assert hv.read_state(work)["limited_until"] == "2026-10-03T12:10:00Z"   # two failures in a row: the free limit?
    assert hv.step(work, models=["m1"], now=NOW) == "limited"
    later = datetime(2026, 10, 3, 12, 11, tzinfo=timezone.utc)
    assert hv.step(work, models=["m1"], now=later) == "retry"            # then the next topic


KEY_EXPIRED = ("\x1b[0mThis API key has expired. Create a new API key in OpenCode Console and replace it in your client "
               "or secret store.")


def test_a_limit_named_by_opencode_waits_at_once_without_counting_the_topic(tmp_path, monkeypatch):
    root, work = _setup(tmp_path)
    hv.sync(root, work, root / "data")
    monkeypatch.setattr(hv, "_agent", lambda cmd, work, timeout_s, info=None: KEY_EXPIRED)
    assert hv.step(work, models=["m1", "m2"], now=NOW) == "limited"      # the first failure, no reset, no second try
    st = hv.read_state(work)
    assert st["limited_until"] == "2026-10-03T12:10:00Z" and "API key has expired" in st["limited_message"]
    assert "tries" not in st["topics"].get("gold-asia", {}) and (work / "queue" / "gold-asia.md").exists()
    assert hv.step(work, models=["m1"], now=NOW) == "limited"
    hv._write_state(work, st)
    root_report = hv.report([], {}, st)
    assert "free limit hit (This API key has expired" in root_report and "waiting until 2026-10-03T12:10:00Z" in root_report


def test_quota_hit_always_waits_ten_minutes_and_ignores_ordinary_output():
    msg, wait = hv.quota_hit("working\nRate limit reached. Try again in 3 hours.\n")
    assert "Rate limit" in msg and wait == hv.COOLDOWN == timedelta(minutes=10)
    assert hv.quota_hit("Error 429 too many requests")[1] == hv.COOLDOWN
    assert hv.quota_hit('◈ Exa Web Search "gold asia"\ndone\n') is None


def test_an_empty_queue_is_idle(tmp_path):
    work = tmp_path / "w"
    (work / "queue").mkdir(parents=True)
    assert hv.step(work, models=["m1"], now=NOW) == "idle"


def test_sync_without_the_repo_does_nothing(tmp_path):
    assert hv.sync(tmp_path, tmp_path / "nope")["ok"] is False


def test_the_queue_runs_in_the_managers_order_and_a_reset_topic_runs_again_first(tmp_path, monkeypatch):
    root, work = _setup(tmp_path)
    hv.sync(root, work, root / "data")                                  # gold-asia, oil-eia queued
    (root / "research" / "topics.yaml").write_text(
        "topics:\n  - {id: urgent, topic: New first}\n  - {id: oil-eia, topic: Oil, focus: EIA}\n"
        "  - {id: gold-asia, topic: Gold in Asia}\n")
    assert hv.sync(root, work, root / "data")["queued"] == ["urgent"]  # the newest file, but first in the list
    assert (work / "queue" / "oil-eia.md").read_text().startswith("<!-- order: 2 -->")     # moved up
    calls = _fake_opencode(monkeypatch, answer_on=())
    assert hv.step(work, models=["m1"], now=NOW) == "retry"
    assert hv.step(work, models=["m1"], now=NOW) == "failed"
    assert [c[4].split("queue/")[1].split(".md")[0] for c in calls if c[1] == "run"] == ["urgent", "urgent"]
    st = hv.read_state(work)
    st["limited_until"] = None
    hv._write_state(work, st)
    _fake_opencode(monkeypatch)
    hv.step(work, models=["m2"], now=NOW)
    assert hv.read_state(work)["topics"]["oil-eia"]["status"] == "done"            # then the list's next


# ---------------- self-healing and failure records ----------------

def _failing(monkeypatch, text="", exit_code=1):
    calls = []

    def agent(cmd, work, timeout_s, info=None):
        calls.append(cmd[3])
        info["exit"] = exit_code
        return text
    monkeypatch.setattr(hv, "_agent", agent)
    return calls


def test_a_failed_topic_does_not_exit_the_runner(tmp_path, monkeypatch):
    monkeypatch.setattr(hv, "step", lambda work, opencode="opencode": "retry")
    monkeypatch.setattr(hv.time, "sleep", lambda s: (_ for _ in ()).throw(KeyboardInterrupt))
    results = iter(["retry", "failed", "waiting"])
    monkeypatch.setattr(hv, "step", lambda work, opencode="opencode": next(results))
    with pytest.raises(KeyboardInterrupt):               # it went on past retry and failed, and slept on `waiting`
        hv.run_forever(tmp_path / "w")


def test_only_fatal_exits_the_runner(tmp_path, monkeypatch):
    monkeypatch.setattr(hv, "step", lambda work, opencode="opencode": "fatal")
    with pytest.raises(SystemExit) as e:
        hv.run_forever(tmp_path / "w")
    assert e.value.code == 4


def test_retry_with_backoff_then_success_and_the_next_topic_runs_meanwhile(tmp_path, monkeypatch):
    monkeypatch.setattr(hv, "MAX_TRIES", 3)
    monkeypatch.setattr(hv, "BACKOFF_S", (600, 1800))
    monkeypatch.setattr(hv, "LIMIT_AFTER", 99)
    root, work = _setup(tmp_path)
    hv.sync(root, work, root / "data")                                   # gold-asia, oil-eia
    _fake_opencode(monkeypatch, answer_on=())
    assert hv.step(work, models=["m1"], now=NOW) == "retry"              # gold-asia fails; waits 10 min
    assert hv.read_state(work)["topics"]["gold-asia"]["not_before"] == "2026-10-03T12:10:00Z"
    calls = _fake_opencode(monkeypatch, answer_on=("m1",))
    assert hv.step(work, models=["m1"], now=NOW) == "done"               # oil-eia runs while gold-asia waits
    assert "queue/oil-eia" in calls[0][4]
    assert hv.step(work, models=["m1"], now=NOW + timedelta(minutes=5)) == "waiting"   # only gold-asia is left, still waiting
    assert hv.step(work, models=["m1"], now=NOW + timedelta(minutes=11)) == "done"     # backoff over: it succeeds
    st = hv.read_state(work)
    assert st["topics"]["gold-asia"]["status"] == "done" and "not_before" not in st["topics"]["gold-asia"]
    assert st["total_fails"] == 0


def test_a_topic_is_skipped_after_its_attempts_and_the_loop_goes_on(tmp_path, monkeypatch):
    monkeypatch.setattr(hv, "MAX_TRIES", 3)
    monkeypatch.setattr(hv, "LIMIT_AFTER", 99)
    root, work = _setup(tmp_path)
    hv.sync(root, work, root / "data")
    _fake_opencode(monkeypatch, answer_on=())
    # gold-asia, then oil-eia, then gold-asia again... each fails; no exception, no SystemExit
    seen = [hv.step(work, models=["m1"], now=NOW) for _ in range(6)]
    assert seen.count("failed") == 2 and seen.count("retry") == 4
    assert sorted(p.stem for p in (work / "failed").glob("*.md")) == ["gold-asia", "oil-eia"]
    assert hv.step(work, models=["m1"], now=NOW) == "idle"


def test_failure_records_say_why(tmp_path, monkeypatch):
    monkeypatch.setattr(hv, "MAX_TRIES", 3)
    root, work = _setup(tmp_path)
    hv.sync(root, work, root / "data")
    _failing(monkeypatch, "")
    hv.step(work, models=["m1"], now=NOW)
    _failing(monkeypatch, "Error: 401 Unauthorized: invalid api key")
    hv.step(work, models=["m1"], now=NOW)
    rows = [json.loads(l) for l in (work / "failures.jsonl").read_text().splitlines()]
    assert [r["reason"] for r in rows] == ["empty", "auth"]
    assert set(rows[0]) >= {"at", "topic", "attempt", "model", "reason", "error", "secs", "searches", "exit"}
    assert rows[0]["topic"] == "gold-asia" and rows[0]["attempt"] == 1 and rows[0]["model"] == "m1" and rows[0]["exit"] == 1
    assert rows[1]["topic"] == "gold-asia" and rows[1]["attempt"] == 2 and "401" in rows[1]["error"]
    st = hv.read_state(work)
    assert st["failure_counts"] == {"empty": 1, "auth": 1} and len(st["last_failures"]) == 2
    out = hv.failures(work)
    assert "empty 1" in out and "auth 1" in out and "gold-asia" in out


@pytest.mark.parametrize("text,reason", [("> build m", "empty"), ("Error: 503 Service Unavailable", "provider_error"),
                                         ("403 Forbidden", "auth"), ("I think the answer is gold", "no_answer")])
def test_classify(text, reason):
    assert hv.classify("no_answer", text) == reason
    assert hv.classify("stalled", text) == "stalled"


def test_a_stalled_and_a_crashing_run_are_recorded(tmp_path, monkeypatch):
    root, work = _setup(tmp_path)
    hv.sync(root, work, root / "data")

    def stalled(cmd, work, timeout_s, info=None):
        info["text"] = "> build · m1"
        raise hv.Stalled()
    monkeypatch.setattr(hv, "_agent", stalled)
    assert hv.step(work, models=["m1"], now=NOW) == "retry"

    def boom(*a, **k):
        raise RuntimeError("bug")
    monkeypatch.setattr(hv, "run_topic", boom)
    assert hv.step(work, models=["m1"], now=NOW) in ("retry", "failed")     # no exception out of step
    reasons = [json.loads(l)["reason"] for l in (work / "failures.jsonl").read_text().splitlines()]
    assert reasons == ["stalled", "exception"]


def test_hard_exit_only_when_everything_fails_for_a_long_window(tmp_path, monkeypatch, caplog):
    monkeypatch.setattr(hv, "MAX_TRIES", 99)
    monkeypatch.setattr(hv, "LIMIT_AFTER", 99)
    monkeypatch.setattr(hv, "HARD_EXIT_FAILS", 3)
    root, work = _setup(tmp_path)
    hv.sync(root, work, root / "data")
    _fake_opencode(monkeypatch, answer_on=())
    assert hv.step(work, models=["m1"], now=NOW) == "retry"
    assert hv.step(work, models=["m1"], now=NOW + timedelta(hours=1)) == "retry"
    assert hv.step(work, models=["m1"], now=NOW + timedelta(hours=2)) == "retry"   # 3 failures but only 2 h: no exit
    with caplog.at_level("ERROR"):
        assert hv.step(work, models=["m1"], now=NOW + timedelta(hours=13)) == "fatal"
    assert "UNRECOVERABLE" in caplog.text and "no_answer" in caplog.text


def test_asleep_no_agent_runs_and_a_running_one_stops_without_counting(tmp_path, monkeypatch):
    root, work = _setup(tmp_path)
    hv.sync(root, work, root / "data", paused="research is asleep")
    assert (work / "paused").exists()
    calls = _fake_opencode(monkeypatch)
    assert hv.step(work, models=["m1"], now=NOW) == "paused" and calls == []          # no agent starts

    def stopped(cmd, work, timeout_s, info=None):                                               # asleep while it ran
        raise hv.Paused()
    monkeypatch.setattr(hv, "_agent", stopped)
    hv.sync(root, work, root / "data")                                               # awake: the flag goes
    assert not (work / "paused").exists()
    assert hv.step(work, models=["m1", "m2"], now=NOW) == "paused"
    st = hv.read_state(work)
    assert (work / "queue" / "gold-asia.md").exists() and "gold-asia" not in st.get("topics", {})   # nothing counted
    assert st["running"] is None


def test_sync_keeps_each_results_items_and_writes_the_state_for_the_panel(tmp_path, monkeypatch):
    root, work = _setup(tmp_path)
    hv.sync(root, work, root / "data")
    _fake_opencode(monkeypatch)
    hv.step(work, models=["m2"], now=NOW)
    res = work / "results" / "gold-asia.md"
    res.write_text("# gold-asia\n\nSearched: GitHub, SSRN. Result: 2 items.\n\n## 1 · FORMATION · Asia range fade\n"
                   + "text " * 60 + "\n## 2 · NOT-TO-TRADE · Tokyo fix drift\nmore\n", encoding="utf-8")
    os.utime(res, (time.time() - 60, time.time() - 60))
    hv.sync(root, work, root / "data", paused="research is asleep")
    led = json.loads((root / "data" / "research" / "harvester.json").read_text())["gold-asia"]
    assert led["items"] == [{"kind": "FORMATION", "title": "Asia range fade"}, {"kind": "NOT-TO-TRADE", "title": "Tokyo fix drift"}]
    assert led["searched"].startswith("Searched: GitHub") and led["searches"] == 2 and led["budget"] == 10
    snap = json.loads((root / "data" / "research" / "harvester_status.json").read_text())
    assert snap["paused"] == "research is asleep" and snap["running"] is None and snap["waiting"] == ["oil-eia"]
    assert snap["topics"]["gold-asia"]["status"] == "done"


def test_sync_writes_three_brief_files_and_nothing_private(tmp_path, monkeypatch):
    root, work = _setup(tmp_path)
    (root / "research" / "brief").mkdir()
    (root / "research" / "brief" / "format.md").write_text("the format")
    (root / "research" / "brief" / "README.md").write_text("for us, not them")
    (root / "knowledge").mkdir()
    (root / "knowledge" / "failed.md").write_text("# Failed\n\n- rsi2 failed\n")
    (root / "knowledge" / "compendium.md").write_text("our proven edge")
    (root / "knowledge" / "worked.md").write_text("what worked for us")
    (work / "brief").mkdir()
    (work / "brief" / "old.md").write_text("stale")
    hv.sync(root, work, root / "data")
    assert sorted(p.name for p in (work / "brief").iterdir()) == ["how.md", "known.md"]   # no costs.yaml here
    brief = "".join(p.read_text(encoding="utf-8") for p in (work / "brief").iterdir())
    assert "what worked for us" not in brief
    assert "our proven edge" not in brief and "for us, not them" not in brief
    assert "the format" in (work / "brief" / "how.md").read_text() and "- rsi2 failed" in brief
    _fake_opencode(monkeypatch)
    hv.step(work, models=["m2"], now=NOW)
    res = work / "results" / "gold-asia.md"
    os.utime(res, (time.time() - 60, time.time() - 60))
    st = hv.read_state(work)
    st["running"] = "gold-asia"                                          # its agent still runs
    hv._write_state(work, st)
    assert hv.sync(root, work, root / "data")["collected"] == []
    st["running"] = None
    hv._write_state(work, st)
    assert hv.sync(root, work, root / "data")["collected"] == ["gold-asia"]
    assert (root / "research" / "inbox" / "free" / "gold-asia.md").exists()


def test_known_lists_failed_drafts_and_the_sources_already_used(tmp_path):
    from tradelab.research import intake
    root, work = _setup(tmp_path)
    intake.append_log(root, [{"name": "h_gap_fade", "kind": "strategy", "source": "explore-1#2", "state": "imported"},
                             {"name": "h_gap_fade", "kind": "strategy", "source": "explore-1#2", "state": "archived",
                              "why": "3Y -0.05R/trade on 412 trades"},
                             {"name": "good_one", "kind": "strategy", "source": "explore-1#3", "state": "imported"}])
    text = ("Searched: x. Result: 2 items. Blocked or empty sites: medium.com; ssrn.com\n"
            "## 1 · STRATEGY · a\n**Source:** someone, https://www.reddit.com/r/algotrading/abc, "
            "https://github.com/x/y.\n")
    src = hv.sources_of(text)
    assert src == {"sources": ["https://www.reddit.com/r/algotrading/abc", "https://github.com/x/y"],
                   "blocked": ["medium.com", "ssrn.com"]}
    known = hv._known_md(root, {"t1": {"at": "2026-10-09T10:00:00Z", **src}})
    assert "`h_gap_fade` (from explore-1#2): 3Y -0.05R/trade on 412 trades" in known
    assert "good_one" not in known                                     # what works stays private
    assert "- reddit.com: https://www.reddit.com/r/algotrading/abc" in known and "- ssrn.com" in known


def test_the_draft_check_validates_formation_and_strategy_blocks():
    from pathlib import Path
    root = Path(__file__).resolve().parents[2]
    f = (root / "research" / "brief" / "formation_example.yaml").read_text(encoding="utf-8")
    s = (root / "research" / "brief" / "strategy_example.tsf.yaml").read_text(encoding="utf-8")
    text = (f"## 1 · FORMATION · a\n```yaml\n{f}```\n## 2 · STRATEGY · b\n```yaml\n{s}```\n"
            "```yaml\n# formations/bad.yaml\nid: bad\n```\n")
    out = hv.check_drafts(text, root)
    assert "`formations/inside_bar_breakout.yaml`: valid (compiles)" in out
    assert "`strategies/donchian_trend/v1.tsf.yaml`: valid (compiles)" in out
    assert "`formations/bad.yaml`: 1 error(s): missing name" in out
    assert hv.check_drafts("## 1 · LEAD · nothing to compile\n", root) == ""


def test_an_empty_list_queues_the_idle_topic_at_most_every_ten_minutes(tmp_path):
    from datetime import timedelta
    root, work = _setup(tmp_path)
    (work / "queue").mkdir()
    ledger, st = {}, {}
    (work / "queue" / "gold-asia.md").write_text("waiting")
    assert hv._explore(root, work, st, ledger, NOW) is None                  # a topic waits: no exploring
    (work / "queue" / "gold-asia.md").unlink()
    assert hv._explore(root, work, {"running": "x"}, ledger, NOW) is None    # an agent runs
    tid = hv._explore(root, work, st, ledger, NOW)
    assert tid == "explore-20261003-1200" and ledger[tid]["status"] == "queued"
    text = (work / "queue" / f"{tid}.md").read_text(encoding="utf-8")
    assert "search in a random direction, search random sources" in text and "about 15 web searches" in text
    (work / "queue" / f"{tid}.md").unlink()                                  # the agent took it
    ledger[tid]["at"] = NOW.strftime("%Y-%m-%dT%H:%M:%SZ")
    assert hv._explore(root, work, st, ledger, NOW + timedelta(minutes=5)) is None
    assert hv._explore(root, work, st, ledger, NOW + timedelta(minutes=11)) == "explore-20261003-1211"


def test_the_idle_topic_stops_while_twelve_idle_reports_wait_in_the_inbox(tmp_path):
    root, work = _setup(tmp_path)
    (work / "queue").mkdir()
    inbox = root / "research" / "inbox" / "free"
    inbox.mkdir(parents=True)
    assert hv.EXPLORE_INBOX_MAX == 12
    for i in range(hv.EXPLORE_INBOX_MAX - 1):
        (inbox / f"explore-old-{i}.md").write_text("report", encoding="utf-8")
    (inbox / "gold-asia.md").write_text("a topic report does not count", encoding="utf-8")
    tid = hv._explore(root, work, {}, {}, NOW)                               # eleven idle reports: one more may run
    assert tid is not None
    (work / "queue" / f"{tid}.md").unlink()                                  # the agent took it
    last = f"explore-old-{hv.EXPLORE_INBOX_MAX - 1}.md"
    (inbox / last).write_text("report", encoding="utf-8")
    later = NOW + timedelta(hours=1)
    assert hv._explore(root, work, {}, {}, later) is None                    # twelve: the idle topic waits
    (inbox / last).unlink()                                                  # the Executor cleared one
    assert hv._explore(root, work, {}, {}, later) is not None


def test_an_attempt_at_a_topic_gets_60_then_90_minutes_then_fails():
    assert [hv.attempt_limit(n) for n in range(3)] == [60 * 60, 90 * 60, 90 * 60]


def test_a_topic_gets_at_most_its_attempts_minutes_over_all_the_models(tmp_path, monkeypatch):
    root, work = _setup(tmp_path)
    hv.sync(root, work, root / "data")
    clock = [0.0]
    monkeypatch.setattr(hv.time, "monotonic", lambda: clock[0])
    asked = []

    def slow(cmd, work, timeout_s, info=None):                       # every model runs its full time and brings nothing
        asked.append((cmd[3], timeout_s))
        clock[0] += timeout_s
        return ""
    monkeypatch.setattr(hv, "_agent", slow)
    assert hv.step(work, models=["m1", "m2"], now=NOW) == "retry"
    assert [t for _, t in asked] == [60 * 60]             # the first attempt is 60 minutes; m2 is never tried
    assert hv.free_models() == ["opencode/big-pickle"]   # Big Pickle only (owner, 2026-10-07)
    assert hv.read_state(work)["topics"]["gold-asia"]["status"] == "retry"   # it runs again after the reset


LISTING = "opencode/big-pickle\nopencode/other-free\nopencode/paid-pro\nopencode/third-free\nopencode/fourth-free\n"


def test_fallback_models_are_the_free_ones_opencode_lists_and_rotate_when_silent(monkeypatch):
    monkeypatch.setattr(hv.subprocess, "run", _fake_run(out=LISTING))
    assert hv.free_models() == ["opencode/big-pickle", "opencode/other-free", "opencode/third-free"]
    assert hv.free_models(silent=2)[0] == "opencode/other-free"      # two silent topics: the next model goes first
    assert hv.free_models(silent=6)[0] == "opencode/big-pickle"      # round the list
    monkeypatch.setattr(hv.subprocess, "run", _fake_run(boom=FileNotFoundError("opencode")))
    assert hv.free_models(silent=4) == ["opencode/big-pickle"]       # no listing, no guessing


def test_topics_with_no_searches_are_counted_as_silence(tmp_path, monkeypatch):
    root, work = _setup(tmp_path)
    hv.sync(root, work, root / "data")
    monkeypatch.setattr(hv, "_agent", lambda cmd, work, timeout_s, info=None: "")
    hv.step(work, models=["m1"], now=NOW)
    assert hv.read_state(work)["silent_in_row"] == 1
    _fake_opencode(monkeypatch, answer_on=("m1",))                   # an answer with searches ends the silence
    hv.step(work, models=["m1"], now=NOW)
    assert hv.read_state(work)["silent_in_row"] == 0


def test_ping_tries_the_fallback_when_big_pickle_is_silent(monkeypatch):
    import subprocess as sp

    def run(cmd, **kw):
        if cmd[1] == "models":
            return sp.CompletedProcess(cmd, 0, LISTING, "")
        if cmd[3] == "opencode/big-pickle":
            raise sp.TimeoutExpired(cmd, 1)
        return sp.CompletedProcess(cmd, 0, "pong", "")
    monkeypatch.setattr(hv.subprocess, "run", run)
    ok, line = hv.ping()
    assert ok and "opencode/other-free answered pong" in line and "big-pickle is silent" in line
    monkeypatch.setattr(hv.subprocess, "run", lambda cmd, **kw: (_ for _ in ()).throw(sp.TimeoutExpired(cmd, 1)))
    ok, line = hv.ping()
    assert not ok and "NO ANSWER" in line


def test_progress_line_says_how_the_run_is_going():
    out = ("\x1b[0m|  Websearch  gold breakout\n|  Webfetch  https://example.org/a\n"
           "\x1b[0m|  Write    formations/cup_handle.yaml\n\x1b[0m✗ \x1b[0mRead /app/src/x.py failed\n"
           "|  Bash     python tools/check_draft.py formations/cup_handle.yaml\n")
    line = hv.progress_line(out)
    assert line.startswith("2 searches or page reads, 1 file(s) written (cup_handle.yaml), 1 refused action(s)")
    assert line.endswith("latest: Bash     python tools/check_draft.py formations/cup_handle.yaml")
    assert hv.progress_line("") == "0 searches or page reads, no file written yet; latest: starting up"
    assert hv.progress_line("Thinking about the topic\n").endswith("latest: Thinking about the topic")
    assert hv.progress_line("> build · big-pickle\n← Write formations/a.yaml\n◇ Edit formations/a.yaml\n").startswith(
        "0 searches or page reads, 1 file(s) written (a.yaml)")                # any marker before the tool


def test_a_running_agent_writes_its_live_line(tmp_path):
    import sys
    script = "import time; print('|  Websearch  x', flush=True); time.sleep(0.6); print('done')"
    old = hv.POLL_S
    hv.POLL_S = 0.2
    try:
        out = hv._agent([sys.executable, "-c", script], tmp_path, 30)
    finally:
        hv.POLL_S = old
    assert "Websearch" in out and "done" in out
    assert hv.read_live(tmp_path).startswith("1 searches or page reads")


def test_the_daily_news_topic_is_queued_first_once_a_day_from_five_polish_time(tmp_path):
    root, work = _setup(tmp_path)
    (work / "queue").mkdir()
    ledger = {}
    early = datetime(2026, 10, 12, 2, 59, tzinfo=timezone.utc)              # 04:59 in Poland (CEST)
    assert _NEWS(root, work, ledger, early) is None
    tid = _NEWS(root, work, ledger, early + timedelta(minutes=1))
    assert tid == "news-20261012" and ledger[tid]["status"] == "queued"
    text = (work / "queue" / f"{tid}.md").read_text(encoding="utf-8")
    assert text.startswith("<!-- order: 0 -->") and "NEWS, not a strategy search" in text and "XAUUSD" in text
    assert _NEWS(root, work, ledger, early + timedelta(hours=10)) is None  # once a day
    assert _NEWS(root, work, ledger, early + timedelta(days=1, minutes=1)) == "news-20261013"


def test_a_news_result_goes_to_research_news_not_the_inbox(tmp_path):
    root, work = _setup(tmp_path)
    (work / "results").mkdir()
    news = root / "research" / "news"
    news.mkdir(parents=True)
    for d in range(1, 15):
        (news / f"202609{d:02d}.md").write_text("old")
    r = work / "results" / "news-20261012.md"
    r.write_text("# news\n" + "x" * 300)
    os.utime(r, (time.time() - 60, time.time() - 60))
    out = hv.sync(root, work, root / "data")
    assert "news-20261012" in out["collected"] and not r.exists()
    assert (news / "20261012.md").read_text().startswith("# news")
    assert not (root / "research" / "inbox" / "free" / "news-20261012.md").exists()
    assert len(list(news.glob("*.md"))) == hv.NEWS_KEEP and not (news / "20260901.md").exists()


# ---------------- ping: a hello to the free model ----------------

def _fake_run(out="", err="", code=0, boom=None):
    import subprocess as sp

    def run(cmd, **kw):
        if boom:
            raise boom
        return sp.CompletedProcess(cmd, code, out, err)
    return run


def test_ping_ok_when_the_model_says_pong(monkeypatch):
    monkeypatch.setattr(hv.subprocess, "run", _fake_run(out="\x1b[0mpong\n"))
    ok, line = hv.ping()
    assert ok and line.startswith("OK") and "pong" in line


def test_ping_names_the_free_limit(monkeypatch):
    monkeypatch.setattr(hv.subprocess, "run", _fake_run(err="Error: rate limit reached, try again in 3 hours", code=1))
    ok, line = hv.ping()
    assert not ok and line.startswith("LIMITED") and "10 min" in line


def test_ping_no_pong_timeout_and_missing_opencode(monkeypatch):
    monkeypatch.setattr(hv.subprocess, "run", _fake_run(out="401 Unauthorized", code=1))
    ok, line = hv.ping()
    assert not ok and line.startswith("FAILED") and "401" in line
    monkeypatch.setattr(hv.subprocess, "run", _fake_run(boom=hv.subprocess.TimeoutExpired("opencode", 1)))
    assert hv.ping(timeout_s=1)[1].startswith("NO ANSWER")
    monkeypatch.setattr(hv.subprocess, "run", _fake_run(boom=FileNotFoundError("opencode")))
    assert hv.ping()[1].startswith("CANNOT START")


# ---------------- rerun: failed topics run again ----------------

def test_rerun_puts_failed_topics_back_and_ends_the_wait(tmp_path, monkeypatch):
    root, work = _setup(tmp_path)
    hv.sync(root, work, root / "data")
    _fake_opencode(monkeypatch, answer_on=())
    assert hv.step(work, models=["m1"], now=NOW) == "retry"
    assert hv.step(work, models=["m1"], now=NOW) == "failed"
    assert hv.step(work, models=["m1"], now=NOW) == "limited"
    assert hv.ask_rerun(work).startswith("asked to run again")
    _fake_opencode(monkeypatch, answer_on=("m1",))
    assert hv.step(work, models=["m1"], now=NOW) == "done"               # no wait, no pause: it runs at once
    assert not (work / "rerun").exists() and not list((work / "failed").glob("*.md"))


def test_rerun_names_and_refuses_bad_ids(tmp_path):
    work = tmp_path
    assert hv.ask_rerun(work, ["../x"]).startswith("not topic ids")
    assert hv.ask_rerun(work, ["b-topic", "a-topic"]).startswith("asked to run again: a-topic, b-topic")
    st = {"topics": {"a-topic": {"status": "failed"}}}
    (work / "failed").mkdir()
    (work / "queue").mkdir()
    (work / "failed" / "a-topic.md").write_text("x", encoding="utf-8")
    assert hv.apply_rerun(work, st) == ["a-topic"] and st["topics"] == {} and (work / "queue" / "a-topic.md").exists()


def test_a_failed_topic_runs_again_a_day_after_it_failed(tmp_path, monkeypatch):
    root, work = _setup(tmp_path)
    hv.sync(root, work, root / "data")
    _fake_opencode(monkeypatch, answer_on=())
    hv.step(work, models=["m1"], now=NOW)
    assert hv.step(work, models=["m1"], now=NOW) == "failed"
    tid = next((work / "failed").glob("*.md")).stem
    assert hv.read_state(work)["topics"][tid]["retry_at"] == "2026-10-04T12:00:00Z"
    st = hv.read_state(work)
    assert hv.apply_retry(work, st, NOW + timedelta(hours=23)) == []           # not yet
    assert hv.apply_retry(work, st, NOW + timedelta(hours=24)) == [tid]        # a day on: back to the queue
    assert (work / "queue" / f"{tid}.md").exists() and not (work / "failed" / f"{tid}.md").exists()
    assert tid not in st["topics"]                                             # tries cleared, as a rerun does


def test_a_failed_topic_from_before_this_rule_gets_its_day_from_now(tmp_path):
    work = tmp_path
    (work / "failed").mkdir()
    (work / "queue").mkdir()
    (work / "failed" / "old-topic.md").write_text("x", encoding="utf-8")
    st = {"topics": {"old-topic": {"status": "failed", "tries": 2}}}
    assert hv.apply_retry(work, st, NOW) == []
    assert st["topics"]["old-topic"]["retry_at"] == "2026-10-04T12:00:00Z"
    assert hv.apply_retry(work, st, NOW + timedelta(hours=24)) == ["old-topic"]


def test_a_timeout_is_kept_with_its_reason_and_shown_in_harvester_md(tmp_path, monkeypatch):
    root, work = _setup(tmp_path)
    hv.sync(root, work, root / "data")

    def timed_out(cmd, work, timeout_s, info=None):
        raise hv.subprocess.TimeoutExpired(cmd, timeout_s)
    monkeypatch.setattr(hv, "_agent", timed_out)
    assert hv.step(work, models=["m1"], now=NOW) == "retry"
    st = hv.read_state(work)
    a = st["topics"]["gold-asia"]["attempts"]
    assert len(a) == 1 and a[0]["reason"] == "timeout" and a[0]["model"] == "m1" and a[0]["searches"] == 0
    line = hv.report([{"id": "gold-asia"}], {}, st)
    assert "↳" in line and "timeout on `m1`" in line


def test_a_free_limit_failure_is_kept_with_its_reason_and_the_last_five_stay(tmp_path, monkeypatch):
    root, work = _setup(tmp_path)
    hv.sync(root, work, root / "data")

    def limited(cmd, work, timeout_s, info=None):
        info["exit"] = 1
        return KEY_EXPIRED
    monkeypatch.setattr(hv, "_agent", limited)
    for _ in range(7):
        assert hv.step(work, models=["m1"], now=NOW) in ("limited", "idle")
        st = hv.read_state(work)
        st["limited_until"] = None                       # the wait is over: the next try
        hv._write_state(work, st)
    a = st["topics"]["gold-asia"]["attempts"]
    assert len(a) == hv.ATTEMPTS_KEPT and a[-1]["reason"] == "free_limit" and a[-1]["exit"] == 1
    assert "API key has expired" in a[-1]["tail"]
    assert "free_limit on `m1`" in hv.report([{"id": "gold-asia"}], {}, st)


def test_an_agent_with_no_searches_is_stopped_as_stalled(tmp_path, monkeypatch):
    monkeypatch.setattr(hv, "STALL_S", 0)
    monkeypatch.setattr(hv, "POLL_S", 0.2)
    info = {}
    with pytest.raises(hv.Stalled):
        hv._agent([sys.executable, "-c", "import time; print('thinking', flush=True); time.sleep(30)"], tmp_path, 30, info)
    assert "thinking" in info["text"]


def test_a_stalled_attempt_is_kept_with_its_reason(tmp_path, monkeypatch):
    root, work = _setup(tmp_path)
    hv.sync(root, work, root / "data")

    def stalled(cmd, work, timeout_s, info=None):
        raise hv.Stalled()
    monkeypatch.setattr(hv, "_agent", stalled)
    assert hv.step(work, models=["m1"], now=NOW) == "retry"
    a = hv.read_state(work)["topics"]["gold-asia"]["attempts"]
    assert len(a) == 1 and a[0]["reason"] == "stalled" and "0 searches" in a[0]["tail"]
