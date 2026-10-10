# EVOLUTIONS · 2026-10-10

The evolver's climb (T-69, docs/EVOLUTION.md §4): from a family's best version, every round tries each tune param one step down and up and each optional filter on or off on **train**, keeps the steps better than the current best (total and R a trade higher, 80-125% of its trades, the gain >= 1 standard error, >= 60% of the years), combines them, and the round's best is evolution e<k>. **Check** (the last 36 months before the holdout) is read once, after the chain: the pick is the latest evolution at least the base's total and R a trade there, on >= 100 trades. Hints = how far the round's starting trades went (MFE, from the backtest's own record): the why of a change, never its judge.

**Now:** C-0155 tsmom_12m@v3 (3Y +22.1R on 242, 5Y +34.5R on 407), stage variants, e0 after 1 round(s); each round's numbers below once it ends.

## nas100_monday_ny_long: C-0154 from nas100_monday_ny_long@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +89.6R on 310, 5Y +134.2R on 514; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 12 backtests (2 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -168.3R (-0.236R/tr, 712) | - | 2 | 0 | losers at +1R first 23%, winners' MFE 4.85R, TP 0%, stops back +1R 36% | no |
| 2 (½ step) | e1 | - | -168.3R (-0.236R/tr, 712) | - | 2 | 0 | losers at +1R first 23%, winners' MFE 4.85R, TP 0%, stops back +1R 36% | no |

## rsi_trend_pullback: C-0153 from rsi_trend_pullback@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +64.0R on 1517, 5Y +45.5R on 2386; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 168 backtests (4 from backfill cells), 0.09 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -221.7R (-0.069R/tr, 3198) | - | 7 | 0 | losers at +1R first 26%, winners' MFE 2.94R, TP 0%, stops back +1R 36% | no |
| 2 (½ step) | e1 | - | -221.7R (-0.069R/tr, 3198) | - | 6 | 0 | losers at +1R first 26%, winners' MFE 2.94R, TP 0%, stops back +1R 36% | no |

## xauusd_asia_drift: C-0152 from xauusd_asia_drift@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +34.1R on 771, 5Y +6.6R on 1286; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 7 backtests (1 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -139.9R (-0.077R/tr, 1805) | - | 3 | 0 | - | no |
| 2 (½ step) | e1 | - | -139.9R (-0.077R/tr, 1805) | - | 2 | 0 | - | no |

## tsmom_12m: C-0151 from tsmom_12m@v2 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +22.2R on 447, 5Y +9.8R on 753; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 91 backtests (11 from backfill cells), 0.06 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -82.4R (-0.093R/tr, 882) | - | 3 | 0 | losers at +1R first 8%, winners' MFE 1.11R, TP 0%, stops back +1R 16% | no |
| 2 (½ step) | e1 | - | -82.4R (-0.093R/tr, 882) | - | 2 | 0 | losers at +1R first 8%, winners' MFE 1.11R, TP 0%, stops back +1R 16% | no |

## fx_ema_cross_daily_trend: C-0150 from fx_ema_cross_daily_trend@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +13.0R on 319, 5Y +20.3R on 446; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 20 backtests (2 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -31.5R (-0.048R/tr, 662) | - | 5 | 0 | - | no |
| 2 (½ step) | e1 | - | -31.5R (-0.048R/tr, 662) | - | 4 | 0 | - | no |

## nas100_midday_long: C-0149 from nas100_midday_long@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +51.7R on 1541, 5Y +45.8R on 2574; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 10 backtests (2 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -70.0R (-0.019R/tr, 3603) | - | 2 | 0 | losers at +1R first 1%, winners' MFE 0.62R, TP 0%, stops back +1R 10% | no |
| 2 (½ step) | e1 | - | -70.0R (-0.019R/tr, 3603) | - | 2 | 0 | losers at +1R first 1%, winners' MFE 0.62R, TP 0%, stops back +1R 10% | no |

## ema200_adx_gold_cross: C-0148 from ema200_adx_gold_cross@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +100.5R on 782, 5Y +62.2R on 1259; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 52 backtests (1 from backfill cells), 0.03 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -252.8R (-0.146R/tr, 1732) | - | 15 | 0 | losers at +1R first 32%, winners' MFE 3.84R, TP 12%, stops back +1R 43% | no |
| 2 (½ step) | e1 | - | -252.8R (-0.146R/tr, 1732) | - | 8 | 0 | losers at +1R first 32%, winners' MFE 3.84R, TP 12%, stops back +1R 43% | no |

## nas100_orb30_break: C-0147 from nas100_orb30_break@v1 · 2026-10-09 · **nothing**

no evolution holds on check: at least the base's total and R a trade there. Qualified by 3Y +35.3R on 694, 5Y +71.5R on 1155; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 27 backtests (1 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +with_prev_day_l | -97.6R (-0.062R/tr, 1582) | -63.8R (-0.045R/tr, 1428) | 9 | 1 | - | yes |
| 2 | e2 | - | -63.8R (-0.045R/tr, 1428) | - | 9 | 0 | losers at +1R first 14%, winners' MFE 1.84R, TP 23%, stops back +1R 21% | no |
| 3 (½ step) | e2 | - | -63.8R (-0.045R/tr, 1428) | - | 2 | 0 | losers at +1R first 14%, winners' MFE 1.84R, TP 23%, stops back +1R 21% | no |

Check (base: +35.3R (+0.051R/tr, 694)):

- e1 (+with_prev_day_l): train -63.8R (-0.045R/tr, 1428), check +9.2R (+0.015R/tr, 617): check total +35.3→+9.2R, R/trade +0.051→+0.015: below the base

## orb_dynamic_range: C-0146 from orb_dynamic_range@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +60.0R on 1525, 5Y +122.8R on 2543; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 22 backtests (2 from backfill cells), 0.06 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -287.2R (-0.082R/tr, 3522) | - | 4 | 0 | losers at +1R first 14%, winners' MFE 1.84R, TP 25%, stops back +1R 19% | no |
| 2 (½ step) | e1 | - | -287.2R (-0.082R/tr, 3522) | - | 4 | 0 | losers at +1R first 14%, winners' MFE 1.84R, TP 25%, stops back +1R 19% | no |

## opening_range_breakout: C-0145 from opening_range_breakout@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +94.2R on 4594, 5Y +530.1R on 7651; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 14 backtests (2 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -822.4R (-0.077R/tr, 10685) | - | 3 | 0 | losers at +1R first 22%, winners' MFE 2.85R, TP 0%, stops back +1R 27% | no |
| 2 (½ step) | e1 | - | -822.4R (-0.077R/tr, 10685) | - | 3 | 0 | losers at +1R first 22%, winners' MFE 2.85R, TP 0%, stops back +1R 27% | no |

## w52wh_long: C-0144 from w52wh_long@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +18.9R on 227; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 39 backtests (1 from backfill cells), 0.03 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +5.8R (+0.047R/tr, 124) | - | 6 | 0 | losers at +1R first 7%, winners' MFE 0.81R, TP 0%, stops back +1R 18% | no |
| 2 (½ step) | e1 | - | +5.8R (+0.047R/tr, 124) | - | 6 | 0 | losers at +1R first 7%, winners' MFE 0.81R, TP 0%, stops back +1R 18% | no |

## xauusd_h4_breakout_ema: C-0143 from xauusd_h4_breakout_ema@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +32.6R on 325; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 12 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -10.1R (-0.048R/tr, 211) | - | 7 | 0 | losers at +1R first 26%, winners' MFE 1.98R, TP 32%, stops back +1R 28% | no |
| 2 (½ step) | e1 | - | -10.1R (-0.048R/tr, 211) | - | 4 | 0 | losers at +1R first 26%, winners' MFE 1.98R, TP 32%, stops back +1R 28% | no |
