"""The PC's panel reading the VPS Lab through the lab-api (docs/VPS.md, phase 3): the panel runs in remote mode on one
folder, the lab-api serves another (the VPS's repo), and the panel's transport is wired straight into the server."""
import subprocess
from datetime import datetime, timezone

import pytest
import yaml
from fastapi.testclient import TestClient

from tradelab import labapi, labrpc
from tradelab.dashboard.api import FixtureSource
from tradelab.dashboard.app import create_app
from tradelab.dashboard.remote import LabClient, LabUnreachable
from tradelab.dashboard.settings import Settings

TOKEN = "t" * 40
HX = {"HX-Request": "true"}


@pytest.fixture
def vps(tmp_path):
    root = tmp_path / "vps"
    (root / "control").mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    return root


@pytest.fixture
def server(vps):
    return TestClient(labapi.create_app(vps, vps / "data", TOKEN, source=FixtureSource()))


def wire(server, token=TOKEN):
    def transport(path, body, headers):
        r = server.post(path, content=body, headers={**headers, "authorization": f"Bearer {token}"} if token else headers)
        return r.status_code, r.content
    return LabClient("http://vps:7778", token, transport=transport)


@pytest.fixture
def panel(tmp_path, server):
    def make(**kw):
        settings = Settings(auth="none", published_host="127.0.0.1", repo_root=tmp_path / "pc", lab_url="http://vps:7778",
                            lab_token=TOKEN)
        return TestClient(create_app(settings, lab_client=kw.get("client") or wire(server)))
    return make


# ---------------- the lab-api itself ----------------
def test_lab_api_needs_the_token(server):
    assert server.get("/healthz").text == "ok"
    assert server.post("/v1/source/review").status_code == 401
    assert server.post("/v1/source/review", headers={"authorization": "Bearer nope"}).status_code == 401
    assert server.post("/v1/source/review", headers={"authorization": f"Bearer {TOKEN}"}).status_code == 200


def test_lab_api_refuses_to_run_without_a_token(tmp_path):
    with pytest.raises(RuntimeError, match="LAB_TOKEN"):
        labapi.create_app(tmp_path, token="")


def test_lab_api_serves_only_listed_names(server):
    h = {"authorization": f"Bearer {TOKEN}"}
    assert server.post("/v1/source/__init__", headers=h).status_code == 404
    assert server.post("/v1/source/now", headers=h).status_code == 404
    assert server.post("/v1/call/os_system", headers=h).status_code == 404


def test_codec_keeps_datetimes_and_sets():
    doc = {"at": datetime(2026, 10, 11, 9, 30, tzinfo=timezone.utc), "v": {"v1", "v2"}, "rows": [("a", 1)]}
    back = labrpc.loads(labrpc.dumps(doc))
    assert back == {"at": doc["at"], "v": {"v1", "v2"}, "rows": [["a", 1]]}


# ---------------- the panel in remote mode ----------------
def test_panel_shows_what_the_vps_holds(panel):
    c = panel()
    assert c.get("/api/review").json() == FixtureSource().review()
    assert 'id="rv-london-v1"' in c.get("/p/review").text


def test_review_decision_is_made_on_the_vps(panel, server):
    c = panel()
    res = c.post("/api/review/london-v1", json={"decision": "prune"})
    assert res.status_code == 200 and res.json()["message"].startswith("Prune")
    assert {it["id"]: it for it in c.get("/api/review").json()}["london-v1"]["decision"] == "prune"
    assert c.post("/api/review/nope", json={"decision": "keep"}).status_code == 404     # NotFound crosses the link


def test_research_page_renders_from_the_vps(panel):
    html = panel().get("/p/research").text
    assert "<h1>Research</h1>" in html and "isn't reporting" in html


def test_the_zzz_sleeps_the_pc_helper_and_the_vps_keeps_researching(panel, vps, tmp_path):
    from tradelab.research import helper
    c = panel()
    assert c.post("/p/meditate", data={"on": "true"}, headers=HX).status_code == 200
    assert helper.sleep_state(tmp_path / "pc" / "data")["why"] == "meditate"          # this PC's helper only
    cfg = vps / "control" / "research.yaml"
    assert not cfg.exists() or yaml.safe_load(cfg.read_text()).get("override") is None
    assert c.get("/api/research").json()["meditation"] is None
    c.post("/p/meditate", data={"on": "false"}, headers=HX)
    assert helper.sleep_state(tmp_path / "pc" / "data") is None


def test_pause_vps_research_lands_on_the_vps(panel, vps):
    c = panel()
    c.post("/p/research/override", data={"state": "off", "duration": "2h"}, headers=HX)
    assert yaml.safe_load((vps / "control" / "research.yaml").read_text())["override"]["state"] == "off"


def test_research_write_errors_come_back_as_422(panel):
    res = panel().post("/api/research/windows", json={"days": ["mon"], "start": "10:00", "end": "10:00"})
    assert res.status_code == 422 and "same" in res.json()["detail"]


def test_htmx_research_change_lands_on_the_vps(panel, vps):
    c = panel()
    res = c.post("/p/research/windows", data={"days": ["mon", "tue"], "start": "09:00", "end": "11:00"}, headers=HX)
    assert res.status_code == 200
    assert yaml.safe_load((vps / "control" / "research.yaml").read_text())["windows"][0]["days"] == ["mon", "tue"]


def test_formations_and_harvester_pages_render_remote(panel):
    c = panel()
    assert c.get("/p/formations").status_code == 200
    assert c.get("/p/harvester").status_code == 200


def test_unreachable_vps_is_data_unavailable(panel):
    def down(path, body, headers):
        raise LabUnreachable("the VPS Lab is not reachable at http://vps:7778: timed out")
    c = panel(client=LabClient("http://vps:7778", TOKEN, transport=down))
    res = c.get("/p/research")
    assert res.status_code == 200 and "not reachable" in res.text
    assert c.get("/api/review").status_code == 503
    assert c.get("/").status_code == 200                     # the shell and the top bar still load


def test_wrong_token_is_reported(panel, server):
    c = panel(client=wire(server, token="x" * 40))
    assert "refused the token" in c.get("/p/research").text


def test_vps_link_in_the_top_bar(tmp_path, server):
    s = Settings(auth="none", published_host="127.0.0.1", repo_root=tmp_path, lab_url="http://vps:7778", lab_token=TOKEN,
                 vps_panel_url="http://vps1:8800")
    html = TestClient(create_app(s, lab_client=wire(server))).get("/").text
    assert 'href="http://vps1:8800"' in html


def test_every_listed_call_survives_the_wire_on_an_empty_lab(vps):
    """The real AnalyzerSource and every lab_pages call answer in JSON the codec can carry (no data yet = empty shapes)."""
    from tradelab.dashboard import lab_pages
    from tradelab.dashboard.api import AnalyzerSource, DataUnavailable
    server = TestClient(labapi.create_app(vps, vps / "data", TOKEN, source=AnalyzerSource(vps)))
    client = wire(server)
    for method in sorted(labapi.SOURCE_METHODS - {"decide", "trade"}):
        try:
            client.source(method)
        except DataUnavailable:
            pass
    for name in ("research_ctx", "cores_ctx", "research_data", "harvester_ctx", "formations_ctx", "trader_ctx",
                 "trader_summary", "meditation_state", "backfill_grid"):
        assert name in lab_pages.CALLS
        client.call(name)
    assert isinstance(client.source("traded_versions"), dict)
