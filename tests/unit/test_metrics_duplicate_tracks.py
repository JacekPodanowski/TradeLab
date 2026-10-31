"""backtest_versions counts the same trade on two tracks once (RULES_LOG open question 6)."""
from tradelab.analyzer.metrics import backtest_versions


def _cell(tf, symbol="USDJPY", opens=("2024-01-02T09:55", "2024-01-03T09:55")):
    log = [[o, o[:10] + "T10:20", "short", 0.5 if i else -1.0, "tp"] for i, o in enumerate(opens)]
    return {"variant": "f@v1", "family": "f", "version": "v1", "symbol": symbol, "tf": tf, "period": "10Y",
            "trades": len(log), "trade_log": log, "trade_fields": ["open", "exit", "side", "r", "exit_reason"]}


def test_same_trades_on_m1_and_m5_count_once():
    row = backtest_versions([_cell("M1"), _cell("M5")])[0]
    assert row["n"] == 2 and row["tracks"] == 2


def test_other_symbol_same_time_is_a_different_trade():
    row = backtest_versions([_cell("M1"), _cell("M5", symbol="EURJPY")])[0]
    assert row["n"] == 4
