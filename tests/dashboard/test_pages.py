"""Server-rendered pages and HTMX fragments render from the fixtures."""
import re

import pytest

from tradelab.dashboard.render import fmt_duration, fmt_r, fmt_usd_short, markdown

PAGES = {
    "overview": ["Account equity", "Leaderboard", "Flags", "Open positions", "Evolution",
                 "Agent review", "g-review", "rv-head", "rv-text", "<b>+0.15R a trade on 1,687 trades</b>",
                 'data-chart="equity"', 'data-chart="spark"', 'data-chart="ci"', 'id="tiles"'],
    "strategies": ["london_breakout_au", "ADJUSTED", "For gold (XAUUSD), based on london_breakout@v1", "3/10 used", "<details class=\"srow\" data-fam=", "srow-head", "class=\"vv\" data-v=\"d\""],
    "trades": ["Timeframe", "Exit reason", 'name="from"', 'hx-get="/p/trades/rows"', "tr class=\"click\""],
    "agent": ["Daily note", "Reviews today", "Experiments", "<b>Decided.</b>", "<code>index_orb@v2</code>"],
    "health": ["Uptime", "Offline gaps", "Errors", "7h 55m", "ORD_10016"],
    "review": ["Keep", "Pin", "Prune", 'hx-post="/p/review/'],
}


def test_shell_has_topbar_status_and_nav(client):
    html = client.get("/").text
    for id_, _ in [("overview", 0), ("strategies", 0), ("trades", 0), ("agent", 0), ("health", 0)]:
        assert f'href="#{id_}"' in html
    assert 'href="#review"' not in html and 'id="reviewCount"' not in html   # off the nav; #review still opens
    assert "Running" in html and '<span id="modeChip" class="mode demo">demo</span>' in html
    assert 'id="hbState" class="hb-state" title="Trader heartbeat">OK</span>' in html and "s ago" not in html
    assert 'id="medBtn"' in html and 'id="medData" hidden>' in html
    assert 'hx-trigger="every 10s [!document.hidden], refresh"' in html
    assert "sample data" in html
    assert "integrity=" in html and "htmx/2.0.4" in html and "idiomorph@0.7.3" in html


@pytest.mark.parametrize("page", PAGES)
def test_page_renders(client, page):
    res = client.get(f"/p/{page}")
    assert res.status_code == 200
    for needle in PAGES[page]:
        assert needle in res.text, f"{page}: missing {needle!r}"


def test_unknown_page_is_404(client):
    assert client.get("/p/nope").status_code == 404


def test_overview_numbers_always_carry_a_sign(client):
    html = re.sub(r"<small>.*?</small>", "", client.get("/p/overview").text)   # free-text notes may quote sizes
    for m in re.finditer(r"(?<![\w.])([+−]?)\d+\.\d{2}R\b", html):
        assert m.group(1), f"unsigned R value near: {html[m.start() - 40:m.end()]}"


def test_status_fragment_is_out_of_band_only(client):
    html = client.get("/p/status").text
    ids = re.findall(r'id="(\w+)"[^>]*hx-swap-oob="true"', html)
    assert set(ids) == {"statusDot", "statusLbl", "modeChip", "hbState", "statusKv", "medData", "workChip"}


@pytest.mark.parametrize("part", ["tiles", "flags", "positions"])
def test_overview_refresh_fragments(client, part):
    assert client.get(f"/p/overview/{part}").status_code == 200


def test_trade_rows_filter_and_detail_drawer(client):
    rows = client.get("/p/trades/rows", params={"symbol": "XAUUSD", "side": "long"}).text
    assert "XAUUSD" in rows and "EURUSD</td>" not in rows
    assert "No trades match" in client.get("/p/trades/rows", params={"from": "2030-01-01"}).text
    trade_id = client.get("/api/trades?limit=1").json()[0]["id"]
    drawer = client.get(f"/p/trades/{trade_id}").text
    assert 'role="dialog"' in drawer and 'data-chart="price"' in drawer and "Context at entry" in drawer


def test_formatting_helpers():
    assert fmt_r(0.31) == "+0.31R" and fmt_r(-0.09) == "−0.09R" and fmt_r(9.6, 1) == "+9.6R"
    assert fmt_usd_short(1_000_000) == "$1M" and fmt_usd_short(250_000) == "$250k"
    assert fmt_duration(28500) == "7h 55m" and fmt_duration(3840) == "1h 04m" and fmt_duration(300) == "5m"


def test_markdown_escapes_html():
    out = markdown("**Seen.** <script>x</script> `a<b`\n\n- one\n- two")
    assert "<script>" not in out and "&lt;script&gt;" in out
    assert "<b>Seen.</b>" in out and "<code>a&lt;b</code>" in out and "<ul><li>one</li><li>two</li></ul>" in out


def test_a_live_refresh_gets_204_while_the_page_is_unchanged(client):
    """static/app.js refreshes the open page with the hash of what it shows (owner, 2026-10-06)."""
    r = client.get("/p/overview")
    h = r.headers["x-live-hash"]
    assert r.status_code == 200 and len(h) == 16
    again = client.get("/p/overview", headers={"X-Live-Hash": h})
    assert again.status_code == 204 and again.text == ""
    assert client.get("/p/overview", headers={"X-Live-Hash": "something-else"}).status_code == 200
