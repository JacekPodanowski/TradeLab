"""The GitHub side of the Manager (T-09): the gate that wakes it, and the check that lets its own changes merge."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def _script(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


G = _script("brain_gate")
M = _script("automerge_check")

QUIET = """# BRIEF 2026-10-01T04:00Z | window 00:00→04:00 | DEMO
STATUS  ok
NEEDS_ACTION no
JOBS    done - | waiting 1 | running backfill | backfill cells done 8
"""
ACTION = """# BRIEF 2026-10-01T08:00Z | window 04:00→08:00 | DEMO
STATUS  error
NEEDS_ACTION yes
WHY 1 formation confirmed nr7_breakout → formations/nr7_breakout.md
WHY 2 drawdown 3.1% → HEALTH.md
JOBS    done - | waiting 0 | running - | backfill cells done 8
"""


AGENTS = """manager:
  max_runs_per_day: 4
  wake_if: [needs_action, new_trusted_pattern, partner_reply, drawdown_alert, research_queue_empty]
"""

def test_the_gate_reads_the_owners_limits():
    runs, wake = G.agents_limits((ROOT / "control/agents.yaml").read_text(encoding="utf-8"))
    assert runs == 2 and wake == set()                  # 2026-10-12: the Manager runs twice a day (11:00, 23:00 UTC), the gate wakes nobody
    runs, wake = G.agents_limits(AGENTS)
    assert runs == 4 and {"needs_action", "partner_reply", "research_queue_empty"} <= wake


def test_a_quiet_brief_wakes_nobody_and_needs_action_wakes_once():
    lim = set(G.REASONS)
    wake, why, st = G.decide(G.brief_info(QUIET), [], {}, "2026-10-01", 4, lim)
    assert not wake and why == []
    b = G.brief_info(ACTION)
    assert b["needs_action"] and b["why"][0].startswith("formation confirmed") and b["queue_empty"]
    wake, why, st = G.decide(b, [], st, "2026-10-01", 4, lim)
    assert wake and why[0].startswith("needs_action: formation confirmed") and why[1].startswith("research_queue_empty")
    wake, why, st = G.decide(b, [], st, "2026-10-01", 4, lim)           # the same BRIEF again (another push)
    assert not wake and st["runs"] == 1


def test_a_partner_reply_wakes_and_our_read_rename_does_not():
    changed = ("A\tZ_Communication/trading_bot/NEW-TB-3.md\n"
               "R100\tZ_Communication/tradelab/NEW-TL-3.md\tZ_Communication/tradelab/TL-3-READ.md\n"
               "R100\tZ_Communication/trading_bot/NEW-TB-2.md\tZ_Communication/trading_bot/TB-2-READ.md\n"
               "M\tresults/BRIEF.md\n")
    assert G.partner_replies(changed) == ["TB-3"]
    wake, why, _ = G.decide(None, ["TB-3"], {}, "2026-10-01", 4, set(G.REASONS))
    assert wake and why == ["partner_reply: TB-3"]


def test_the_daily_cap_keeps_one_run_for_the_deep_review():
    st, lim = {}, set(G.REASONS)
    woke = 0
    for h in range(6):
        b = G.brief_info(ACTION.replace("08:00Z", f"{h:02d}:00Z"))
        wake, why, st = G.decide(b, [], st, "2026-10-01", 4, lim)
        woke += wake
    assert woke == 3 and why[0].startswith("capped")
    wake, _, st = G.decide(G.brief_info(ACTION.replace("08:00Z", "23:00Z")), [], st, "2026-10-02", 4, lim)
    assert wake and st["runs"] == 1                                      # a new UTC day


def test_the_script_writes_github_outputs(tmp_path, capsys):
    (tmp_path / "BRIEF.md").write_text(ACTION, encoding="utf-8")
    (tmp_path / "agents.yaml").write_text(AGENTS, encoding="utf-8")
    assert G.main(["--brief", str(tmp_path / "BRIEF.md"), "--state", str(tmp_path / "s.json"),
                   "--agents", str(tmp_path / "agents.yaml"), "--today", "2026-10-01"]) == 0
    out = capsys.readouterr().out.splitlines()
    assert out[0] == "wake=true" and out[1].startswith("reasons=needs_action: formation confirmed")
    assert json.loads((tmp_path / "s.json").read_text())["runs"] == 1


def test_only_the_managers_own_files_merge_by_themselves():
    ok, why = M.check("M\tcontrol/portfolio.yaml\nA\tstrategies/ema_pullback/v2.tsf.yaml\n"
                      "M\tstrategies/ema_pullback/CHANGELOG.md\nA\tresearch/journal/2026-10-01.md\nM\tTODO.md\n"
                      "M\tDRAFT - TL-3.md\n")
    assert ok, why
    for bad in ("M\tcontrol/safety.yaml", "M\tcontrol/agents.yaml", "M\tsrc/tradelab/cli.py",
                "M\t.github/workflows/auto-merge.yml", "M\tstrategies/ema_pullback/v1.tsf.yaml",
                "D\tstrategies/ema_pullback/v1.tsf.yaml", "M\tdocs/EVIDENCE.md", "M\tCLAUDE.md",
                "R100\tcontrol/safety.yaml\tcontrol/jobs/x.yaml"):
        ok, why = M.check(bad + "\n")
        assert not ok, bad
    assert M.check("") == (False, "no changed files")
