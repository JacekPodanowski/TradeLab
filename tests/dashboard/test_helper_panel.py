"""The PC helper on the Research page (dashboard/helper_panel.py, lab_pages.core_columns / tasks_left): the Full
power button, the helper's state, the PC's cores on the Cores card and the finish time with and without the PC."""
import json
from datetime import datetime, timezone

import pytest

from tradelab.dashboard.lab_pages import core_columns, tasks_left
from tradelab.research import helper

HX = {"HX-Request": "true"}


@pytest.fixture
def hp_client(make_client, tmp_path):
    return make_client(repo_root=tmp_path)


def test_full_power_is_set_and_ended_from_the_panel(hp_client, tmp_path):
    data = tmp_path / "data"
    html = hp_client.get("/p/helper").text
    assert "Full power" in html and "12 h" in html and "not running on this PC" in html
    assert hp_client.post("/p/helper/full", data={"hours": "3"}).status_code == 403      # the buttons only
    html = hp_client.post("/p/helper/full", data={"hours": "3"}, headers=HX).text
    assert helper.full_until(data) is not None and "full power until" in html
    hp_client.post("/p/helper/full", data={"hours": "0"}, headers=HX)
    assert helper.full_until(data) is None
    assert 'hx-get="/p/helper"' in hp_client.get("/p/research").text


def test_the_helper_state_shows_its_mode_cores_and_why_it_backs_off(hp_client, tmp_path):
    p = tmp_path / "data" / "helper" / "state.json"
    p.parent.mkdir(parents=True)
    p.write_text(json.dumps({"at": datetime.now(timezone.utc).isoformat(), "mode": "backoff", "cores": 2, "most": 8,
                             "running": [{"title": "x"}], "link": {"ok": True}, "updating": None,
                             "load": {"others_cpu": 55.0, "free_mb": 6144, "why": "other programs use 55% of the CPU"}}))
    html = hp_client.get("/p/helper").text
    assert "backoff · 2 of 8 cores · 1 running · others 55% CPU · 6.0 GB free" in html
    assert "backing off: other programs use 55% of the CPU" in html


def test_the_pcs_cores_and_the_finish_time_with_and_without_the_pc():
    st = {"cores_local": 2, "updated_at": "2026-10-11T10:00:00+00:00",
          "cores": [{"n": 1, "lane": "backtests", "now": None, "next": [{"title": "a", "lane": "backtests", "vps_s": 600}]},
                    {"n": 2, "lane": "formations", "now": None, "next": []},
                    {"n": 3, "lane": None, "pc": True, "now": {"title": "backfill x 10Y", "lane": "backtests",
                                                               "vps_s": 1200, "pc_s": 600}, "next": []}],
          "left": {"tasks": 10, "by_lane": {"backtests": 10}, "unknown": [], "eta_s": 3600, "eta_vps_s": 7200,
                   "eta_pc_s": 3600}}
    cols = core_columns(st)
    assert [c["name"] for c in cols] == ["Core 1", "Core 2", "PC 1"] and cols[2]["pc"]
    assert cols[2]["now_times"] == " · VPS ~20 min · PC ~10 min" and cols[0]["next"][0]["times"] == " · VPS ~10 min"
    assert tasks_left(st, "UTC")["text"].endswith("all done: ~1 h 00 min with the PC, ~2 h 00 min VPS only")
