# BACKFILL  2026-10-02 19:34 UTC
cells 332: done 180, skipped 152
engine: ready
read: `n<100` = too few trades to conclude anything; (mean R/trade ±90% interval): an edge shows only when the interval stays above 0; ! = data warning (below); 5Y/10Y run only where 3Y is promising (held = waiting for 3Y, skipped = 3Y not promising); stale = done under an older cost model, running again under costs v2

| strategy | 1Y | 3Y | 5Y | 10Y |
|---|---|---|---|---|
| btc_night_drift@v1 | -8.3R 260tr (-0.03R/tr ±0.05) | -15.8R 734tr (-0.02R/tr ±0.03) | 0/1 skipped | 0/1 skipped |
| donchian_trend@v1 | -42.1R 1600tr (-0.03R/tr ±0.07) | -247.3R 4683tr (-0.05R/tr ±0.04) | 0/6 skipped | -358.3R 4333tr (-0.08R/tr ±0.05) ! |
| ema_pullback@v1 | -260.6R 3241tr (-0.08R/tr ±0.04) | -928.0R 9612tr (-0.10R/tr ±0.02) | 0/15 skipped | -273.0R 1610tr (-0.17R/tr ±0.05) ! |
| fx_post_fix_drift@v1 | -32.4R 515tr (-0.06R/tr ±0.05) | -40.5R 1536tr (-0.03R/tr ±0.03) | 0/2 skipped | 0/2 skipped |
| index_orb@v1 | +17.8R 172tr (+0.10R/tr ±0.24) | +60.9R 514tr (+0.12R/tr ±0.16) | +125.2R 868tr (+0.14R/tr ±0.12) | +252.5R 1687tr (+0.15R/tr ±0.09) |
| intraday_momentum@v1 | -43.7R 554tr (-0.08R/tr ±0.07) | -123.6R 1599tr (-0.08R/tr ±0.04) | 0/3 skipped | 0/3 skipped |
| london_breakout@v1 | -88.4R 551tr (-0.16R/tr ±0.08) | -173.8R 1647tr (-0.11R/tr ±0.05) | 0/6 skipped | 0/6 skipped |
| london_breakout_au@v1 | +6.2R 191tr (+0.03R/tr ±0.14) | +0.8R 566tr (+0.00R/tr ±0.08) | 0/2 skipped | 0/2 skipped |
| pdh_pdl_sweep@v1 | -157.5R 985tr (-0.16R/tr ±0.06) | -441.5R 3219tr (-0.14R/tr ±0.04) | 0/6 skipped | 0/6 skipped |
| rsi2_reversion@v1 | -215.0R 3228tr (-0.07R/tr ±0.02) | -600.3R 9811tr (-0.06R/tr ±0.01) | 0/9 skipped | 0/9 skipped |
| squeeze_breakout@v1 | -38.5R 943tr (-0.04R/tr ±0.07) | -228.3R 2999tr (-0.08R/tr ±0.04) | +51.7R 490tr (+0.11R/tr ±0.08) | -5.2R 851tr (-0.01R/tr ±0.06) ! |
| supertrend_adx@v1 | -89.8R 1750tr (-0.05R/tr ±0.04) | -288.3R 5185tr (-0.06R/tr ±0.02) | +44.7R 636tr (+0.07R/tr ±0.06) | -321.5R 3480tr (-0.09R/tr ±0.03) ! |
| vwap_reversion@v1 | -3.6R 793tr (-0.00R/tr ±0.04) | -139.6R 2345tr (-0.06R/tr ±0.03) | 0/4 skipped | 0/4 skipped |
| xauusd_asia_drift@v1 | +25.2R 256tr (+0.10R/tr ±0.13) | +25.3R 771tr (+0.03R/tr ±0.07) | 0/1 skipped | 0/1 skipped |

## Costs: the old cost model next to v2
Per period: the cells measured under an older cost model (`costs_v` in brackets): their pooled mean R per trade and trades then, and the same cells under costs v2 (`k/m` = redone of them; 5Y/10Y cells the new 3Y result skips are not run again).

| strategy | 1Y | 3Y | 5Y | 10Y |
|---|---|---|---|---|
| donchian_trend@v1 | v1 -0.039R/tr n=1606 → -0.026R/tr n=1600 6/6 | v1 -0.033R/tr n=4684 → -0.053R/tr n=4683 6/6 | v1 +0.043R/tr n=3517 → n=0 0/3 | v1 -0.053R/tr n=1744 → n=0 0/1 |
| ema_pullback@v1 | v1 -0.065R/tr n=3211 → -0.080R/tr n=3241 15/15 | v1 -0.092R/tr n=9609 → -0.097R/tr n=9612 15/15 | v1 -0.029R/tr n=2404 → n=0 0/3 | v1 -0.094R/tr n=2949 → n=0 0/2 |
| index_orb@v1 | v1 +0.064R/tr n=169 → +0.104R/tr n=172 1/1 | v1 +0.118R/tr n=512 → +0.118R/tr n=514 1/1 | v1 +0.144R/tr n=871 → +0.144R/tr n=868 1/1 | v1 +0.157R/tr n=1681 → +0.150R/tr n=1687 1/1 |
| intraday_momentum@v1 | v1 -0.081R/tr n=545 → -0.079R/tr n=554 3/3 | v1 -0.076R/tr n=1590 → -0.077R/tr n=1599 3/3 |  |  |
| london_breakout@v1 | v1 -0.134R/tr n=561 → -0.160R/tr n=551 6/6 | v1 -0.100R/tr n=1660 → -0.106R/tr n=1647 6/6 |  |  |
| london_breakout_au@v1 | v1 +0.032R/tr n=201 → +0.032R/tr n=191 2/2 | v1 +0.003R/tr n=572 → +0.001R/tr n=566 2/2 | v1 -0.073R/tr n=647 → n=0 0/1 | v1 -0.075R/tr n=1291 → n=0 0/1 |
| pdh_pdl_sweep@v1 | v1 -0.164R/tr n=988 → -0.160R/tr n=985 6/6 | v1 -0.140R/tr n=3226 → -0.137R/tr n=3219 6/6 |  |  |
| rsi2_reversion@v1 | v1 -0.079R/tr n=3229 → -0.067R/tr n=3228 9/9 | v1 -0.063R/tr n=9848 → -0.061R/tr n=9811 9/9 |  |  |
| squeeze_breakout@v1 | v1 -0.011R/tr n=965 → -0.041R/tr n=943 15/15 | v1 -0.078R/tr n=3027 → -0.076R/tr n=2999 15/15 | v1 +0.051R/tr n=1175 → +0.105R/tr n=490 3/5 | v1 -0.015R/tr n=2196 → -0.006R/tr n=851 3/5 |
| supertrend_adx@v1 | v1 -0.035R/tr n=1757 → -0.051R/tr n=1750 12/12 | v1 -0.038R/tr n=5177 → -0.056R/tr n=5185 12/12 | v1 +0.028R/tr n=2651 → +0.070R/tr n=636 1/4 | v1 +0.005R/tr n=2641 → +0.010R/tr n=1277 1/3 |
| vwap_reversion@v1 | v1 -0.025R/tr n=782 → -0.005R/tr n=793 4/4 | v1 -0.063R/tr n=2360 → -0.060R/tr n=2345 4/4 | v1 +0.002R/tr n=644 → n=0 0/1 | v1 -0.077R/tr n=1309 → n=0 0/1 |

5Y/10Y re-gated on the new 3Y result: 13 newly skipped (they ran under the old costs), 0 newly promising (they never ran), 0 still held
Newly skipped:
- donchian_trend@v1|BTCUSD|H1: 3Y +0.065R/tr n=615 → +0.019R/tr n=619 (its 5Y/10Y ran anyway: a retried cell)
- donchian_trend@v1|BTCUSD|M30: 3Y +0.062R/tr n=1063 → +0.038R/tr n=1071 (its 5Y/10Y ran anyway: a retried cell)
- donchian_trend@v1|XAUUSD|H1: 3Y +0.047R/tr n=508 → +0.021R/tr n=506
- ema_pullback@v1|BTCUSD|H1: 3Y +0.005R/tr n=658 → -0.012R/tr n=661 (its 5Y/10Y ran anyway: a retried cell)
- ema_pullback@v1|XAUUSD|H1: 3Y +0.033R/tr n=352 → +0.038R/tr n=356
- ema_pullback@v1|XAUUSD|M30: 3Y +0.037R/tr n=485 → +0.022R/tr n=482
- london_breakout_au@v1|XAUUSD|M15: 3Y +0.017R/tr n=366 → +0.009R/tr n=364
- squeeze_breakout@v1|NAS100|M30: 3Y +0.023R/tr n=227 → +0.012R/tr n=230
- squeeze_breakout@v1|XAUUSD|M15: 3Y +0.013R/tr n=179 → -0.022R/tr n=178
- supertrend_adx@v1|BTCUSD|M15: 3Y +0.027R/tr n=861 → -0.003R/tr n=872 (its 5Y/10Y ran anyway: a retried cell)
- supertrend_adx@v1|NAS100|H1: 3Y +0.017R/tr n=152 → +0.021R/tr n=153
- supertrend_adx@v1|NAS100|M30: 3Y +0.017R/tr n=274 → +0.007R/tr n=272
- vwap_reversion@v1|NAS100|M5: 3Y +0.013R/tr n=396 → +0.014R/tr n=391

Data warnings (months without bars or thin ones):
- donchian_trend@v1|BTCUSD|M30|10Y: 15 of 120 months without bars (2016-03 .. 2017-05); 1 thin months (2017-06)
- donchian_trend@v1|BTCUSD|H1|10Y: 15 of 120 months without bars (2016-03 .. 2017-05); 1 thin months (2017-06)
- ema_pullback@v1|BTCUSD|H1|10Y: 15 of 120 months without bars (2016-03 .. 2017-05); 1 thin months (2017-06)
- squeeze_breakout@v1|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- squeeze_breakout@v1|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- supertrend_adx@v1|BTCUSD|M15|10Y: 15 of 120 months without bars (2016-03 .. 2017-05); 1 thin months (2017-06)
