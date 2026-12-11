# session_vwap_deviation_breakout · REJECTED

Session VWAP deviation breakout (BankNifty-style) (breakout). Claim: with the detected side, 1.0 ATR within 20 bars.
Tracks: NAS100, US500 × M15. Tested 2026-11-05, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.14R after costs on 7933

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 4763 | 2222 | -0.002 | [-0.030, +0.027] | 0.9279 |
| high | 1824 | 1028 | -0.037 | [-0.082, +0.009] | 0.1824 |
| low | 1524 | 887 | +0.018 | [-0.027, +0.064] | 0.5077 |
| mid | 1415 | 966 | +0.022 | [-0.030, +0.075] | 0.4851 |
| long | 2183 | 1358 | +0.006 | [-0.034, +0.046] | 0.8080 |
| short | 2580 | 1519 | -0.008 | [-0.047, +0.031] | 0.7409 |
| 1st half | 2381 | 1107 | -0.008 | [-0.047, +0.031] | 0.7269 |
| 2nd half | 2382 | 1115 | +0.005 | [-0.036, +0.046] | 0.8360 |
| NAS100@M15 | 2427 | 2002 | +0.005 | [-0.030, +0.039] | 0.8267 |
| US500@M15 | 2336 | 1932 | -0.008 | [-0.042, +0.026] | 0.7048 |

Target before stop: 50% of events vs 49% baseline (excess +0.003, 90% CI [-0.011, +0.017]).
FDR: p 0.9279, BH q 1.0000 over 646 tests (every formation ever tested, the untested at p = 1).
Detected on 8444 bars of 518793; 4763 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 7933 trades, E -0.144R, 90% CI [-0.166, -0.123], PF 0.73, total -1145.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 4178 | -336.6 | 0.843 | 1 | ok |
| US500@M15 | 3755 | -808.7 | 0.622 | 10 | ok |

_Run time 22 s._
