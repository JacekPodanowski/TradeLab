# BACKFILL  2026-10-09 18:16 UTC
cells 264: done 92, empty 6, held 82, stale 84
engine: ready
read: `n<100` = too few trades to conclude anything; (mean R/trade ±90% interval): an edge shows only when the interval stays above 0; ! = data warning (below); 5Y/10Y run first where 3Y is promising or 1Y or 3Y is positive, the other tracks last in the Lab's free time (held = waiting for 3Y, or for its symbol's history to finish downloading); stale = done under an older cost model, running again under costs v3

| strategy | 1Y | 3Y | 5Y | 10Y |
|---|---|---|---|---|
| ema200_adx_gold_cross@v1 | 0/2 stale | 0/2 stale | 0/2 held | 0/2 held |
| fx_ema_cross_daily_trend@v1 | +0.6R 106tr (+0.01R/tr ±0.26) | +13.0R 319tr (+0.04R/tr ±0.14) | +20.3R 446tr (+0.05R/tr ±0.11) | -18.6R 981tr (-0.02R/tr ±0.07) |
| ger40_orb@v1 | +30.4R 164tr (+0.19R/tr ±0.32) | +15.9R 472tr (+0.03R/tr ±0.17) | -16.4R 785tr (-0.02R/tr ±0.13) | -34.1R 1522tr (-0.02R/tr ±0.09) |
| ichimoku_kijun_cross@v1 | 0/1 stale | 0/1 stale | 0/1 held | 0/1 held |
| ichimoku_tk_cloud@v1 | 0/9 stale | 0/9 stale | 0/9 held | 0/9 held |
| index_orb@v1 | 0/1 stale | 0/1 stale | 0/1 held | 0/1 held |
| index_orb@v2 | +19.8R 170tr (+0.12R/tr ±0.25) | +65.9R 508tr (+0.13R/tr ±0.16) | +132.2R 860tr (+0.15R/tr ±0.12) | +259.9R 1676tr (+0.16R/tr ±0.09) |
| nas100_midday_long@v1 | 0/2 stale | 0/2 stale | 0/2 held | 0/2 held |
| nas100_orb30_break@v1 | +8.9R 228tr (+0.04R/tr ±0.14) | +35.3R 694tr (+0.05R/tr ±0.08) | +71.5R 1155tr (+0.06R/tr ±0.06) | -62.4R 2276tr (-0.03R/tr ±0.04) |
| opening_range_breakout@v1 | 0/2 stale | 0/2 stale | 0/2 held | 0/2 held |
| opex_week_long@v1 | 0/3 empty | 0/3 empty | 0/3 held | 0/3 held |
| orb_dynamic_range@v1 | 0/2 stale | 0/2 stale | 0/2 held | 0/2 held |
| supertrend_ema200_trend@v1 | +26.8R 223tr (+0.12R/tr ±0.12) | +59.2R 639tr (+0.09R/tr ±0.07) | +40.2R 1004tr (+0.04R/tr ±0.05) | +84.3R 1754tr (+0.05R/tr ±0.05) ! |
| supertrend_ema200_trend@v2 | +29.1R 169tr (+0.17R/tr ±0.15) | +52.7R 471tr (+0.11R/tr ±0.08) | +61.2R 755tr (+0.08R/tr ±0.07) | +125.7R 1312tr (+0.10R/tr ±0.06) ! |
| supertrend_ema200_trend@v3 | +23.9R 108tr (+0.22R/tr ±0.26) | +35.0R 313tr (+0.11R/tr ±0.14) | 0/4 stale | 0/4 stale ! |
| tsmom_12m@v1 | +12.7R 66tr (+0.19R/tr ±0.18) n<100 | +13.1R 207tr (+0.06R/tr ±0.11) | +27.2R 348tr (+0.08R/tr ±0.08) | -7.9R 677tr (-0.01R/tr ±0.06) ! |
| tsmom_12m@v2 | 0/13 stale | 0/13 stale | 0/13 held | 0/13 held ! |
| w52wh_long@v1 | 0/3 stale | 0/3 stale | 0/3 held | 0/3 held |
| xagusd_h1_ema_cross@v1 | 0/1 stale | 0/1 stale | 0/1 held | 0/1 held |
| xauusd_asia_drift@v1 | +26.5R 256tr (+0.10R/tr ±0.13) | +34.1R 771tr (+0.04R/tr ±0.07) | +6.6R 1286tr (+0.01R/tr ±0.05) | -105.8R 2576tr (-0.04R/tr ±0.04) |
| xauusd_h4_breakout_ema@v1 | 0/1 stale | 0/1 stale | 0/1 held | 0/1 held |
| xauusd_h4_donchian@v1 | 0/1 stale | 0/1 stale | 0/1 held | 0/1 held |

## Costs: the old cost model next to v3
Per period: the cells measured under an older cost model (`costs_v` in brackets): their pooled mean R per trade and trades then, and the same cells under costs v3 (`k/m` = redone of them; 5Y/10Y cells the new 3Y result finds not promising run again last, in the Lab's free time).

| strategy | 1Y | 3Y | 5Y | 10Y |
|---|---|---|---|---|
| ema200_adx_gold_cross@v1 | v2 +0.025R/tr n=262 → n=0 0/2 | v2 +0.138R/tr n=782 → n=0 0/2 | v2 +0.057R/tr n=1259 → n=0 0/2 | v2 -0.050R/tr n=2515 → n=0 0/2 |
| fx_ema_cross_daily_trend@v1 | v2 -0.002R/tr n=106 → +0.006R/tr n=106 2/2 | v2 +0.037R/tr n=319 → +0.041R/tr n=319 2/2 | v2 +0.041R/tr n=446 → +0.045R/tr n=446 2/2 | v2 -0.023R/tr n=981 → -0.019R/tr n=981 2/2 |
| ger40_orb@v1 | v2 +0.187R/tr n=164 → +0.186R/tr n=164 1/1 | v2 +0.035R/tr n=472 → +0.034R/tr n=472 1/1 | v2 -0.019R/tr n=785 → -0.021R/tr n=785 1/1 | v2 -0.020R/tr n=1522 → -0.022R/tr n=1522 1/1 |
| ichimoku_kijun_cross@v1 | v2 -0.019R/tr n=134 → n=0 0/1 | v2 +0.035R/tr n=405 → n=0 0/1 | v2 +0.051R/tr n=677 → n=0 0/1 | v2 -0.010R/tr n=1374 → n=0 0/1 |
| ichimoku_tk_cloud@v1 | v2 +0.184R/tr n=473 → n=0 0/9 | v2 +0.178R/tr n=1451 → n=0 0/9 | v2 +0.068R/tr n=2165 → n=0 0/9 | v2 -0.002R/tr n=4503 → n=0 0/9 |
| index_orb@v1 | v1 +0.064R/tr n=169 → n=0 0/1 | v1 +0.118R/tr n=512 → n=0 0/1 | v1 +0.144R/tr n=871 → n=0 0/1 | v1 +0.157R/tr n=1681 → n=0 0/1 |
| index_orb@v2 | v2 +0.117R/tr n=170 → +0.117R/tr n=170 1/1 | v2 +0.130R/tr n=508 → +0.130R/tr n=508 1/1 | v2 +0.154R/tr n=860 → +0.154R/tr n=860 1/1 | v2 +0.155R/tr n=1676 → +0.155R/tr n=1676 1/1 |
| nas100_midday_long@v1 | v2 +0.010R/tr n=514 → n=0 0/2 | v2 +0.034R/tr n=1541 → n=0 0/2 | v2 +0.018R/tr n=2574 → n=0 0/2 | v2 -0.004R/tr n=5144 → n=0 0/2 |
| nas100_orb30_break@v1 | v2 +0.039R/tr n=228 → +0.039R/tr n=228 1/1 | v2 +0.051R/tr n=694 → +0.051R/tr n=694 1/1 | v2 +0.062R/tr n=1155 → +0.062R/tr n=1155 1/1 | v2 -0.027R/tr n=2276 → -0.027R/tr n=2276 1/1 |
| opening_range_breakout@v1 | v2 -0.005R/tr n=1526 → n=0 0/2 | v2 +0.022R/tr n=4594 → n=0 0/2 | v2 +0.071R/tr n=7651 → n=0 0/2 | v2 -0.046R/tr n=15279 → n=0 0/2 |
| orb_dynamic_range@v1 | v2 +0.026R/tr n=510 → n=0 0/2 | v2 +0.043R/tr n=1525 → n=0 0/2 | v2 +0.052R/tr n=2543 → n=0 0/2 | v2 -0.040R/tr n=5047 → n=0 0/2 |
| supertrend_ema200_trend@v1 | v2 +0.118R/tr n=223 → +0.120R/tr n=223 4/4 | v2 +0.089R/tr n=639 → +0.093R/tr n=639 4/4 | v2 +0.036R/tr n=1004 → +0.040R/tr n=1004 4/4 | v2 +0.040R/tr n=1754 → +0.048R/tr n=1754 4/4 |
| supertrend_ema200_trend@v2 | v2 +0.170R/tr n=169 → +0.172R/tr n=169 4/4 | v2 +0.108R/tr n=471 → +0.112R/tr n=471 4/4 | v2 +0.077R/tr n=755 → +0.081R/tr n=755 4/4 | v2 +0.087R/tr n=1312 → +0.096R/tr n=1312 4/4 |
| supertrend_ema200_trend@v3 | v2 +0.220R/tr n=108 → +0.222R/tr n=108 4/4 | v2 +0.109R/tr n=313 → +0.112R/tr n=313 4/4 | v2 +0.092R/tr n=493 → n=0 0/4 | v2 +0.067R/tr n=882 → n=0 0/4 |
| tsmom_12m@v1 | v2 +0.194R/tr n=66 → +0.192R/tr n=66 7/7 | v2 +0.065R/tr n=207 → +0.063R/tr n=207 7/7 | v2 +0.080R/tr n=348 → +0.078R/tr n=348 7/7 | v2 -0.005R/tr n=665 → -0.012R/tr n=677 7/7 |
| tsmom_12m@v2 | v2 +0.174R/tr n=144 → n=0 0/13 | v2 +0.053R/tr n=447 → n=0 0/13 | v2 +0.018R/tr n=753 → n=0 0/13 | v2 -0.031R/tr n=1274 → n=0 0/13 |
| w52wh_long@v1 | v2 +0.087R/tr n=45 → n=0 0/3 | v2 +0.102R/tr n=85 → n=0 0/3 | v2 +0.131R/tr n=105 → n=0 0/3 | v2 +0.085R/tr n=227 → n=0 0/3 |
| xagusd_h1_ema_cross@v1 | v2 +0.236R/tr n=14 → n=0 0/1 | v2 +0.236R/tr n=14 → n=0 0/1 | v2 +0.236R/tr n=14 → n=0 0/1 | v2 +0.208R/tr n=16 → n=0 0/1 |
| xauusd_asia_drift@v1 | v2 +0.099R/tr n=256 → +0.104R/tr n=256 1/1 | v2 +0.033R/tr n=771 → +0.044R/tr n=771 1/1 | v2 -0.008R/tr n=1286 → +0.005R/tr n=1286 1/1 | v2 -0.058R/tr n=2576 → -0.041R/tr n=2576 1/1 |
| xauusd_h4_breakout_ema@v1 | v2 +0.553R/tr n=43 → n=0 0/1 | v2 +0.380R/tr n=114 → n=0 0/1 | v2 +0.271R/tr n=168 → n=0 0/1 | v2 +0.100R/tr n=325 → n=0 0/1 |
| xauusd_h4_donchian@v1 | v2 +0.694R/tr n=39 → n=0 0/1 | v2 +0.507R/tr n=103 → n=0 0/1 | v2 +0.317R/tr n=156 → n=0 0/1 | v2 +0.139R/tr n=291 → n=0 0/1 |

5Y/10Y re-gated on the new 3Y result: 3 newly last in the queue (they ran under the old costs), 0 newly promising (they never ran), 1 still held
Newly last in the queue:
- supertrend_ema200_trend@v3|BTCUSD|H1: 3Y -0.153R/tr n=102 → -0.150R/tr n=102
- tsmom_12m@v1|BTCUSD|H4: 3Y n=0 → n=0
- tsmom_12m@v1|EURUSD|H4: 3Y -0.227R/tr n=35 → -0.228R/tr n=35

Data warnings (months without bars or thin ones):
- supertrend_ema200_trend@v1|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v2|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v2|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v3|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v3|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- tsmom_12m@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- tsmom_12m@v1|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- tsmom_12m@v2|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- tsmom_12m@v2|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- tsmom_12m@v2|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
