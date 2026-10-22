# fix_hedge_usd_base · REJECTED

Month-end hedge flow into the London fix: the dollar sold when US stocks rose (USDJPY, USDCAD, USDCHF) (flow). Claim: with the detected side, 0.5 ATR within 2h.
Tracks: USDJPY, USDCAD, USDCHF × M15. Tested 2026-10-22, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.07 R, 90% CI top +0.00 < 0.1; as a trade -0.24R after costs on 360

**Claim warning:** random bars reach the 0.5-ATR target first 67% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 360 | 120 | -0.072 | [-0.146, +0.002] | 0.1094 |
| high | 107 | 63 | -0.123 | [-0.241, -0.005] | 0.0860 |
| low | 117 | 66 | -0.019 | [-0.133, +0.096] | 0.7880 |
| mid | 136 | 84 | -0.078 | [-0.196, +0.040] | 0.2732 |
| long | 108 | 36 | -0.015 | [-0.132, +0.101] | 0.8254 |
| short | 252 | 84 | -0.097 | [-0.191, -0.002] | 0.0926 |
| 1st half | 180 | 60 | -0.146 | [-0.245, -0.046] | 0.0174 |
| 2nd half | 180 | 60 | +0.001 | [-0.109, +0.112] | 0.9865 |
| USDCAD@M15 | 120 | 120 | -0.067 | [-0.177, +0.044] | 0.3184 |
| USDCHF@M15 | 120 | 120 | -0.110 | [-0.221, +0.002] | 0.1054 |
| USDJPY@M15 | 120 | 120 | -0.040 | [-0.150, +0.069] | 0.5441 |

Target before stop: 62% of events vs 67% baseline (excess -0.050, 90% CI [-0.099, -0.000]).
FDR: p 0.1094, BH q - over 601 tests (every formation ever tested, the untested at p = 1).
Detected on 360 bars of 827539; 360 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 360 trades, E -0.241R, 90% CI [-0.318, -0.165], PF 0.46, total -86.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@M15 | 120 | -29.2 | 0.456 | 0 | ok |
| USDCAD@M15 | 120 | -26.4 | 0.494 | 0 | ok |
| USDCHF@M15 | 120 | -31.2 | 0.44 | 0 | ok |

_Run time 19 s._
