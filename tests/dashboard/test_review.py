"""Review decisions: the POST endpoints, and the writer that changes control/portfolio.yaml and commits it."""
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

from tradelab.dashboard.portfolio import PortfolioError, Target, apply_decision, update_portfolio_text, write_decision

ROOT = Path(__file__).resolve().parents[2]


# ---------------- endpoints (fixture mode: nothing is written) ----------------
def test_api_post_decision(client):
    res = client.post("/api/review/london-v1", json={"decision": "prune"})
    assert res.status_code == 200
    body = res.json()
    assert body["queued"] is True and body["message"].startswith("Prune")
    items = {it["id"]: it for it in client.get("/api/review").json()}
    assert items["london-v1"]["decision"] == "prune"
    assert client.get("/api/status").json()["review_open"] == 2


def test_decisions_can_be_changed(client):
    client.post("/api/review/london-v1", json={"decision": "prune"})
    client.post("/api/review/london-v1", json={"decision": "keep"})
    items = {it["id"]: it for it in client.get("/api/review").json()}
    assert items["london-v1"]["decision"] == "keep"


def test_api_post_validation(client):
    assert client.post("/api/review/london-v1", json={"decision": "delete"}).status_code == 422
    assert client.post("/api/review/nope", json={"decision": "keep"}).status_code == 404


def test_htmx_post_returns_item_and_new_badge(client):
    res = client.post("/p/review/orb-v2-pin", data={"decision": "pin"}, headers={"HX-Request": "true"})
    assert res.status_code == 200
    assert 'id="rv-orb-v2-pin"' in res.text and "Pin recorded" in res.text
    assert 'class="btn rec done" id="rv-orb-v2-pin-pin"' in res.text
    assert 'id="reviewCount"' in res.text and 'hx-swap-oob="true">2</span>' in res.text


def test_fixture_mode_never_touches_the_repo(client, tmp_path):
    client.post("/api/review/london-v1", json={"decision": "prune"})
    assert not (tmp_path / "control").exists()


def test_cross_site_posts_are_refused(client):
    # a plain form post (no HX-Request header) can be sent by any web page: refused
    assert client.post("/p/review/london-v1", data={"decision": "prune"}).status_code == 403
    res = client.post("/api/review/london-v1", json={"decision": "prune"}, headers={"Origin": "http://evil.example"})
    assert res.status_code == 403
    assert client.get("/api/status").json()["review_open"] == 3


# ---------------- control/portfolio.yaml writer ----------------
SAMPLE = """# header comment
families:
  london_breakout:   {enabled: true}
  index_orb:         {enabled: true, pin: [v1]}      # keep this comment
  rsi2_reversion:    {enabled: true}

# trailing comment
"""


@pytest.mark.parametrize("decision, version, expect", [
    ("prune", 1, {"enabled": True, "prune": ["v1"]}),
    ("pin", 3, {"enabled": True, "pin": ["v3"]}),
    ("keep", 1, {"enabled": True}),
    ("prune", None, {"enabled": False}),
    ("keep", None, {"enabled": True}),
])
def test_apply_decision(decision, version, expect):
    assert apply_decision({"enabled": True}, Target("x", version), decision) == expect


def test_later_decision_replaces_earlier():
    e = apply_decision({"enabled": True}, Target("x", 2), "prune")
    e = apply_decision(e, Target("x", 2), "pin")
    assert e == {"enabled": True, "pin": ["v2"]}
    e = apply_decision(e, Target("x", 2), "keep")
    assert e == {"enabled": True}


def test_update_keeps_comments_and_other_lines():
    out = update_portfolio_text(SAMPLE, Target("index_orb", 2), "pin")
    assert "  index_orb:         {enabled: true, pin: [v1, v2]}      # keep this comment\n" in out
    assert out.replace("{enabled: true, pin: [v1, v2]}", "{enabled: true, pin: [v1]}") == SAMPLE
    assert yaml.safe_load(out)["families"]["index_orb"] == {"enabled": True, "pin": ["v1", "v2"]}


def test_update_unknown_family_fails():
    with pytest.raises(PortfolioError):
        update_portfolio_text(SAMPLE, Target("nope", 1), "pin")


def test_update_real_portfolio_file_parses():
    text = (ROOT / "control/portfolio.yaml").read_text(encoding="utf-8")
    out = update_portfolio_text(text, Target("london_breakout", 1), "prune")
    assert yaml.safe_load(out)["families"]["london_breakout"]["prune"] == ["v1"]


@pytest.mark.skipif(not shutil.which("git"), reason="git not installed")
def test_write_decision_commits_only_the_portfolio(tmp_path, monkeypatch):
    for k, v in {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@x", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@x"}.items():
        monkeypatch.setenv(k, v)
    git = lambda *a: subprocess.run(["git", "-C", str(tmp_path), *a], capture_output=True, text=True, check=True).stdout
    git("init", "-q")
    (tmp_path / "control").mkdir()
    (tmp_path / "control/portfolio.yaml").write_text(SAMPLE, encoding="utf-8")
    (tmp_path / "other.txt").write_text("staged but not ours", encoding="utf-8")
    git("add", "other.txt")

    sha = write_decision(tmp_path, Target("london_breakout", 1), "prune", "london_breakout: v1 superseded")
    assert sha
    assert "london_breakout:   {enabled: true, prune: [v1]}" in (tmp_path / "control/portfolio.yaml").read_text()
    assert git("log", "-1", "--format=%s") == "review: prune london_breakout@v1 (owner, web panel)\n"
    assert git("show", "--name-only", "--format=", "HEAD").split() == ["control/portfolio.yaml"]
    assert "other.txt" in git("diff", "--cached", "--name-only")      # the owner's own staged work is untouched

    assert write_decision(tmp_path, Target("london_breakout", 1), "prune") is None    # same decision again: nothing to commit
