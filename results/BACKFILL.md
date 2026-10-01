# BACKFILL  2026-10-01 14:57 UTC
cells 316: done 172, skipped 144
engine: ready
read: `n<100` = too few trades to conclude anything; (mean R/trade ±90% interval): an edge shows only when the interval stays above 0; ! = data warning (below); 5Y/10Y run only where 3Y is promising (held = waiting for 3Y, skipped = 3Y not promising); stale = done under an older cost model, running again under costs v2

| strategy | 1Y | 3Y | 5Y | 10Y |
|---|---|---|---|---|
| donchian_trend@v1 | -42.1R 1600tr (-0.03R/tr ±0.07) | -247.3R 4683tr (-0.05R/tr ±0.04) | 0/6 skipped | -358.3R 4333tr (-0.08R/tr ±0.05) ! |
| ema_pullback@v1 | -260.6R 3241tr (-0.08R/tr ±0.04) | -928.0R 9612tr (-0.10R/tr ±0.02) | 0/15 skipped | -273.0R 1610tr (-0.17R/tr ±0.05) ! |
| index_orb@v1 | +17.8R 172tr (+0.10R/tr ±0.24) | +60.9R 514tr (+0.12R/tr ±0.16) | +125.2R 868tr (+0.14R/tr ±0.12) | +252.5R 1687tr (+0.15R/tr ±0.09) |
| intraday_momentum@v1 | -43.7R 554tr (-0.08R/tr ±0.07) | -123.6R 1599tr (-0.08R/tr ±0.04) | 0/3 skipped | 0/3 skipped |
| london_breakout@v1 | -88.4R 551tr (-0.16R/tr ±0.08) | -173.8R 1647tr (-0.11R/tr ±0.05) | 0/6 skipped | 0/6 skipped |
| london_breakout_au@v1 | +6.2R 191tr (+0.03R/tr ±0.14) | +0.8R 566tr (+0.00R/tr ±0.08) | 0/2 skipped | 0/2 skipped |
| pdh_pdl_sweep@v1 | -157.5R 985tr (-0.16R/tr ±0.06) | -441.5R 3219tr (-0.14R/tr ±0.04) | 0/6 skipped | 0/6 skipped |
| rsi2_reversion@v1 | -215.0R 3228tr (-0.07R/tr ±0.02) | -600.3R 9811tr (-0.06R/tr ±0.01) | 0/9 skipped | 0/9 skipped |
| squeeze_breakout@v1 | -38.5R 943tr (-0.04R/tr ±0.07) | -228.3R 2999tr (-0.08R/tr ±0.04) | +51.7R 490tr (+0.11R/tr ±0.08) | -5.2R 851tr (-0.01R/tr ±0.06) ! |
| supertrend_adx@v1 | -89.8R 1750tr (-0.05R/tr ±0.04) | -288.3R 5185tr (-0.06R/tr ±0.02) | +44.7R 636tr (+0.07R/tr ±0.06) | -321.5R 3480tr (-0.09R/tr ±0.03) ! |
| vwap_reversion@v1 | -3.6R 793tr (-0.00R/tr ±0.04) | -139.6R 2345tr (-0.06R/tr ±0.03) | 0/4 skipped | 0/4 skipped |

Data warnings (months without bars or thin ones):
- donchian_trend@v1|BTCUSD|M30|10Y: 15 of 120 months without bars (2016-03 .. 2017-05); 1 thin months (2017-06)
- donchian_trend@v1|BTCUSD|H1|10Y: 15 of 120 months without bars (2016-03 .. 2017-05); 1 thin months (2017-06)
- ema_pullback@v1|BTCUSD|H1|10Y: 15 of 120 months without bars (2016-03 .. 2017-05); 1 thin months (2017-06)
- squeeze_breakout@v1|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- squeeze_breakout@v1|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- supertrend_adx@v1|BTCUSD|M15|10Y: 15 of 120 months without bars (2016-03 .. 2017-05); 1 thin months (2017-06)
