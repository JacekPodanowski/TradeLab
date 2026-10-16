# FAMILY ema200_adx_gold_cross | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD, NAS100. Long only on H1 with bar-close execution and one position at a time. A trade is blocked unless close[1] > EMA200[1] and ADX(14) >= adx_min. The first true trigger wins: MACD line crosses above its signal; or Stochastic %K crosses above %D while %K[1] < k_max; or E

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
|ema200_adx_gold_cross@v1|XAUUSD@H1|3Y|355|+0.28|+0.09..+0.46|1.4|FAV|
|ema200_adx_gold_cross@v1|XAUUSD@H1|5Y|583|+0.18|+0.04..+0.32|1.2|FAV|
|ema200_adx_gold_cross@v1|XAUUSD@H1|1Y|125|+0.14|-0.17..+0.45|1.2|OPEN|
|ema200_adx_gold_cross@v1|XAUUSD@H1|10Y|1147|+0.03|-0.06..+0.13|1.0|OPEN|
|ema200_adx_gold_cross@v1|NAS100@H1|3Y|427|+0.01|-0.15..+0.17|1.0|OPEN|
|ema200_adx_gold_cross@v1|NAS100@H1|5Y|676|-0.06|-0.18..+0.06|0.9|OPEN|
|ema200_adx_gold_cross@v1|NAS100@H1|1Y|137|-0.09|-0.35..+0.16|0.9|OPEN|
|ema200_adx_gold_cross@v1|NAS100@H1|10Y|1368|-0.14|-0.22..-0.06|0.8|AVOID|
