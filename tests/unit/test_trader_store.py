"""The Trader's journal (ack + clean-up rules), the settings bundle and the Lab's pull schedule."""
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from tradelab.node.bundle import build, files_sha, strategy_files, validate
from tradelab.node.store import AckMismatch, TraderStore, digest
from tradelab.sync.lab import DEFAULTS, next_pull

ROOT = Path(__file__).resolve().parents[2]
UTC = timezone.utc


def old(days):
    return (datetime.now(UTC) - timedelta(days=days)).isoformat(timespec="milliseconds")


def test_ack_needs_matching_count_and_checksum(tmp_path):
    s = TraderStore(tmp_path / "t.db", keep_days=2)
    for i in range(5):
        s.add("event", {"i": i}, time=old(5))
    rows = s.rows(0, 100)
    n, h = digest(rows)
    with pytest.raises(AckMismatch):
        s.ack(5, n, "0" * 64)
    with pytest.raises(AckMismatch):
        s.ack(5, n - 1, h)
    with pytest.raises(AckMismatch):
        s.ack(6, n, h)                                               # beyond the last row
    assert s.acked_upto == 0 and s.count() == 5
    res = s.ack(5, n, h)
    assert res == {"acked_upto": 5, "deleted": 5, "rows_left": 0}


def test_cleanup_keeps_recent_rows_and_open_positions(tmp_path):
    s = TraderStore(tmp_path / "t.db", keep_days=2)
    s.add("deal", {"x": 1}, ref="P1", time=old(5))                  # still open -> kept
    s.add("deal", {"x": 2}, ref="P2", time=old(5))                  # closed -> deleted
    s.add("event", {"x": 3}, time=old(1))                           # recent -> kept
    s.add("event", {"x": 4}, time=old(3))                           # old -> deleted
    s.set_open_refs(["P1"])
    s.ack(4, *digest(s.rows(0, 100)))
    assert [r["data"]["x"] for r in s.rows(0, 100)] == [1, 3]
    # a later acknowledgement covers only the new rows
    s.add("event", {"x": 5}, time=old(4))
    n, h = digest(s.rows(4, 100))
    assert s.ack(5, n, h)["deleted"] == 1
    s.set_open_refs([])
    s.cleanup()
    assert [r["data"]["x"] for r in s.rows(0, 100)] == [3]


def test_unacknowledged_rows_are_never_deleted(tmp_path):
    s = TraderStore(tmp_path / "t.db", keep_days=0)
    s.add("event", {"x": 1}, time=old(30))
    assert s.cleanup() == 0 and s.count() == 1
    st = s.stats()
    assert st["uncollected"] == 1 and st["oldest_uncollected"] and st["db_bytes"] > 0


def test_store_id_survives_reopen_and_seen_dedupes(tmp_path):
    a = TraderStore(tmp_path / "t.db")
    sid = a.store_id
    assert a.seen("deal:1") is False and a.seen("deal:1") is True
    a.close()
    assert TraderStore(tmp_path / "t.db").store_id == sid
    assert TraderStore(tmp_path / "other.db").store_id != sid


def test_bundle_has_what_the_trader_needs():
    b = build(ROOT)
    assert validate(b) == []
    assert {"control/bot.yaml", "control/safety.yaml", "control/portfolio.yaml", "config/brokers/icmarkets.yaml"} <= set(b["files"])
    assert "control/sizing.yaml" in b["files"]
    assert any(f.startswith("strategies/index_orb/v") for f in b["files"])      # whichever version trades (v1 is pruned)
    assert b["sha256"] == files_sha(b["files"])


def test_bundle_skips_disabled_families_and_pruned_versions(tmp_path):
    (tmp_path / "control").mkdir()
    for fam in ("a", "b"):
        d = tmp_path / "strategies" / fam
        d.mkdir(parents=True)
        for v in (1, 2):
            (d / f"v{v}.tsf.yaml").write_text(f"meta: {{id: {fam}}}\nmarket: {{symbols: [EURUSD]}}\n")
    (tmp_path / "control/portfolio.yaml").write_text("families:\n  a: {enabled: true, prune: [v1]}\n  b: {enabled: false}\n")
    assert strategy_files(tmp_path) == ["strategies/a/v2.tsf.yaml"]
    assert strategy_files(tmp_path, proven={"a@v1", "b@v2"}) == []          # proven, but pruned or disabled
    (tmp_path / "control/portfolio.yaml").write_text("families:\n  a: {enabled: true}\n")
    assert strategy_files(tmp_path, proven={"a@v2"}) == ["strategies/a/v2.tsf.yaml"]   # only proven versions trade


def test_bundle_validation_catches_damage():
    b = build(ROOT)
    bad = {**b, "files": {**b["files"], "control/bot.yaml": "mode: [unclosed"}}
    bad["sha256"] = files_sha(bad["files"])
    assert any("not valid YAML" in e for e in validate(bad))
    assert any("sha256" in e for e in validate({**b, "sha256": "x"}))
    evil = {**b, "files": {**b["files"], "../../etc/x": "a: 1"}}
    evil["sha256"] = files_sha(evil["files"])
    assert any("unsafe path" in e for e in validate(evil))
    missing = {k: v for k, v in b["files"].items() if k != "control/safety.yaml"}
    assert any("safety.yaml is missing" in e for e in validate({"files": missing, "sha256": files_sha(missing)}))
    risky = {**b["files"], "control/safety.yaml": "max_open_risk_pct: 90\nkill_drawdown_pct: 30\n"}
    assert any("max_open_risk_pct" in e for e in validate({"files": risky, "sha256": files_sha(risky)}))


def test_pull_slots_are_15_minutes_before_each_brief():
    t = datetime(2026, 9, 29, 3, 40, tzinfo=UTC)
    assert next_pull(t, DEFAULTS) == datetime(2026, 9, 29, 7, 30, tzinfo=UTC)
    assert next_pull(datetime(2026, 9, 29, 23, 31, tzinfo=UTC), DEFAULTS) == datetime(2026, 9, 30, 3, 30, tzinfo=UTC)
    assert next_pull(datetime(2026, 9, 29, 3, 29, tzinfo=UTC), DEFAULTS) == datetime(2026, 9, 29, 3, 30, tzinfo=UTC)
