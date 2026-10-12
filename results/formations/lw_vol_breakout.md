# lw_vol_breakout · NEEDS_MORE_DATA

Larry Williams volatility breakout - day open plus a fraction of yesterday's range (breakout). Claim: with the detected side, 3.0 ATR within 24h.
Tracks: XAUUSD × H1. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.09 R, q 0.189; as a trade -0.00R after costs on 2350

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 3.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1670 | 1549 | +0.088 | [+0.019, +0.156] | 0.0352 |
| high | 589 | 561 | +0.071 | [-0.042, +0.183] | 0.3003 |
| low | 587 | 557 | +0.109 | [-0.008, +0.227] | 0.1259 |
| mid | 494 | 482 | +0.082 | [-0.046, +0.209] | 0.2926 |
| long | 872 | 872 | +0.143 | [+0.046, +0.241] | 0.0156 |
| short | 798 | 798 | +0.027 | [-0.070, +0.123] | 0.6487 |
| 1st half | 835 | 770 | +0.128 | [+0.030, +0.226] | 0.0311 |
| 2nd half | 835 | 779 | +0.047 | [-0.049, +0.142] | 0.4220 |
| XAUUSD@H1 | 1670 | 1549 | +0.088 | [+0.019, +0.156] | 0.0352 |

Target before stop: 24% of events vs 21% baseline (excess +0.030, 90% CI [+0.013, +0.047]).
FDR: p 0.0352, BH q 0.1890 over 263 tests (every formation ever tested, the untested at p = 1).
Detected on 2661 bars of 65510; 1670 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 3.0 ATR, closed at the horizon), after costs: 2350 trades, E -0.002R, 90% CI [-0.059, +0.054], PF 1.00, total -5.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 2350 | -5.2 | 0.997 | 1 | ok |

_Run time 7 s._
