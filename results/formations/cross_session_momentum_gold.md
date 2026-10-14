# cross_session_momentum_gold · REJECTED

Gold/silver session momentum continuing into the Asian session (continuation). Claim: with the detected side, 0.5 ATR within 16 bars.
Tracks: XAUUSD, XAGUSD × M30. Tested 2026-10-14, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.33R after costs on 3961

**Claim warning:** random bars reach the 0.5-ATR target first 67% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 4120 | 2064 | -0.005 | [-0.025, +0.016] | 0.7084 |
| high | 1233 | 802 | +0.022 | [-0.014, +0.058] | 0.3202 |
| low | 1683 | 1039 | -0.022 | [-0.054, +0.009] | 0.2430 |
| mid | 1204 | 903 | -0.007 | [-0.042, +0.028] | 0.7372 |
| long | 2120 | 1270 | +0.002 | [-0.027, +0.031] | 0.9115 |
| short | 2000 | 1211 | -0.012 | [-0.042, +0.019] | 0.5288 |
| 1st half | 2059 | 1033 | +0.008 | [-0.022, +0.038] | 0.6552 |
| 2nd half | 2061 | 1031 | -0.017 | [-0.046, +0.011] | 0.3169 |
| XAGUSD@M30 | 2057 | 2057 | -0.020 | [-0.046, +0.006] | 0.1982 |
| XAUUSD@M30 | 2063 | 2063 | +0.011 | [-0.014, +0.036] | 0.4809 |

Target before stop: 67% of events vs 67% baseline (excess -0.004, 90% CI [-0.017, +0.010]).
FDR: p 0.7084, BH q 1.0000 over 535 tests (every formation ever tested, the untested at p = 1).
Detected on 4120 bars of 261878; 4120 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 3961 trades, E -0.329R, 90% CI [-0.349, -0.309], PF 0.34, total -1302.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M30 | 2064 | -241.0 | 0.682 | 0 | ok |
| XAGUSD@M30 | 1897 | -1061.3 | 0.12 | 161 | ok |

_Run time 15 s._
