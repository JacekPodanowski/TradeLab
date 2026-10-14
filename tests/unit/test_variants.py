"""T-121: the climb's widening moves in evolver/variants.py (the swing score design §4): add a symbol group, add a
neighbour timeframe, the tracks a widening adds, and the bar coverage a new symbol needs."""
import pytest

from tradelab.evolver import variants as V

GROUPS = {"fx": ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD"], "eur": ["EURUSD", "EURJPY"],
          "usidx": ["NAS100", "US500"], "jpy": ["USDJPY", "EURJPY"], "au": ["XAUUSD"]}
DAY = 86400.0


def doc(symbols=("EURUSD",), tfs=("M15",), avoid=None) -> dict:
    m = {"symbols": list(symbols), "timeframes": list(tfs)}
    if avoid:
        m["avoid"] = list(avoid)
    return {"market": m}


def by_path(moves, path):
    return [c for c in moves if c["path"] == path]


def test_a_group_not_yet_traded_is_added_whole_with_only_its_usable_symbols():
    usable = {"GBPUSD", "USDJPY", "NAS100", "US500", "XAUUSD"}.__contains__   # AUDUSD has no bars on train
    groups = {c["group"]: c["to"] for c in by_path(V.widenings(doc(), GROUPS, usable), "market.symbols")}
    assert groups["fx"] == ["EURUSD", "GBPUSD", "USDJPY"]            # whole group, AUDUSD left out (no bars)
    assert groups["usidx"] == ["EURUSD", "NAS100", "US500"] and groups["au"] == ["EURUSD", "XAUUSD"]
    assert "eur" not in groups                                        # EURJPY has no bars: eur is all traded


def test_a_mostly_traded_group_is_not_offered_and_the_same_symbols_only_once():
    d = doc(symbols=("EURUSD", "GBPUSD", "USDJPY"))
    usable = (lambda s: True)
    groups = {c["group"]: c["to"] for c in by_path(V.widenings(d, GROUPS, usable), "market.symbols")}
    assert "fx" not in groups                                         # 1 new of 4: it would pick one symbol
    assert groups["eur"] == ["EURUSD", "GBPUSD", "USDJPY", "EURJPY"]  # 1 new of 2: half the group is new
    assert "jpy" not in groups                                        # the same new symbol as eur: tried once


def test_a_neighbour_timeframe_is_added_on_the_engines_ladder():
    every = (lambda s: True)
    tfs = [c["to"] for c in by_path(V.widenings(doc(tfs=("M30", "H1")), {}, every), "market.timeframes")]
    assert tfs == [["M15", "M30", "H1"], ["M30", "H1", "H4"]]
    assert [c["to"] for c in by_path(V.widenings(doc(tfs=("H4",)), {}, every), "market.timeframes")] == [["H1", "H4"]]
    single = {"market": {"symbols": ["EURUSD"], "timeframe": "M1"}}  # the single `timeframe` form
    assert [c["to"] for c in V.widenings(single, {}, every)] == [["M1", "M5"]]
    assert V.widenings(doc(tfs=("M30",)), {}, lambda s: False) == []  # a traded symbol without bars: no widening


def test_a_widening_adds_tracks_and_skips_the_avoided_ones():
    tracks = [["EURUSD", "M15"], ["EURUSD", "M30"]]
    sym = {"path": "market.symbols", "from": ["EURUSD"], "to": ["EURUSD", "GBPUSD"], "group": "fx"}
    tf = {"path": "market.timeframes", "from": ["M15", "M30"], "to": ["M15", "M30", "H1"]}
    assert V.tracks_after(tracks, [sym]) == tracks + [["GBPUSD", "M15"], ["GBPUSD", "M30"]]
    assert V.tracks_after(tracks, [sym], avoid=["GBPUSD@M30"]) == tracks + [["GBPUSD", "M15"]]
    both = V.tracks_after(tracks, [tf, sym])
    assert sorted(both) == sorted([[s, t] for s in ("EURUSD", "GBPUSD") for t in ("M15", "M30", "H1")])
    assert sorted(V.tracks_after(tracks, [sym, tf])) == sorted(both)  # either order: every symbol on every timeframe
    drop = {"path": "market.symbols", "from": ["EURUSD", "GBPUSD"], "to": ["EURUSD"]}
    assert V.tracks_after(both, [drop]) == [t for t in both if t[0] == "EURUSD"]   # a narrowing as before


def test_a_widening_never_brings_back_the_files_inactive_symbols():
    # 2026-10-14: index_orb lists US30 (inactive: not a track); a group widening added it back, and its backtest
    # failed for want of costs, which ended the family's chain
    tracks = [["NAS100", "M5"]]
    grp = {"path": "market.symbols", "from": ["NAS100", "US30"], "to": ["NAS100", "US30", "GER40"], "group": "eu"}
    assert V.tracks_after(tracks, [grp]) == tracks + [["GER40", "M5"]]
    tf = {"path": "market.timeframes", "from": ["M5"], "to": ["M5", "M15"]}
    assert V.tracks_after(tracks, [tf, grp]) == tracks + [["NAS100", "M15"], ["GER40", "M5"], ["GER40", "M15"]]


def test_apply_widens_or_narrows_but_never_both_at_once():
    d = {"market": {"symbols": ["EURUSD", "GBPUSD"], "timeframe": "M15"}}
    wide = V.apply(d, [{"path": "market.symbols", "from": ["EURUSD", "GBPUSD"], "to": ["EURUSD", "GBPUSD", "USDJPY"]},
                       {"path": "market.timeframes", "from": ["M15"], "to": ["M15", "M30"]}])
    assert wide["market"] == {"symbols": ["EURUSD", "GBPUSD", "USDJPY"], "timeframes": ["M15", "M30"]}
    assert V.apply(d, [{"path": "market.symbols", "from": ["EURUSD", "GBPUSD"], "to": ["EURUSD"]}])["market"]["symbols"] == ["EURUSD"]
    with pytest.raises(ValueError, match="narrows or widens"):         # a swap is neither
        V.apply(d, [{"path": "market.symbols", "from": ["EURUSD", "GBPUSD"], "to": ["EURUSD", "USDJPY"]}])


def test_label_names_the_group_and_what_it_adds():
    assert V.label([{"path": "market.symbols", "from": ["EURUSD"], "to": ["EURUSD", "GBPUSD", "USDJPY"],
                     "group": "fx"}]) == "+group fx: GBPUSD,USDJPY (symbol)"
    assert V.label([{"path": "market.timeframes", "from": ["M15"], "to": ["M15", "M30"]}]) == "+M30 (timeframe)"
    assert V.label([{"path": "market.symbols", "from": ["EURUSD", "GBPUSD"], "to": ["EURUSD"]}]) == "-GBPUSD (symbol)"


def test_covers_needs_bars_over_the_whole_window():
    a, b = 100 * DAY, 400 * DAY
    assert V.covers([[90 * DAY, 410 * DAY]], a, b)
    assert V.covers([[90 * DAY, 200 * DAY], [203 * DAY, 398 * DAY]], a, b)       # a 3-day gap, ends 2 days early
    assert not V.covers([[150 * DAY, 410 * DAY]], a, b)                            # starts 50 days late
    assert not V.covers([[90 * DAY, 200 * DAY], [230 * DAY, 410 * DAY]], a, b)     # a month missing
    assert not V.covers([], a, b)


def test_symbol_groups_reads_the_config(tmp_path):
    (tmp_path / "config").mkdir()
    (tmp_path / "config" / "symbol_groups.yaml").write_text(
        "groups:\n  fx: {name: forex, symbols: [EURUSD, GBPUSD]}\n  au: {name: gold, symbols: [XAUUSD]}\n",
        encoding="utf-8")
    assert V.symbol_groups(tmp_path) == {"fx": ["EURUSD", "GBPUSD"], "au": ["XAUUSD"]}
    assert V.symbol_groups(tmp_path / "nowhere") == {}
