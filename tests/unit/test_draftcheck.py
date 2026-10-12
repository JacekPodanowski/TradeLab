"""The free agents' own draft check (research/draftcheck.py, T-65): our validator in their container, no repo."""
from pathlib import Path

import yaml

from tradelab.research import draftcheck as D

ROOT = Path(__file__).resolve().parents[2]
STRATEGY = (ROOT / "research" / "brief" / "strategy_example.tsf.yaml").read_text(encoding="utf-8")
FORMATION = (ROOT / "research" / "brief" / "formation_example.yaml").read_text(encoding="utf-8")
COSTS = ("# Our costs\n\n| symbol | spread | commission | slippage | swap |\n|---|---|---|---|---|\n"
         "| XAUUSD | 0.1 | 0 | 0.05 | 0 / 0 |\n| NAS100 | 1 | 0 | 0.5 | 0 / 0 |\n| EURUSD | 0.00001 | 0 | 0 | 0 / 0 |\n"
         "| BTCUSD | 10 | 0 | 5 | 0 / 0 |\n| XTIUSD | 0.03 | 0 | 0.01 | 0 / 0 |\n")


def _work(tmp_path):
    (tmp_path / "brief").mkdir()
    (tmp_path / "brief" / "costs.md").write_text(COSTS, encoding="utf-8")
    return tmp_path


def _file(work, rel, text):
    p = work / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def test_the_symbols_come_from_the_cost_table(tmp_path):
    assert D.symbols(_work(tmp_path)) == ["XAUUSD", "NAS100", "EURUSD", "BTCUSD", "XTIUSD"]


def test_valid_drafts_pass_and_errors_are_named(tmp_path):
    work = _work(tmp_path)
    assert D.check(_file(work, "strategies/donchian_trend/v1.tsf.yaml", STRATEGY), work) == ([], [])
    assert D.check(_file(work, "formations/inside_bar_breakout.yaml", FORMATION), work)[0] == []
    d = yaml.safe_load(STRATEGY)
    d["market"]["symbols"] = ["SPX500"]
    d["python"] = "x = 1\n"
    errs, _ = D.check(_file(work, "strategies/bad/v1.tsf.yaml", yaml.safe_dump(d)), work)
    assert any("python: block" in e for e in errs) and any("E_SYMBOL_MAP" in e for e in errs)
    f = yaml.safe_load(FORMATION)
    del f["claim"]["move_atr"]
    assert D.check(_file(work, "formations/f.yaml", yaml.safe_dump(f)), work)[0] == ["claim.move_atr must be a number"]


def test_a_stop_at_a_constant_price_is_an_error(tmp_path):
    """`stop_loss: {price: 350}` is a fixed price level, not a distance: refused, not a warning (W_PRICE_CONSTANT)."""
    work = _work(tmp_path)
    d = yaml.safe_load(STRATEGY)
    d["close"]["stop_loss"] = {"price": 350}
    errs, warns = D.check(_file(work, "strategies/lvl/v1.tsf.yaml", yaml.safe_dump(d)), work)
    assert any("W_PRICE_CONSTANT" in e for e in errs) and not any("W_PRICE_CONSTANT" in w for w in warns)


def test_main_prints_ok_or_fix_and_sets_the_exit_code(tmp_path, monkeypatch, capsys):
    work = _work(tmp_path)
    good = _file(work, "strategies/donchian_trend/v1.tsf.yaml", STRATEGY)
    bad = _file(work, "strategies/x/v1.tsf.yaml", "- not a mapping\n")
    monkeypatch.chdir(work)
    assert D.main([str(good)]) == 0 and "OK" in capsys.readouterr().out
    assert D.main([str(good), str(bad)]) == 1 and "FIX" in capsys.readouterr().out
