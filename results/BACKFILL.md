# BACKFILL  2026-10-06 20:57 UTC
cells 168: done 168
engine: ready
read: `n<100` = too few trades to conclude anything; (mean R/trade ±90% interval): an edge shows only when the interval stays above 0; ! = data warning (below); 5Y/10Y run first where 3Y is promising or 1Y or 3Y is positive, the other tracks last in the Lab's free time (held = waiting for 3Y); stale = done under an older cost model, running again under costs v2

| strategy | 1Y | 3Y | 5Y | 10Y |
|---|---|---|---|---|
| double_bottom_measured@v1 | +18.6R 416tr (+0.04R/tr ±0.07) | -25.3R 1200tr (-0.02R/tr ±0.04) | -74.0R 2033tr (-0.04R/tr ±0.03) | -182.3R 3737tr (-0.05R/tr ±0.02) ! |
| fx_ema_cross_daily_trend@v1 | -0.2R 106tr (-0.00R/tr ±0.26) | +11.7R 319tr (+0.04R/tr ±0.14) | +18.4R 446tr (+0.04R/tr ±0.11) | -22.6R 981tr (-0.02R/tr ±0.07) |
| index_orb@v1 | +17.8R 172tr (+0.10R/tr ±0.24) | +60.9R 514tr (+0.12R/tr ±0.16) | +125.2R 868tr (+0.14R/tr ±0.12) | +252.5R 1687tr (+0.15R/tr ±0.09) |
| london_breakout_au@v1 | +6.2R 191tr (+0.03R/tr ±0.14) | +0.8R 566tr (+0.00R/tr ±0.08) | -99.3R 1057tr (-0.09R/tr ±0.06) | -182.2R 2126tr (-0.09R/tr ±0.04) |
| macd_rsi_stoch_daily_breakout@v1 | +5.0R 54tr (+0.09R/tr ±0.31) n<100 | -10.1R 166tr (-0.06R/tr ±0.13) | -11.3R 276tr (-0.04R/tr ±0.09) | -5.1R 481tr (-0.01R/tr ±0.07) ! |
| nas100_orb30_break@v1 | +8.9R 228tr (+0.04R/tr ±0.14) | +35.3R 694tr (+0.05R/tr ±0.08) | +71.5R 1155tr (+0.06R/tr ±0.06) | -62.0R 2276tr (-0.03R/tr ±0.04) |
| nas100_orb_retrace@v1 | +4.5R 71tr (+0.06R/tr ±0.37) n<100 | +0.6R 228tr (+0.00R/tr ±0.23) | +3.2R 354tr (+0.01R/tr ±0.18) | -74.7R 701tr (-0.11R/tr ±0.12) |
| nas100_overnight_drift@v1 | +3.2R 248tr (+0.01R/tr ±0.04) | +12.7R 743tr (+0.02R/tr ±0.02) | +3.6R 1230tr (+0.00R/tr ±0.02) | -49.7R 2468tr (-0.02R/tr ±0.01) |
| nas100_quiet_drift@v1 | -0.8R 12tr (-0.07R/tr ±0.34) n<100 | -6.7R 67tr (-0.10R/tr ±0.15) n<100 | -15.5R 138tr (-0.11R/tr ±0.10) | -44.2R 464tr (-0.10R/tr ±0.05) |
| supertrend_ema200_trend@v1 | +26.3R 223tr (+0.12R/tr ±0.12) | +56.7R 639tr (+0.09R/tr ±0.07) | +36.0R 1004tr (+0.04R/tr ±0.05) | +69.6R 1754tr (+0.04R/tr ±0.05) ! |
| tsmom_12m@v1 | +12.8R 66tr (+0.19R/tr ±0.18) n<100 | +13.5R 207tr (+0.06R/tr ±0.11) | +27.9R 348tr (+0.08R/tr ±0.08) | -3.1R 665tr (-0.00R/tr ±0.06) ! |
| utbot_stc_h1@v1 | -26.0R 629tr (-0.04R/tr ±0.09) | -115.4R 2042tr (-0.06R/tr ±0.05) | -216.6R 3360tr (-0.06R/tr ±0.04) | -434.4R 6715tr (-0.06R/tr ±0.03) |
| xauusd_asia_drift@v1 | +25.2R 256tr (+0.10R/tr ±0.13) | +25.3R 771tr (+0.03R/tr ±0.07) | -10.1R 1286tr (-0.01R/tr ±0.05) | -148.2R 2576tr (-0.06R/tr ±0.04) |
| xauusd_london_continuation@v1 | -18.2R 519tr (-0.04R/tr ±0.07) | -17.0R 1552tr (-0.01R/tr ±0.04) | -92.5R 2590tr (-0.04R/tr ±0.03) | -697.4R 4787tr (-0.15R/tr ±0.02) ! |

## Costs: the old cost model next to v2
Per period: the cells measured under an older cost model (`costs_v` in brackets): their pooled mean R per trade and trades then, and the same cells under costs v2 (`k/m` = redone of them; 5Y/10Y cells the new 3Y result finds not promising run again last, in the Lab's free time).

| strategy | 1Y | 3Y | 5Y | 10Y |
|---|---|---|---|---|
| index_orb@v1 | v1 +0.064R/tr n=169 → +0.104R/tr n=172 1/1 | v1 +0.118R/tr n=512 → +0.118R/tr n=514 1/1 | v1 +0.144R/tr n=871 → +0.144R/tr n=868 1/1 | v1 +0.157R/tr n=1681 → +0.150R/tr n=1687 1/1 |
| london_breakout_au@v1 | v1 +0.032R/tr n=201 → +0.032R/tr n=191 2/2 | v1 +0.003R/tr n=572 → +0.001R/tr n=566 2/2 | v1 -0.073R/tr n=647 → -0.073R/tr n=641 1/1 | v1 -0.075R/tr n=1291 → -0.074R/tr n=1289 1/1 |

5Y/10Y re-gated on the new 3Y result: 0 newly last in the queue (they ran under the old costs), 1 newly promising (they never ran), 0 still held
Newly promising:
- london_breakout_au@v1|XAUUSD|M5: 3Y -0.022R/tr n=206 → -0.012R/tr n=202

Data warnings (months without bars or thin ones):
- double_bottom_measured@v1|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- double_bottom_measured@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- double_bottom_measured@v1|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- double_bottom_measured@v1|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- macd_rsi_stoch_daily_breakout@v1|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- supertrend_ema200_trend@v1|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- tsmom_12m@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- tsmom_12m@v1|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- xauusd_london_continuation@v1|BTCUSD|M5|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
