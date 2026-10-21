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


def test_the_strategies_page_shows_the_book_card(make_client, tmp_path):
    """The Book (PLAN.md direction 11 part 6): an empty Lab says so; a written book shows its books, exam and bets."""
    assert "No book yet" in make_client().get("/p/strategies").text
    from tradelab.research import book
    (tmp_path / book.CSV).parent.mkdir(parents=True)
    (tmp_path / book.MD).write_text("# BOOK · 2026-10-21 00:09 UTC · book v3\n", encoding="utf-8")
    (tmp_path / book.CSV).write_text(
        ",".join(book.COLS) + "\n"
        "10Y,member,a@v1,demo,3.9,220.5,24.0,347,3229,book +7.24→+8.09; years 64%; pass; fdr no,2.55\n"
        "10Y,member,x@v2,candidate,1.3,26.5,77.4,2953,3107,book +8.09→+7.49; years 27%; fail; fdr no,-2.19\n"
        "10Y,exam,demo equal_swing,a@v1,8.09,,22.37,179,,placebo q95 1.9603 beat 1.000 p 0.0010 pass; "
        "worst 2019-08-25..2020-02-20; under water 288; 2018 1.0303; 2020 2.8069; 2021 2.0226; 2022 1.2253; all 3.7219,\n"
        "10Y,book,demo,a@v1,8.09,1126.6,22.37,288,3232,mean 3.5627; gain 2.271,\n"
        "10Y,cluster,C1,a@v1;x@v2,3.5,237.7,50.6,600,3230,mean 2.5525; gain 1.378,\n", encoding="utf-8")
    html = make_client().get("/p/strategies").text
    card = html.split('id="book"')[1].split('<div class="card srows">')[0]
    for needle in ("2026-10-21 00:09 UTC · book v3", "<b>demo</b>", "+8.09", "×2.27", ">pass<", "22.4 sd · 179 d",
                   "+3.72", "no candidate by ≥ 1.3 se", "One bet</span> a<span", "The members: 2 (1 on the demo)",
                   "2018 +1.03 · 2020 +2.81"):
        assert needle in card, needle
