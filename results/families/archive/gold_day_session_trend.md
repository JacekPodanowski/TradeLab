# FAMILY gold_day_session_trend | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Day-session-only trend follower. A daily EMA(100)/EMA(400) regime with a 0.5% dead-band gates intraday entries; on H1, buy a close above the prior 20-bar Donchian high when the regime is up, sell a close below the prior 20-bar low when it is down. Initial stop 2x ATR(14),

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
|gold_day_session_trend@v1|XAUUSD@H1|3Y|182|+0.18|+0.07..+0.28|1.7|FAV|
|gold_day_session_trend@v1|XAUUSD@H1|5Y|379|+0.01|-0.06..+0.08|1.0|OPEN|
|gold_day_session_trend@v1|XAUUSD@H1|10Y|870|-0.03|-0.08..+0.02|0.9|OPEN|
