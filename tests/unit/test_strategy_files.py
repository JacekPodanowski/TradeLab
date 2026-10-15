"""Every strategy file in the library must be valid TSF (docs/STRATEGY_FORMAT.md).

This is the test-side reference of the validation rules until `tradelab validate` exists;
afterwards it keeps guarding the library in CI.
"""
import re
import zlib
from pathlib import Path

import pytest
import yaml

from tradelab.strategy.expr import FUNCS
from tradelab.strategy.spec import VERSIONS

ROOT = Path(__file__).resolve().parents[2]
FILES = sorted(p for p in (ROOT / "strategies").glob("*/v*.tsf.yaml") if not p.parent.name.startswith("_"))
BROKERS = {p.stem: yaml.safe_load(p.read_text(encoding="utf-8")) for p in (ROOT / "config/brokers").glob("*.yaml")}
GROUPS = yaml.safe_load((ROOT / "config/symbol_groups.yaml").read_text(encoding="utf-8"))["groups"]

TF_MIN = {"M1": 1, "M5": 5, "M15": 15, "M30": 30, "H1": 60, "H4": 240, "D1": 1440}
INDICATORS = {"sma", "ema", "wma", "rsi", "atr", "adx", "macd", "stoch", "stc", "bbands", "keltner", "donchian", "supertrend",
              "squeeze", "vwap", "session_range", "prev_day", "price_at", "stdev", "zscore", "roc", "highest", "lowest",
              "sr_levels", "structure", "tod_mean", "shape"}
FUNCTIONS = set(FUNCS)                            # the engine's own list (strategy/expr.py)
DURATION = re.compile(r"^\d+[mhd]$")


def load(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def ids(p):
    return f"{p.parent.name}/{p.name}"


def walk(node):
    """Yield every string inside a nested YAML structure."""
    if isinstance(node, str):
        yield node
    elif isinstance(node, dict):
        for v in node.values():
            yield from walk(v)
    elif isinstance(node, list):
        for v in node:
            yield from walk(v)


def resolve(value, params):
    """Return all concrete values a `$param` can take (current value + tune choices)."""
    if isinstance(value, str) and value.startswith("$"):
        return [params[value[1:]]]
    return [value]


def test_library_not_empty():
    assert len(FILES) >= 3                       # the live library (failed families sit in archive/)


@pytest.mark.parametrize("path", FILES, ids=ids)
def test_identity_and_required_sections(path):
    s = load(path)
    assert s.get("tsf") in VERSIONS                  # "1.0" or "1.1" (docs/STRATEGY_FORMAT.md)
    for key in ("meta", "market", "session", "indicators", "open", "close"):
        assert key in s, f"missing section `{key}`"
    assert s["meta"]["id"] == path.parent.name, "meta.id must equal the folder name"
    assert f"v{s['meta']['version']}.tsf.yaml" == path.name, "meta.version must match the file name"
    assert s["close"].get("stop_loss"), "E_NO_SL: close.stop_loss is required"


@pytest.mark.parametrize("path", FILES, ids=ids)
def test_scope_and_description(path):
    s = load(path)
    meta, symbols = s["meta"], s["market"]["symbols"]
    scope = meta.get("scope") or pytest.fail("E_SCOPE: meta.scope missing")
    first = meta["description"].strip().splitlines()[0]
    if scope["type"] == "general":
        assert first.startswith("[GENERAL] Works on: " + ", ".join(symbols)), f"E_SCOPE: {first!r}"
    else:
        assert scope["type"] == "adjusted"
        base = scope["base"].split("@")[0]
        tag = meta["id"][len(base) + 1:]
        allowed = scope["adjusted_for"]["symbols"]
        assert first.startswith("[ADJUSTED:") and f"Based on {scope['base']}" in first, f"E_SCOPE: {first!r}"
        assert meta["id"].startswith(base + "_"), "E_SCOPE_SYMBOLS: id must be <base>_<tag>"
        assert tag in GROUPS or tag.upper() in symbols, f"E_SCOPE_SYMBOLS: unknown tag {tag!r}"
        assert set(symbols) <= set(allowed), "E_SCOPE_SYMBOLS: trades symbols outside adjusted_for"
        if tag in GROUPS:
            assert set(allowed) <= set(GROUPS[tag]["symbols"])


@pytest.mark.parametrize("path", FILES, ids=ids)
def test_timeframes(path):
    m = load(path)["market"]
    tfs = m.get("timeframes") or [m["timeframe"]]
    assert tfs and all(tf in TF_MIN for tf in tfs), f"unknown timeframe in {tfs}"
    assert len(set(tfs)) == len(tfs)
    smallest_ctx_allowed = max(TF_MIN[tf] for tf in tfs)
    for name, ind in load(path)["indicators"].items():
        if "tf" in ind:
            assert ind["tf"] in m.get("context_timeframes", []), f"{name}: tf {ind['tf']} not in context_timeframes"
            assert TF_MIN[ind["tf"]] >= smallest_ctx_allowed, f"E_TF_ORDER: {name} on {ind['tf']} is below a trading timeframe"


@pytest.mark.parametrize("path", FILES, ids=ids)
def test_params_and_tuning(path):
    s = load(path)
    params = s.get("params", {})
    text = path.read_text(encoding="utf-8")
    missing = set(re.findall(r"\$([A-Za-z_]\w*)", text)) - set(params)   # "$32" in a description is money
    assert not missing, f"undefined params: {missing}"
    for name, space in s.get("evolution", {}).get("tune", {}).items():
        assert name in params, f"E_TUNE_NOT_PARAM: {name}"
        v = params[name]
        if "choices" in space:
            assert v in space["choices"], f"{name}={v} not in its choices"
        elif set(space) <= {"role"}:
            assert isinstance(v, (int, float)) and v > 0, f"{name}: {{role}} alone needs a positive number"
        else:
            assert space["min"] <= v <= space["max"], f"{name}={v} outside [{space['min']}, {space['max']}]"


@pytest.mark.parametrize("path", FILES, ids=ids)
def test_durations_and_holding(path):
    s = load(path)
    params, sess, close = s.get("params", {}), s["session"], s["close"]
    for key, holder in (("time_exit", close), ("max_hold", sess)):
        if holder.get(key) is not None:
            for v in resolve(holder[key], params):
                assert DURATION.match(str(v)), f"{key}={v!r} must be a duration like '3h'"
    for space_name, space in s.get("evolution", {}).get("tune", {}).items():
        if space_name == "time_exit":
            assert all(DURATION.match(c) for c in space["choices"])
    flatten = sess.get("flatten") or {}
    assert flatten.get("at") or flatten.get("before_weekend") or sess.get("max_hold") or sess.get("max_hold_bars"), \
        "E_HOLD_FOREVER: needs flatten.at, before_weekend or max_hold"


@pytest.mark.parametrize("path", FILES, ids=ids)
def test_times_fall_on_bar_closes(path):
    """E_TF_TIME: anchors must be bar-close times on every trading timeframe."""
    s = load(path)
    params = s.get("params", {})
    tfs = s["market"].get("timeframes") or [s["market"]["timeframe"]]
    times = []
    for ind in s["indicators"].values():
        for k in ("start", "end", "time", "anchor", "rollover"):
            if k in ind:
                times += resolve(ind[k], params)
    for expr in walk({k: v for k, v in s.items() if k in ("filters", "open", "close")}):
        for arg in re.findall(r"time_is\(([^)]*)\)", expr):
            arg = arg.strip().strip("\"'")
            times += resolve(arg, params)
            if arg.startswith("$"):
                times += s.get("evolution", {}).get("tune", {}).get(arg[1:], {}).get("choices", [])
    for t in times:
        hh, mm = map(int, str(t).split(":"))
        for tf in tfs:
            if TF_MIN[tf] <= 60:
                assert (hh * 60 + mm) % TF_MIN[tf] == 0, f"E_TF_TIME: {t} is not a {tf} bar close"


@pytest.mark.parametrize("path", FILES, ids=ids)
def test_expressions_use_known_functions(path):
    s = load(path)
    for name, ind in s["indicators"].items():
        fn = ind["fn"]
        assert fn in INDICATORS or fn.startswith("py."), f"unknown indicator fn {fn!r} in {name}"
    exprs = list(walk({k: v for k, v in s.items() if k in ("filters", "open", "close", "learn")}))
    exprs += [f["when"] for f in s.get("evolution", {}).get("optional_filters", [])]
    for e in exprs:
        assert e.count("(") == e.count(")"), f"unbalanced parentheses: {e!r}"
        for fn in re.findall(r"([a-z_][a-z0-9_.]*)\s*\(", e):
            if fn in ("and", "or", "not"):                # the boolean operators are not calls
                continue
            assert fn in FUNCTIONS or fn.startswith("py."), f"E_EXPR: unknown function {fn!r} in {e!r}"


@pytest.mark.parametrize("path", FILES, ids=ids)
def test_symbols_mapped_and_overrides_valid(path):
    s = load(path)
    symbols = s["market"]["symbols"]
    tfs = s["market"].get("timeframes") or [s["market"]["timeframe"]]
    for profile, cfg in BROKERS.items():
        unmapped = [x for x in symbols if x not in cfg["symbols"] and x not in cfg.get("unavailable", {})]
        assert not unmapped, f"E_SYMBOL_MAP ({profile}): {unmapped}"
    for key in s.get("overrides", {}):
        sym, _, tf = str(key).partition("@")
        assert not sym or sym in symbols, f"override for symbol {sym!r} not traded"
        assert not tf or tf in tfs, f"override for timeframe {tf!r} not traded"


def test_magic_numbers_unique():
    seen = {}
    for p in FILES:
        m = load(p)["meta"]
        key = f"{m['id']}@v{m['version']}"
        magic = zlib.crc32(key.encode()) & 0x7FFFFFFF
        assert magic not in seen, f"magic collision: {key} vs {seen[magic]}"
        seen[magic] = key


def test_a_hand_made_version_has_one_change_on_its_parents_markets(tmp_path):
    """INVENTOR.md (owner, 2026-10-07): two ideas are two versions; new markets are a new family."""
    from tradelab.strategy.validate import validate_file
    parent = yaml.safe_load((ROOT / "strategies" / "index_orb" / "v1.tsf.yaml").read_text(encoding="utf-8"))

    def version(changes, symbols=None):
        doc = yaml.safe_load(yaml.safe_dump(parent))
        doc["meta"]["version"] = 9
        doc["meta"]["lineage"] = {"parent": "index_orb@v1", "origin": "lab", "changes": changes}
        if symbols:
            doc["market"]["symbols"] = symbols
        p = tmp_path / "strategies" / "index_orb" / "v9.tsf.yaml"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
        return {i.code for i in validate_file(p, root=ROOT).issues}
    mirror = [{"path": "open.long.trigger", "from": "a", "to": "b"}, {"path": "open.short.trigger", "from": "c", "to": "d"}]
    assert not {"W_ONE_CHANGE", "W_SAME_MARKETS"} & version(mirror)               # a rule and its mirror: one change
    two = [{"path": "filters.x", "from": "none", "to": "y"}, {"path": "close.stop_loss", "from": 1, "to": 2}]
    assert "W_ONE_CHANGE" in version(two)
    assert "W_SAME_MARKETS" in version(mirror[:1], symbols=["NAS100", "US500"])

def test_a_stop_entry_without_its_price_is_refused(tmp_path):
    # 2026-10-11: a harvested draft wrote `level:` for a stop entry's price; it validated, then broke every backtest
    from tradelab.strategy.validate import validate_file
    src = next(p for p in (ROOT / "strategies" / "eighty_twenty_bar" / "v1.tsf.yaml",     # archived by the Lab
                         ROOT / "strategies" / "archive" / "eighty_twenty_bar" / "v1.tsf.yaml") if p.exists())
    doc = load(src)
    doc["open"]["long"]["order"] = {"type": "stop", "level": "pd.low"}
    d = tmp_path / "eighty_twenty_bar"
    d.mkdir()
    (d / "v1.tsf.yaml").write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
    rep = validate_file(d / "v1.tsf.yaml", root=ROOT)
    assert not rep.ok and any("a stop order needs price:" in i.message for i in rep.errors)
