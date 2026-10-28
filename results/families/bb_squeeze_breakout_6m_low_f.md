# FAMILY bb_squeeze_breakout_6m_low_f | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, ETHUSD, SOLUSD, XRPUSD. From formation bb_squeeze_breakout_6m_low, the Lab's recipe for a real edge whose 1-ATR trade failed (formations/to_strategy.py).

## LINEAGE (live)
-

## TRACKS (live, by E)
-

## EXITS (live)
-

## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)
- (no shadow outcomes yet: the Lab's M1 cache must cover the trades)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|bb_squeeze_breakout_6m_low_f@v1|ETHUSD@H4|3Y|21|+0.25|-0.19..+0.69|1.6|n<100|
|bb_squeeze_breakout_6m_low_f@v1|ETHUSD@H4|1Y|8|+0.25|-0.64..+1.13|1.6|n<100|
|bb_squeeze_breakout_6m_low_f@v1|XRPUSD@H4|1Y|8|+0.22|-0.31..+0.75|2.4|n<100|
|bb_squeeze_breakout_6m_low_f@v1|BTCUSD@H4|3Y|22|+0.20|-0.22..+0.63|1.5|n<100|
|bb_squeeze_breakout_6m_low_f@v1|SOLUSD@H4|3Y|19|+0.15|-0.32..+0.63|1.4|n<100|
|bb_squeeze_breakout_6m_low_f@v1|BTCUSD@H4|10Y|70|+0.15|-0.05..+0.34|1.4|n<100|
|bb_squeeze_breakout_6m_low_f@v1|BTCUSD@H4|5Y|45|+0.11|-0.15..+0.36|1.3|n<100|
|bb_squeeze_breakout_6m_low_f@v1|SOLUSD@H4|1Y|8|+0.10|-0.76..+0.97|1.2|n<100|
|bb_squeeze_breakout_6m_low_f@v1|ETHUSD@H4|5Y|34|+0.07|-0.25..+0.39|1.2|n<100|
|bb_squeeze_breakout_6m_low_f@v1|SOLUSD@H4|10Y|23|+0.05|-0.36..+0.45|1.1|n<100|
|bb_squeeze_breakout_6m_low_f@v1|SOLUSD@H4|5Y|23|+0.05|-0.36..+0.45|1.1|n<100|
|bb_squeeze_breakout_6m_low_f@v1|XRPUSD@H4|5Y|39|-0.02|-0.22..+0.19|0.9|n<100|
|bb_squeeze_breakout_6m_low_f@v1|ETHUSD@H4|10Y|49|-0.09|-0.34..+0.16|0.8|n<100|
|bb_squeeze_breakout_6m_low_f@v1|BTCUSD@H4|1Y|9|-0.10|-0.75..+0.56|0.8|n<100|
|bb_squeeze_breakout_6m_low_f@v1|XRPUSD@H4|10Y|53|-0.18|-0.38..+0.03|0.6|n<100|
|bb_squeeze_breakout_6m_low_f@v1|XRPUSD@H4|3Y|18|-0.20|-0.51..+0.11|0.5|n<100|
