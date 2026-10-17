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
    assert "Full power" in html and "12 h" in html and "no PC helper connected" in html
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
    assert "backing off" not in html            # owner, 2026-10-11: the mode and "others 55% CPU" say enough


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


def _state(tmp_path, **kw):
    p = tmp_path / "data" / "helper" / "state.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    st = {"at": datetime.now(timezone.utc).isoformat(), "mode": "full", "cores": 6, "most": 8, "usual": 6,
          "running": [{"title": f"t{i}"} for i in range(6)], "link": {"ok": True}, "updating": None, "load": None}
    p.write_text(json.dumps({**st, **kw}))


VPS = {"cores_local": 4, "cores": [{"n": i, "now": {"title": "x"} if i <= 4 else None, "pc": i > 4} for i in range(1, 9)]}


def test_the_work_line_shows_both_machines_and_why_the_pc_does_less(tmp_path):
    from tradelab.dashboard.helper_panel import work_line
    data = tmp_path / "data"
    assert work_line(data, VPS, True)["text"] == "VPS 4/4 · PC (off: the helper container isn't running)"
    _state(tmp_path)
    assert work_line(data, VPS, True)["text"] == "VPS 4/4 · PC 6/8"
    _state(tmp_path, mode="backoff", running=[], load={"why": "other programs use 55% of the CPU"})
    assert work_line(data, VPS, True)["text"] == "VPS 4/4 · PC 0/8"
    helper.set_sleep(data, 2)
    w = work_line(data, VPS, False)
    assert w["pc"]["state"] == "sleep" and w["text"] == "VPS 4/4 (asleep) · PC 0/8" and w["pc"]["why"].startswith("asleep until ")


def test_sleep_and_wake_this_pc_from_the_panel_and_the_cores_card_shows_both(hp_client, tmp_path):
    data = tmp_path / "data"
    assert hp_client.post("/p/helper/sleep", data={"hours": "2"}).status_code == 403
    html = hp_client.post("/p/helper/sleep", data={"hours": "2"}, headers=HX).text
    assert helper.sleep_state(data) and "asleep until" in html and "Wake this PC" in html
    helper.set_full(data, 3)                                            # the newer wins
    assert helper.sleep_state(data) is None
    hp_client.post("/p/helper/sleep", data={"hours": "0"}, headers=HX)  # until woken
    assert helper.sleep_state(data)["until"] is None and helper.full_until(data) is None
    hp_client.post("/p/helper/sleep", data={"on": "false"}, headers=HX)
    assert helper.sleep_state(data) is None
    assert hp_client.post("/api/helper/sleep?hours=1").json()["sleep"]["why"] == "sleep"
    assert hp_client.delete("/api/helper/sleep").json()["sleep"] is None
    assert "PC (off: the helper container" in hp_client.get("/p/research/cores").text


def test_research_page_renders_the_helper_card_in_place(client):
    """The live refresh morphs the page with the server's HTML: an empty #helperCard there wiped the card's buttons."""
    html = client.get("/p/research").text
    card = html.split('id="helperCard"', 1)[1].split('<h3 class="rs-sub">VPS</h3>', 1)[0]
    assert "Full power" in card and "Sleep this PC" in card and 'hx-post="/p/helper/full"' in card


def test_the_card_shows_a_helper_on_another_machine_from_the_vps_view(tmp_path):
    """The panel runs on the VPS: no data/helper/state.json there, the helper is the hub's `worker.helper`."""
    from tradelab.dashboard.helper_panel import ctx
    now = datetime.now(timezone.utc)
    h = {"name": "pc", "online": True, "code_ok": True, "cores": 6, "most": 8, "mode": "away", "running": 3, "load": None,
         "seen": now.isoformat(timespec="seconds")}
    c = ctx(tmp_path / "data", {"helper": h}, now)
    assert c["hp_on"] and c["hp"]["mode"] == "away" and c["hp"]["most"] == 8 and len(c["hp"]["running"]) == 3
    assert not ctx(tmp_path / "data", {"helper": {**h, "online": False}}, now)["hp_on"]
    assert not ctx(tmp_path / "data", None, now)["hp_on"]
