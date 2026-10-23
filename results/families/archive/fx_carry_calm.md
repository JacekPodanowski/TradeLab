# FAMILY fx_carry_calm | GENERAL | versions 1/10
[GENERAL] Works on: USDJPY, EURJPY, GBPJPY, USDCHF H4 (D1 context). Long only: buy the higher-yielding currency against the funding one (yen, franc) on an H4 close crossing above the daily SMA 50 while daily volatility is calm (ATR 20 under 0.9 x ATR 100 on D1); out on a close back under the SMA 50 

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
|fx_carry_calm@v1|EURJPY@H4|1Y|6|+0.85|-0.43..+2.13|9.6|n<100|
|fx_carry_calm@v1|EURJPY@H4|3Y|18|+0.40|-0.04..+0.84|4.8|n<100|
|fx_carry_calm@v1|EURJPY@H4|5Y|22|+0.25|-0.13..+0.63|2.5|n<100|
|fx_carry_calm@v1|EURJPY@H4|10Y|57|+0.12|-0.07..+0.32|1.8|n<100|
|fx_carry_calm@v1|USDJPY@H4|1Y|13|+0.05|-0.26..+0.37|1.5|n<100|
|fx_carry_calm@v1|GBPJPY@H4|10Y|39|+0.03|-0.20..+0.27|1.2|n<100|
|fx_carry_calm@v1|USDJPY@H4|3Y|16|+0.03|-0.22..+0.28|1.3|n<100|
|fx_carry_calm@v1|USDJPY@H4|5Y|18|0.00|-0.22..+0.23|1.0|n<100|
|fx_carry_calm@v1|USDJPY@H4|10Y|61|-0.03|-0.19..+0.13|0.8|n<100|
|fx_carry_calm@v1|GBPJPY@H4|3Y|13|-0.06|-0.14..+0.02|0.4|n<100|
|fx_carry_calm@v1|USDCHF@H4|10Y|68|-0.07|-0.21..+0.07|0.6|n<100|
|fx_carry_calm@v1|GBPJPY@H4|1Y|4|-0.08|-0.35..+0.20|0.4|n<100|
|fx_carry_calm@v1|GBPJPY@H4|5Y|19|-0.13|-0.20..-0.06|0.2|n<100|
|fx_carry_calm@v1|USDCHF@H4|3Y|37|-0.14|-0.24..-0.04|0.3|n<100|
|fx_carry_calm@v1|USDCHF@H4|5Y|37|-0.14|-0.24..-0.04|0.3|n<100|
|fx_carry_calm@v1|USDCHF@H4|1Y|13|-0.18|-0.24..-0.13|0.0|n<100|
