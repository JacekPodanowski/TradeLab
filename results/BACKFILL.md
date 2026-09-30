# BACKFILL  2026-09-30 16:11 UTC
cells 316: done 190, failed 4, skipped 122
engine: ready
read: `n<100` = too few trades to conclude anything; (mean R/trade ±95% interval): an edge shows only when the interval stays above 0; ! = data warning (below); 5Y/10Y run only where 3Y is promising (held = waiting for 3Y, skipped = 3Y not promising)

| strategy | 1Y | 3Y | 5Y | 10Y |
|---|---|---|---|---|
| donchian_trend@v1 | -62.9R 1606tr (-0.04R/tr ±0.08) | -152.5R 4684tr (-0.03R/tr ±0.05) | +152.8R 3517tr (+0.04R/tr ±0.06) | 1/6 failed |
| ema_pullback@v1 | -208.0R 3211tr (-0.06R/tr ±0.04) | -886.3R 9609tr (-0.09R/tr ±0.02) | -69.6R 2404tr (-0.03R/tr ±0.05) | 2/15 failed |
| index_orb@v1 | +10.8R 169tr (+0.06R/tr ±0.29) | +60.2R 512tr (+0.12R/tr ±0.19) | +125.1R 871tr (+0.14R/tr ±0.15) | +264.0R 1681tr (+0.16R/tr ±0.11) |
| intraday_momentum@v1 | -43.9R 545tr (-0.08R/tr ±0.08) | -121.4R 1590tr (-0.08R/tr ±0.05) | 0/3 skipped | 0/3 skipped |
| london_breakout@v1 | -75.4R 561tr (-0.13R/tr ±0.09) | -165.2R 1660tr (-0.10R/tr ±0.05) | 0/6 skipped | 0/6 skipped |
| london_breakout_au@v1 | +6.4R 201tr (+0.03R/tr ±0.16) | +2.0R 572tr (+0.00R/tr ±0.10) | -47.1R 647tr (-0.07R/tr ±0.09) | -97.1R 1291tr (-0.08R/tr ±0.06) |
| pdh_pdl_sweep@v1 | -162.1R 988tr (-0.16R/tr ±0.07) | -451.2R 3226tr (-0.14R/tr ±0.04) | 0/6 skipped | 0/6 skipped |
| rsi2_reversion@v1 | -254.1R 3229tr (-0.08R/tr ±0.02) | -617.8R 9848tr (-0.06R/tr ±0.01) | 0/9 skipped | 0/9 skipped |
| squeeze_breakout@v1 | -11.0R 965tr (-0.01R/tr ±0.08) | -235.7R 3027tr (-0.08R/tr ±0.04) | +60.4R 1175tr (+0.05R/tr ±0.07) | -32.5R 2196tr (-0.01R/tr ±0.05) ! |
| supertrend_adx@v1 | -61.9R 1757tr (-0.04R/tr ±0.05) | -197.9R 5177tr (-0.04R/tr ±0.03) | +75.4R 2651tr (+0.03R/tr ±0.04) | 3/12 failed |
| vwap_reversion@v1 | -19.2R 782tr (-0.02R/tr ±0.05) | -148.0R 2360tr (-0.06R/tr ±0.03) | +1.6R 644tr (+0.00R/tr ±0.07) | -101.1R 1309tr (-0.08R/tr ±0.05) |

Data warnings (months without bars or thin ones):
- squeeze_breakout@v1|BTCUSD|H1|10Y: 15 of 120 months without bars (2016-03 .. 2017-05); 1 thin months (2017-06)
- squeeze_breakout@v1|XTIUSD|H1|10Y: 16 of 120 months without bars (2016-03 .. 2017-06); 1 thin months (2017-07)
