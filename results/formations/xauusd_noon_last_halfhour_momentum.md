# xauusd_noon_last_halfhour_momentum · REJECTED

Gold noon half-hour predicts the US-close half-hour (continuation). Claim: with the detected side, 0.5 ATR within 8 bars.
Tracks: XAUUSD × M30. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.03 < 0.1; as a trade -0.10R after costs on 3758

**Claim warning:** random bars reach the 0.5-ATR target first 64% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3869 | 2580 | +0.017 | [+0.002, +0.032] | 0.0559 |
| high | 1353 | 921 | +0.021 | [-0.005, +0.047] | 0.1923 |
| low | 1334 | 916 | +0.022 | [-0.003, +0.046] | 0.1498 |
| mid | 1182 | 835 | +0.008 | [-0.020, +0.036] | 0.6380 |
| long | 1941 | 1941 | +0.005 | [-0.021, +0.031] | 0.7410 |
| short | 1928 | 1928 | +0.029 | [+0.004, +0.054] | 0.0581 |
| 1st half | 1934 | 1277 | +0.013 | [-0.008, +0.034] | 0.3077 |
| 2nd half | 1935 | 1303 | +0.021 | [+0.001, +0.042] | 0.0915 |
| XAUUSD@M30 | 3869 | 2580 | +0.017 | [+0.002, +0.032] | 0.0559 |

Target before stop: 65% of events vs 64% baseline (excess +0.009, 90% CI [-0.002, +0.019]).
FDR: p 0.0559, BH q 0.3386 over 412 tests (every formation ever tested, the untested at p = 1).
Detected on 5147 bars of 130966; 3869 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 3758 trades, E -0.100R, 90% CI [-0.119, -0.081], PF 0.72, total -376.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M30 | 3758 | -376.1 | 0.725 | 0 | ok |

_Run time 6 s._
