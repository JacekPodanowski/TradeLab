# fix_hedge_usd_quote · REJECTED

Month-end hedge flow into the London fix: the dollar sold when US stocks rose (EURUSD, GBPUSD, AUDUSD, NZDUSD) (flow). Claim: with the detected side, 0.5 ATR within 2h.
Tracks: EURUSD, GBPUSD, AUDUSD, NZDUSD × M15. Tested 2026-10-22, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top +0.04 < 0.1; as a trade -0.20R after costs on 480

**Claim warning:** random bars reach the 0.5-ATR target first 67% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 480 | 120 | -0.043 | [-0.128, +0.042] | 0.4058 |
| high | 123 | 62 | +0.055 | [-0.080, +0.190] | 0.4972 |
| low | 188 | 72 | +0.005 | [-0.116, +0.127] | 0.9408 |
| mid | 169 | 80 | -0.168 | [-0.294, -0.042] | 0.0295 |
| long | 336 | 84 | -0.087 | [-0.195, +0.020] | 0.1796 |
| short | 144 | 36 | +0.061 | [-0.075, +0.196] | 0.4540 |
| 1st half | 240 | 60 | -0.012 | [-0.132, +0.108] | 0.8647 |
| 2nd half | 240 | 60 | -0.073 | [-0.197, +0.050] | 0.3248 |
| AUDUSD@M15 | 120 | 120 | +0.002 | [-0.106, +0.110] | 0.9749 |
| EURUSD@M15 | 120 | 120 | -0.098 | [-0.209, +0.014] | 0.1498 |
| GBPUSD@M15 | 120 | 120 | -0.052 | [-0.163, +0.058] | 0.4325 |
| NZDUSD@M15 | 120 | 120 | -0.023 | [-0.132, +0.085] | 0.7209 |

Target before stop: 64% of events vs 67% baseline (excess -0.029, 90% CI [-0.086, +0.028]).
FDR: p 0.4058, BH q 0.7976 over 601 tests (every formation ever tested, the untested at p = 1).
Detected on 480 bars of 1103425; 480 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 480 trades, E -0.199R, 90% CI [-0.283, -0.114], PF 0.53, total -95.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@M15 | 120 | -27.6 | 0.493 | 0 | ok |
| GBPUSD@M15 | 120 | -19.5 | 0.602 | 0 | ok |
| AUDUSD@M15 | 120 | -20.2 | 0.572 | 0 | ok |
| NZDUSD@M15 | 120 | -28.1 | 0.451 | 0 | ok |

_Run time 28 s._
