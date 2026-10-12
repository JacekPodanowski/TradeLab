# low_vol_prior_day_break · NEEDS_MORE_DATA

Low-volatility prior-day high/low breakout (breakout). Claim: with the detected side, 2.0 ATR within 10 bars.
Tracks: EURUSD, GBPUSD, AUDUSD, USDCAD, USDJPY × H4. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.11 R, q 0.441; as a trade +0.06R after costs on 548

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 423 | 275 | +0.105 | [-0.003, +0.214] | 0.1108 |
| high | 36 | 35 | +0.110 | [-0.257, +0.478] | 0.6152 |
| low | 319 | 209 | +0.098 | [-0.030, +0.226] | 0.2063 |
| mid | 68 | 61 | +0.137 | [-0.140, +0.414] | 0.4118 |
| long | 221 | 182 | +0.071 | [-0.072, +0.214] | 0.4120 |
| short | 202 | 166 | +0.143 | [-0.013, +0.299] | 0.1316 |
| 1st half | 211 | 134 | +0.081 | [-0.069, +0.232] | 0.3726 |
| 2nd half | 212 | 142 | +0.129 | [-0.029, +0.288] | 0.1793 |
| AUDUSD@H4 | 68 | 58 | -0.281 | [-0.517, -0.045] | 0.0510 |
| EURUSD@H4 | 73 | 67 | +0.342 | [+0.074, +0.609] | 0.0370 |
| GBPUSD@H4 | 74 | 68 | +0.420 | [+0.134, +0.706] | 0.0169 |
| USDCAD@H4 | 73 | 65 | -0.042 | [-0.302, +0.219] | 0.7893 |
| USDJPY@H4 | 135 | 120 | +0.079 | [-0.112, +0.271] | 0.4935 |

Target before stop: 31% of events vs 28% baseline (excess +0.035, 90% CI [-0.003, +0.073]).
FDR: p 0.1108, BH q 0.4410 over 243 tests (every formation ever tested, the untested at p = 1).
Detected on 485 bars of 86293; 423 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 548 trades, E +0.064R, 90% CI [-0.037, +0.164], PF 1.11, total +34.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H4 | 99 | +21.4 | 1.405 | 0 | ok |
| GBPUSD@H4 | 97 | +37.9 | 1.822 | 0 | ok |
| AUDUSD@H4 | 88 | -18.9 | 0.704 | 0 | ok |
| USDCAD@H4 | 94 | -6.8 | 0.894 | 0 | ok |
| USDJPY@H4 | 170 | +1.3 | 1.012 | 0 | ok |

_Run time 26 s._
