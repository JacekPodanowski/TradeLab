# xauusd_london_session_continuation · REJECTED

Gold's London session continues the move since yesterday's London close (timing). Claim: with the detected side, 3.0 ATR within 8h.
Tracks: XAUUSD × M15. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top +0.01 < 0.1; as a trade -0.24R after costs on 2580

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 3.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2580 | 2580 | -0.043 | [-0.099, +0.012] | 0.2017 |
| high | 852 | 852 | -0.092 | [-0.187, +0.002] | 0.1090 |
| low | 959 | 959 | -0.051 | [-0.143, +0.040] | 0.3573 |
| mid | 769 | 769 | +0.021 | [-0.083, +0.125] | 0.7388 |
| long | 1371 | 1371 | -0.062 | [-0.139, +0.015] | 0.1858 |
| short | 1209 | 1209 | -0.022 | [-0.103, +0.059] | 0.6524 |
| 1st half | 1290 | 1290 | -0.034 | [-0.113, +0.045] | 0.4757 |
| 2nd half | 1290 | 1290 | -0.052 | [-0.131, +0.026] | 0.2743 |
| XAUUSD@M15 | 2580 | 2580 | -0.043 | [-0.099, +0.012] | 0.2017 |

Target before stop: 24% of events vs 26% baseline (excess -0.011, 90% CI [-0.025, +0.003]).
FDR: p 0.2017, BH q 0.4898 over 102 tests (every formation ever tested, the untested at p = 1).
Detected on 2580 bars of 261868; 2580 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 3.0 ATR, closed at the horizon), after costs: 2580 trades, E -0.239R, 90% CI [-0.289, -0.189], PF 0.71, total -616.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 2580 | -616.7 | 0.714 | 0 | ok |

_Run time 227 s._
