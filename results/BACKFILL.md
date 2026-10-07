# BACKFILL  2026-10-07 13:12 UTC
cells 264: done 236, held 28
engine: ready
read: `n<100` = too few trades to conclude anything; (mean R/trade ±90% interval): an edge shows only when the interval stays above 0; ! = data warning (below); 5Y/10Y run first where 3Y is promising or 1Y or 3Y is positive, the other tracks last in the Lab's free time (held = waiting for 3Y, or for its symbol's history to finish downloading); stale = done under an older cost model, running again under costs v2

| strategy | 1Y | 3Y | 5Y | 10Y |
|---|---|---|---|---|
| d1_breakout_55_h4@v1 | 11/13 held | 11/13 held | 11/13 held | 11/13 held ! |
| fx_ema_cross_daily_trend@v1 | -0.2R 106tr (-0.00R/tr ±0.26) | +11.7R 319tr (+0.04R/tr ±0.14) | +18.4R 446tr (+0.04R/tr ±0.11) | -22.6R 981tr (-0.02R/tr ±0.07) |
| ger40_orb@v1 | +30.7R 164tr (+0.19R/tr ±0.32) | +16.7R 472tr (+0.04R/tr ±0.17) | -14.9R 785tr (-0.02R/tr ±0.13) | -30.9R 1522tr (-0.02R/tr ±0.09) |
| index_orb@v1 | +17.8R 172tr (+0.10R/tr ±0.24) | +60.9R 514tr (+0.12R/tr ±0.16) | +125.2R 868tr (+0.14R/tr ±0.12) | +252.5R 1687tr (+0.15R/tr ±0.09) |
| index_orb@v2 | +19.8R 170tr (+0.12R/tr ±0.25) | +65.9R 508tr (+0.13R/tr ±0.16) | +132.2R 860tr (+0.15R/tr ±0.12) | +260.6R 1676tr (+0.16R/tr ±0.09) |
| nas100_orb30_break@v1 | +8.9R 228tr (+0.04R/tr ±0.14) | +35.3R 694tr (+0.05R/tr ±0.08) | +71.5R 1155tr (+0.06R/tr ±0.06) | -62.0R 2276tr (-0.03R/tr ±0.04) |
| supertrend_ema200_trend@v1 | +26.3R 223tr (+0.12R/tr ±0.12) | +56.7R 639tr (+0.09R/tr ±0.07) | +36.0R 1004tr (+0.04R/tr ±0.05) | +69.6R 1754tr (+0.04R/tr ±0.05) ! |
| supertrend_ema200_trend@v2 | +28.7R 169tr (+0.17R/tr ±0.15) | +51.0R 471tr (+0.11R/tr ±0.08) | +57.9R 755tr (+0.08R/tr ±0.07) | +114.7R 1312tr (+0.09R/tr ±0.06) ! |
| supertrend_ema200_trend@v3 | +23.7R 108tr (+0.22R/tr ±0.26) | +34.1R 313tr (+0.11R/tr ±0.14) | +45.2R 493tr (+0.09R/tr ±0.12) | +59.0R 882tr (+0.07R/tr ±0.09) ! |
| supertrend_h1_siblings@v1 | 1/2 held | 1/2 held | 1/2 held | 1/2 held |
| supertrend_h4_diversified@v1 | 9/11 held | 9/11 held | 9/11 held | 9/11 held ! |
| tsmom_12m@v1 | +12.8R 66tr (+0.19R/tr ±0.18) n<100 | +13.5R 207tr (+0.06R/tr ±0.11) | +27.9R 348tr (+0.08R/tr ±0.08) | -3.1R 665tr (-0.00R/tr ±0.06) ! |
| tsmom_12m@v2 | 11/13 held | 11/13 held | 11/13 held | 11/13 held ! |
| us500_orb@v1 | -17.9R 151tr (-0.12R/tr ±0.23) | -50.1R 469tr (-0.11R/tr ±0.15) | -25.0R 784tr (-0.03R/tr ±0.13) | -114.5R 1504tr (-0.08R/tr ±0.09) |
| xauusd_asia_drift@v1 | +25.2R 256tr (+0.10R/tr ±0.13) | +25.3R 771tr (+0.03R/tr ±0.07) | -10.1R 1286tr (-0.01R/tr ±0.05) | -148.2R 2576tr (-0.06R/tr ±0.04) |

## Costs: the old cost model next to v2
Per period: the cells measured under an older cost model (`costs_v` in brackets): their pooled mean R per trade and trades then, and the same cells under costs v2 (`k/m` = redone of them; 5Y/10Y cells the new 3Y result finds not promising run again last, in the Lab's free time).

| strategy | 1Y | 3Y | 5Y | 10Y |
|---|---|---|---|---|
| index_orb@v1 | v1 +0.064R/tr n=169 → +0.104R/tr n=172 1/1 | v1 +0.118R/tr n=512 → +0.118R/tr n=514 1/1 | v1 +0.144R/tr n=871 → +0.144R/tr n=868 1/1 | v1 +0.157R/tr n=1681 → +0.150R/tr n=1687 1/1 |

5Y/10Y re-gated on the new 3Y result: 0 newly last in the queue (they ran under the old costs), 0 newly promising (they never ran), 0 still held

Data warnings (months without bars or thin ones):
- d1_breakout_55_h4@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- d1_breakout_55_h4@v1|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- supertrend_ema200_trend@v1|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v2|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v2|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v3|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v3|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_h4_diversified@v1|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- tsmom_12m@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- tsmom_12m@v1|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- tsmom_12m@v2|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- tsmom_12m@v2|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
