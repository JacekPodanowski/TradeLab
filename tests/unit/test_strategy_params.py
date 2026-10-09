"""TSF 1.2 (T-66): each param's role, default stop/target ranges, `fixed`, constraints, and the evolver using them."""
from pathlib import Path

import pytest
import yaml

from tradelab.evolver import variants as V
from tradelab.strategy import params as P
from tradelab.strategy.validate import validate_file

ROOT = Path(__file__).resolve().parents[2]
EXAMPLE = ROOT / "research" / "brief" / "strategy_example.tsf.yaml"


def doc(**evolution) -> dict:
    d = yaml.safe_load(EXAMPLE.read_text(encoding="utf-8"))
    d["evolution"] = evolution
    return d


def write(tmp_path, d: dict) -> Path:
    p = tmp_path / "strategies" / d["meta"]["id"] / f"v{d['meta']['version']}.tsf.yaml"
    p.parent.mkdir(parents=True)
    p.write_text(yaml.safe_dump(d, sort_keys=False), encoding="utf-8")
    return p


def codes(rep) -> set[str]:
    return {i.code for i in rep.issues}


def test_roles_are_inferred_from_where_a_param_is_used():
    r = P.roles(doc(tune={}))
    assert r == {"channel": "entry", "sl_atr": "stop", "trail_atr": "exit", "adx_min": "filter"}
    d = doc(tune={"channel": {"role": "filter", "choices": [10, 20]}})
    assert P.roles(d)["channel"] == "filter"                       # a declared role wins


def test_overrides_count_as_the_section_they_override():
    d = doc(tune={})
    d["params"]["tp_r"] = 2.0
    d["overrides"] = {"XAUUSD": {"close": {"take_profit": {"r": "$tp_r"}}}}
    assert P.roles(d)["tp_r"] == "target"


@pytest.mark.parametrize("value, rng", [
    (2.0, {"min": 1.0, "max": 3.0, "step": 0.25}),
    (5.0, {"min": 3.0, "max": 7.0, "step": 0.5}),
    (20, {"min": 12, "max": 28, "step": 2}),                       # a whole number keeps whole steps
    (1, {"min": 1, "max": 5, "step": 1}),                          # never <= 0
])
def test_default_ranges_are_round_and_positive(value, rng):
    assert P.default_range(value) == rng
    assert P.default_range(0) is None and P.default_range(True) is None and P.default_range("x") is None


def test_stop_and_target_get_a_default_range_unless_fixed_or_frozen():
    d = doc(tune={"adx_min": {"min": 14, "max": 26, "step": 2}})
    t = P.effective_tune(d)
    assert t["sl_atr"]["min"] == 1.0 and t["sl_atr"]["role"] == "stop" and "trail_atr" not in t   # exit: no default
    assert "sl_atr" not in P.effective_tune(doc(tune={}, fixed=["sl_atr"]))
    frozen = doc()
    del frozen["evolution"]
    assert P.effective_tune(frozen) == {}
    role_only = P.effective_tune(doc(tune={"trail_atr": {"role": "exit"}}))
    assert role_only["trail_atr"]["step"] == 0.5 and role_only["trail_atr"]["role"] == "exit"


def test_constraints():
    assert P.holds("tp_atr > 1.5 * sl_atr", {"tp_atr": 4, "sl_atr": 2})
    assert not P.holds("fast < slow", {"fast": 50, "slow": 20})
    assert P.names("a + b >= -c") == {"a", "b", "c"}
    for bad in ("sl_atr", "__import__('os')", "a > 'x'", "f(a) > 1"):
        with pytest.raises(P.ConstraintError):
            P.holds(bad, {"a": 1, "sl_atr": 1})


def test_the_evolver_searches_default_ranges_and_keeps_constraints():
    d = doc(tune={"trail_atr": {"min": 2.0, "max": 4.0, "step": 0.5}}, constraints=["trail_atr >= sl_atr"])
    d["params"]["trail_atr"] = 2.0
    d["params"]["sl_atr"] = 2.0
    from tradelab.evolver.climb import moves
    moves = {(c["path"], c["to"]) for c in moves(d)}
    assert ("params.sl_atr", 1.75) in moves                          # the stop moves without a declared range
    assert ("params.sl_atr", 2.25) not in moves                      # would break trail_atr >= sl_atr
    assert ("params.trail_atr", 2.5) in moves and ("params.trail_atr", 1.5) not in moves
    assert V.apply(d, [{"path": "params.sl_atr", "from": 2.0, "to": 1.75}])["params"]["sl_atr"] == 1.75
    with pytest.raises(ValueError):
        V.apply(d, [{"path": "params.channel", "from": 20, "to": 30}])   # entry: no default range


def test_the_validator_checks_tsf_12(tmp_path):
    good = doc(tune={"sl_atr": {"role": "stop"}}, fixed=["channel"], constraints=["trail_atr >= sl_atr"])
    assert validate_file(write(tmp_path / "a", good)).ok

    old = dict(good, tsf="1.1")
    assert "E_SCHEMA" in codes(validate_file(write(tmp_path / "b", old)))       # 1.2 keys need tsf: "1.2"

    bad = doc(tune={"sl_atr": {"role": "size"}, "channel": {"min": 10, "max": 30, "step": 5}},
              fixed=["channel", "nope"], constraints=["trail_atr < sl_atr", "x > 1"])
    rep = validate_file(write(tmp_path / "c", bad))
    msgs = " | ".join(str(i) for i in rep.issues)
    assert "role must be one of" in msgs and "both fixed and in tune" in msgs and "nope isn't in params" in msgs
    assert "doesn't hold for the file's own values" in msgs and "x isn't in params" in msgs

    bare = doc(tune={})
    bare["close"]["stop_loss"] = {"atr": 2.0}
    assert "W_STOP_NOT_TUNABLE" in codes(validate_file(write(tmp_path / "d", bare)))


def test_the_table_lists_every_param():
    rows = {r["name"]: r for r in P.table(doc(tune={"adx_min": {"min": 14, "max": 26, "step": 2}}, fixed=["channel"]))}
    assert rows["sl_atr"]["source"] == "default" and rows["sl_atr"]["range"] == "1.0 .. 3.0 step 0.25"
    assert rows["adx_min"]["source"] == "declared" and rows["channel"]["source"] == "fixed"
    assert rows["trail_atr"]["source"] == "-"
    assert "constraints" not in P.format_table(doc(tune={}))
