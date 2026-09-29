"""The Trader and the Lab talking over real HTTP, with the fake cTrader broker behind the Trader."""
import json
import os
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

import pytest

from tradelab.sync.client import TraderClient, TraderError, TraderUnreachable

from .conftest import TOKEN, market_order

UTC = timezone.utc


def get(url, token=None):
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"} if token else {})
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code


def test_api_needs_the_token_except_healthz(traders):
    t = traders()
    assert get(t.url + "/healthz") == 200
    assert get(t.url + "/status") == 401
    assert get(t.url + "/status", "wrong-token-000000000000") == 401
    assert get(t.url + "/status", TOKEN) == 200


def test_trader_connects_records_and_lab_collects(traders, lab, broker):
    t = traders()
    c = TraderClient(t.url, TOKEN)
    t.wait(lambda: c.status()["broker"]["connected"])
    st = c.status()
    assert st["node"] == "vps1" and st["mode"] == "trading" and st["account"]["id"] == "1001"
    assert st["can_open"] is False and "bundle" in st["can_open_reason"]           # no settings yet
    pid = market_order(broker)
    t.wait(lambda: c.status()["journal"]["uncollected"] >= 4)                      # started, connected, equity, deal
    L = lab(t)
    got = L.pull()
    assert got["new_rows"] >= 4 and got["acked"] == got["new_rows"]
    kinds = {r["kind"] for r in L.db.rows("vps1", st["store_id"], 0, got["upto"])}
    assert {"event", "deal", "equity"} <= kinds
    # keep_days=0: everything acknowledged is deleted, except rows of the still-open position
    left = t.store.rows(0, 1000)
    assert left and all(r["ref"] == pid for r in left)
    # repeated pull: nothing new, no duplicates
    again = L.pull()
    assert again["new_rows"] == 0 and L.db.count("vps1") == got["new_rows"]


def test_wrong_checksum_deletes_nothing(traders, lab):
    t = traders()
    c = TraderClient(t.url, TOKEN)
    t.wait(lambda: c.status()["journal"]["uncollected"] >= 2)
    rows, h = c.export(0)
    with pytest.raises(TraderError) as e:
        c.ack(h["store_id"], h["last_seq"], len(rows), "0" * 64)
    assert e.value.status == 409
    with pytest.raises(TraderError) as e:
        c.ack("another-db", h["last_seq"], len(rows), "0" * 64)
    assert e.value.status == 409
    assert t.store.acked_upto == 0 and len(t.store.rows(0, 1000)) >= len(rows)


def test_recent_rows_are_kept_for_the_safety_limits(traders, lab):
    t = traders(keep_days=2)
    c = TraderClient(t.url, TOKEN)
    t.wait(lambda: c.status()["journal"]["uncollected"] >= 2)
    got = lab(t).pull()
    assert got["acked"] >= 2 and got["deleted_on_trader"] == 0
    assert c.status()["journal"]["uncollected"] == 0


def test_bundle_push_apply_and_refuse(traders, lab):
    t = traders()
    L = lab(t)
    res = L.push()
    assert res["sent"] and res["accepted"]
    assert L.push()["sent"] is False                                    # already pending: not sent twice
    pending = t.runtime.bundles.dir / "pending.json"
    old = time.time() - 120
    os.utime(pending, (old, old))                                       # as if a bar had closed since
    c = TraderClient(t.url, TOKEN)
    t.wait(lambda: (c.status()["bundle"]["applied"] or {}).get("sha256") == res["sha256"])
    assert (t.runtime.bundles.files_dir / "control" / "bot.yaml").exists()
    bad = L.bundle()
    bad["files"]["control/bot.yaml"] = "mode: yolo\n"
    with pytest.raises(TraderError) as e:
        c.put_bundle(bad)
    assert e.value.status == 422 and any("sha256" in x for x in e.value.detail["errors"])
    assert (c.status()["bundle"]["applied"] or {}).get("sha256") == res["sha256"]    # the old one stays


def test_standby_resume_and_the_gate(traders):
    t = traders()
    c = TraderClient(t.url, TOKEN)
    assert c.standby("test")["mode"] == "standby"
    st = c.status()
    assert st["mode"] == "standby" and st["can_open"] is False and st["mode_reason"] == "test"
    assert c.resume("test over")["mode"] == "trading"


def test_another_traders_new_position_forces_standby(traders, broker):
    t = traders(node="vps1")
    c = TraderClient(t.url, TOKEN)
    t.wait(lambda: c.status()["broker"]["connected"])
    market_order(broker, label="tl:pc:london_breakout@v1|EURUSD M15")
    t.wait(lambda: c.status()["mode"] == "standby")
    assert "two Traders" in c.status()["mode_reason"]


def test_bars_endpoint(traders):
    t = traders()
    c = TraderClient(t.url, TOKEN)
    t.wait(lambda: c.status()["broker"]["connected"])
    end = datetime(2026, 9, 25, 12, tzinfo=UTC)
    bars = c.bars("EURUSD", "H1", end - timedelta(hours=10), end)
    assert len(bars) == 10 and len(bars[0]) == 6
    with pytest.raises(TraderError) as e:
        c.bars("EURUSD", "M1", end - timedelta(days=60), end)
    assert e.value.status == 422


def test_lab_status_offline_alert_and_recovery(tmp_path, lab, traders):
    t = traders()
    L = lab(t)
    assert L.check("primary")["online"]
    L.env = {**L.env, "TRADER_URL": "http://127.0.0.1:9"}            # nothing listens there
    now = datetime.now(UTC)
    assert L.check("primary", now)["online"] is False and not L.alerts()
    L.check("primary", now + timedelta(minutes=6))
    assert L.alerts()[0]["code"] == "TRADER_OFFLINE"
    L.env = {**L.env, "TRADER_URL": t.url}
    assert L.check("primary")["online"] and L.alerts()[0]["code"] == "TRADER_BACK"
    with pytest.raises(TraderUnreachable):
        TraderClient("http://127.0.0.1:9", TOKEN, timeout=1).status()


def test_worker_tick_pulls_and_pushes(traders, lab):
    t = traders()
    L = lab(t)
    c = TraderClient(t.url, TOKEN)
    t.wait(lambda: c.status()["journal"]["uncollected"] >= 2)
    done = L.tick()
    assert "pull:primary" in done and "push:primary" in done
    assert datetime.fromisoformat(L.state["next_pull"]["primary"]).minute == 30
    assert L.tick() == {}                                               # nothing due, bundle already there
    summary = json.loads(json.dumps(L.summary()))
    assert summary["traders"]["primary"]["online"] is True


def test_takeover_and_handback(traders, lab, broker):
    vps = traders(node="vps1")
    pc = traders(node="pc", start_mode="standby")
    L = lab(vps, pc)
    cv, cp = TraderClient(vps.url, TOKEN), TraderClient(pc.url, TOKEN)
    assert cp.status()["mode"] == "standby"
    steps = L.takeover()
    assert cv.status()["mode"] == "standby" and cp.status()["mode"] == "trading" and L.state["active"] == "backup"
    assert any("primary: standby" in s for s in steps)
    steps = L.handback()
    assert cv.status()["mode"] == "trading" and cp.status()["mode"] == "standby" and L.state["active"] == "primary"
    assert any("collected" in s for s in steps)
