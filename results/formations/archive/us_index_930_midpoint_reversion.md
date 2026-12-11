# us_index_930_midpoint_reversion · REJECTED

US index 09:30 candle midpoint mean reversion (reversal). Claim: against the detected side, 0.5 ATR within 2 bars.
Tracks: NAS100, US500 × M15. Tested 2026-11-06, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.03 < 0.1; as a trade -0.17R after costs on 14908

**Claim warning:** random bars reach the 0.5-ATR target first 65% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 8175 | 2579 | +0.013 | [-0.002, +0.028] | 0.1482 |
| high | 3332 | 1360 | +0.005 | [-0.018, +0.029] | 0.6946 |
| low | 2392 | 1067 | +0.010 | [-0.016, +0.036] | 0.5348 |
| mid | 2451 | 1337 | +0.026 | [+0.001, +0.051] | 0.0903 |
| long | 4227 | 2285 | +0.007 | [-0.014, +0.028] | 0.5903 |
| short | 3948 | 2188 | +0.019 | [-0.003, +0.041] | 0.1466 |
| 1st half | 4086 | 1286 | -0.014 | [-0.035, +0.008] | 0.2890 |
| 2nd half | 4089 | 1293 | +0.039 | [+0.019, +0.060] | 0.0014 |
| NAS100@M15 | 4072 | 2579 | +0.016 | [-0.002, +0.033] | 0.1516 |
| US500@M15 | 4103 | 2578 | +0.010 | [-0.008, +0.028] | 0.3456 |

Target before stop: 67% of events vs 65% baseline (excess +0.022, 90% CI [+0.012, +0.032]).
FDR: p 0.1482, BH q 0.5187 over 651 tests (every formation ever tested, the untested at p = 1).
Detected on 15429 bars of 518793; 8175 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 14908 trades, E -0.172R, 90% CI [-0.184, -0.160], PF 0.56, total -2562.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 7512 | -839.5 | 0.692 | 30 | ok |
| US500@M15 | 7396 | -1722.8 | 0.441 | 48 | ok |

_Run time 17 s._
