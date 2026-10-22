# eu_close_selloff_continuation · NEEDS_MORE_DATA

European-close sell-off continues into the US afternoon (continuation). Claim: with the detected side, 1.0 ATR within 18 bars.
Tracks: NAS100, US500 × M15. Tested 2026-10-22, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: edge +0.20 R (q 0.040), +0.05R/trade, CI spans 0

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 312 | 238 | +0.199 | [+0.093, +0.306] | 0.0022 |
| high | 221 | 170 | +0.215 | [+0.087, +0.342] | 0.0058 |
| low | 17 | 16 | +0.115 | [-0.345, +0.575] | 0.6669 |
| mid | 74 | 60 | +0.173 | [-0.043, +0.388] | 0.1851 |
| short | 312 | 238 | +0.199 | [+0.093, +0.306] | 0.0022 |
| 1st half | 156 | 118 | +0.186 | [+0.037, +0.336] | 0.0412 |
| 2nd half | 156 | 120 | +0.212 | [+0.059, +0.365] | 0.0232 |
| NAS100@M15 | 210 | 210 | +0.195 | [+0.082, +0.308] | 0.0047 |
| US500@M15 | 102 | 102 | +0.207 | [+0.044, +0.370] | 0.0371 |

Target before stop: 58% of events vs 48% baseline (excess +0.101, 90% CI [+0.048, +0.154]).
FDR: p 0.0022, BH q 0.0399 over 596 tests (every formation ever tested, the untested at p = 1).
Detected on 518 bars of 518815; 312 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 396 trades, E +0.051R, 90% CI [-0.046, +0.148], PF 1.11, total +20.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 266 | +22.9 | 1.191 | 0 | ok |
| US500@M15 | 130 | -2.7 | 0.958 | 0 | ok |

_Run time 12 s._
