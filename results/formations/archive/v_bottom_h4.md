# v_bottom_h4 · NEEDS_MORE_DATA

V bottom on H4 (straight decline, apex, right side retraces 38.2%) (reversal). Claim: with the detected side, 2.0 ATR within 30 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.03 R, q 0.846; as a trade -0.03R after costs on 1158

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 717 | 560 | +0.034 | [-0.059, +0.127] | 0.5456 |
| high | 301 | 241 | -0.079 | [-0.213, +0.056] | 0.3358 |
| low | 207 | 190 | +0.211 | [+0.043, +0.380] | 0.0398 |
| mid | 209 | 194 | +0.021 | [-0.149, +0.191] | 0.8372 |
| long | 717 | 560 | +0.034 | [-0.059, +0.127] | 0.5456 |
| 1st half | 358 | 283 | +0.039 | [-0.094, +0.172] | 0.6313 |
| 2nd half | 359 | 277 | +0.030 | [-0.101, +0.161] | 0.7091 |
| BTCUSD@H4 | 107 | 107 | +0.156 | [-0.085, +0.398] | 0.2861 |
| EURUSD@H4 | 116 | 116 | -0.084 | [-0.295, +0.128] | 0.5127 |
| GBPUSD@H4 | 117 | 117 | +0.081 | [-0.142, +0.305] | 0.5469 |
| NAS100@H4 | 95 | 95 | +0.018 | [-0.231, +0.267] | 0.9055 |
| USDJPY@H4 | 101 | 101 | +0.052 | [-0.187, +0.290] | 0.7196 |
| XAUUSD@H4 | 100 | 100 | +0.069 | [-0.171, +0.310] | 0.6325 |
| XTIUSD@H4 | 81 | 81 | -0.072 | [-0.332, +0.187] | 0.6438 |

Target before stop: 35% of events vs 34% baseline (excess +0.009, 90% CI [-0.021, +0.040]).
FDR: p 0.5456, BH q 0.8456 over 155 tests (every formation ever tested, the untested at p = 1).
Detected on 1155 bars of 114465; 717 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1158 trades, E -0.030R, 90% CI [-0.102, +0.042], PF 0.96, total -34.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H4 | 144 | +15.9 | 1.175 | 0 | ok |
| NAS100@H4 | 176 | -18.2 | 0.852 | 1 | ok |
| EURUSD@H4 | 193 | -8.9 | 0.934 | 0 | ok |
| GBPUSD@H4 | 208 | -18.3 | 0.877 | 0 | ok |
| USDJPY@H4 | 164 | +13.3 | 1.127 | 0 | ok |
| BTCUSD@H4 | 144 | -13.5 | 0.864 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H4 | 129 | -4.9 | 0.942 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 76 s._
