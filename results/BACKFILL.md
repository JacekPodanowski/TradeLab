# BACKFILL  2026-10-06 16:21 UTC
cells 140: done 100, skipped 40
engine: ready
read: `n<100` = too few trades to conclude anything; (mean R/trade ±90% interval): an edge shows only when the interval stays above 0; ! = data warning (below); 5Y/10Y run where 3Y is promising or 1Y or 3Y is positive (held = waiting for 3Y, skipped = neither); stale = done under an older cost model, running again under costs v2

| strategy | 1Y | 3Y | 5Y | 10Y |
|---|---|---|---|---|
| index_orb@v1 | +17.8R 172tr (+0.10R/tr ±0.24) | +60.9R 514tr (+0.12R/tr ±0.16) | +125.2R 868tr (+0.14R/tr ±0.12) | +252.5R 1687tr (+0.15R/tr ±0.09) |
| london_breakout_au@v1 | +6.2R 191tr (+0.03R/tr ±0.14) | +0.8R 566tr (+0.00R/tr ±0.08) | -99.3R 1057tr (-0.09R/tr ±0.06) | -182.2R 2126tr (-0.09R/tr ±0.04) |
| nas100_close_momentum@v1 | -10.4R 156tr (-0.07R/tr ±0.06) | -27.2R 465tr (-0.06R/tr ±0.04) | 0/1 skipped | 0/1 skipped |
| nas100_orb30_break@v1 | +8.9R 228tr (+0.04R/tr ±0.14) | +35.3R 694tr (+0.05R/tr ±0.08) | +71.5R 1155tr (+0.06R/tr ±0.06) | -62.0R 2276tr (-0.03R/tr ±0.04) |
| nas100_orb_retrace@v1 | +4.5R 71tr (+0.06R/tr ±0.37) n<100 | +0.6R 228tr (+0.00R/tr ±0.23) | +3.2R 354tr (+0.01R/tr ±0.18) | -74.7R 701tr (-0.11R/tr ±0.12) |
| nas100_overnight_drift@v1 | +3.2R 248tr (+0.01R/tr ±0.04) | +12.7R 743tr (+0.02R/tr ±0.02) | +3.6R 1230tr (+0.00R/tr ±0.02) | -49.7R 2468tr (-0.02R/tr ±0.01) |
| sr_trend_bounce@v1 | -895.9R 4536tr (-0.20R/tr ±0.03) | -2806.2R 13472tr (-0.21R/tr ±0.02) | -32.6R 916tr (-0.04R/tr ±0.07) | -125.3R 1897tr (-0.07R/tr ±0.05) |
| tsmom_12m@v1 | +12.8R 66tr (+0.19R/tr ±0.18) n<100 | +13.5R 207tr (+0.06R/tr ±0.11) | +33.3R 289tr (+0.12R/tr ±0.09) | +1.9R 558tr (+0.00R/tr ±0.07) ! |
| us_open_orb@v1 | -39.8R 365tr (-0.11R/tr ±0.20) | -148.3R 1103tr (-0.13R/tr ±0.11) | -47.2R 641tr (-0.07R/tr ±0.14) | -154.4R 1196tr (-0.13R/tr ±0.10) |
| xauusd_asia_drift@v1 | +25.2R 256tr (+0.10R/tr ±0.13) | +25.3R 771tr (+0.03R/tr ±0.07) | -10.1R 1286tr (-0.01R/tr ±0.05) | -148.2R 2576tr (-0.06R/tr ±0.04) |
| xauusd_london_continuation@v1 | -18.2R 519tr (-0.04R/tr ±0.07) | -17.0R 1552tr (-0.01R/tr ±0.04) | +13.4R 1289tr (+0.01R/tr ±0.04) | -70.5R 2579tr (-0.03R/tr ±0.03) |
| xtiusd_pit_orb@v1 | -33.2R 136tr (-0.24R/tr ±0.27) | -87.1R 417tr (-0.21R/tr ±0.16) | 0/1 skipped | 0/1 skipped |

## Costs: the old cost model next to v2
Per period: the cells measured under an older cost model (`costs_v` in brackets): their pooled mean R per trade and trades then, and the same cells under costs v2 (`k/m` = redone of them; 5Y/10Y cells the new 3Y result skips are not run again).

| strategy | 1Y | 3Y | 5Y | 10Y |
|---|---|---|---|---|
| index_orb@v1 | v1 +0.064R/tr n=169 → +0.104R/tr n=172 1/1 | v1 +0.118R/tr n=512 → +0.118R/tr n=514 1/1 | v1 +0.144R/tr n=871 → +0.144R/tr n=868 1/1 | v1 +0.157R/tr n=1681 → +0.150R/tr n=1687 1/1 |
| london_breakout_au@v1 | v1 +0.032R/tr n=201 → +0.032R/tr n=191 2/2 | v1 +0.003R/tr n=572 → +0.001R/tr n=566 2/2 | v1 -0.073R/tr n=647 → -0.073R/tr n=641 1/1 | v1 -0.075R/tr n=1291 → -0.074R/tr n=1289 1/1 |

5Y/10Y re-gated on the new 3Y result: 0 newly skipped (they ran under the old costs), 1 newly promising (they never ran), 0 still held
Newly promising:
- london_breakout_au@v1|XAUUSD|M5: 3Y -0.022R/tr n=206 → -0.012R/tr n=202

Data warnings (months without bars or thin ones):
- tsmom_12m@v1|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
