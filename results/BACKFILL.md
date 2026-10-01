# BACKFILL  2026-10-01 14:16 UTC
cells 316: done 98, failed 4, held 119, skipped 35, stale 60
engine: ready
read: `n<100` = too few trades to conclude anything; (mean R/trade ±90% interval): an edge shows only when the interval stays above 0; ! = data warning (below); 5Y/10Y run only where 3Y is promising (held = waiting for 3Y, skipped = 3Y not promising); stale = done under an older cost model, running again under costs v2

| strategy | 1Y | 3Y | 5Y | 10Y |
|---|---|---|---|---|
| donchian_trend@v1 | -42.1R 1600tr (-0.03R/tr ±0.07) | -247.3R 4683tr (-0.05R/tr ±0.04) | 0/6 skipped | 0/6 failed |
| ema_pullback@v1 | -260.6R 3241tr (-0.08R/tr ±0.04) | 13/15 stale | 0/15 held | 0/15 failed |
| index_orb@v1 | +17.8R 172tr (+0.10R/tr ±0.24) | 0/1 stale | 0/1 held | 0/1 held |
| intraday_momentum@v1 | -43.7R 554tr (-0.08R/tr ±0.07) | 0/3 stale | 0/3 held | 0/3 held |
| london_breakout@v1 | -88.4R 551tr (-0.16R/tr ±0.08) | 0/6 stale | 0/6 held | 0/6 held |
| london_breakout_au@v1 | +6.2R 191tr (+0.03R/tr ±0.14) | 0/2 stale | 0/2 held | 0/2 held |
| pdh_pdl_sweep@v1 | -157.5R 985tr (-0.16R/tr ±0.06) | 0/6 stale | 0/6 held | 0/6 held |
| rsi2_reversion@v1 | -215.0R 3228tr (-0.07R/tr ±0.02) | 0/9 stale | 0/9 held | 0/9 held |
| squeeze_breakout@v1 | -38.5R 943tr (-0.04R/tr ±0.07) | 0/15 stale | 0/15 held | 0/15 held ! |
| supertrend_adx@v1 | -89.8R 1750tr (-0.05R/tr ±0.04) | 0/12 stale | 0/12 held | 0/12 failed |
| vwap_reversion@v1 | -3.6R 793tr (-0.00R/tr ±0.04) | 0/4 stale | 0/4 held | 0/4 held |

Data warnings (months without bars or thin ones):
- squeeze_breakout@v1|BTCUSD|H1|10Y: 15 of 120 months without bars (2016-03 .. 2017-05); 1 thin months (2017-06)
- squeeze_breakout@v1|XTIUSD|H1|10Y: 16 of 120 months without bars (2016-03 .. 2017-06); 1 thin months (2017-07)
