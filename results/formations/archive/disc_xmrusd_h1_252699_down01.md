# disc_xmrusd_h1_252699_down01 · REJECTED

A steady rise of 1.8 ATR over 12 bars, before a 2-ATR move down within 6 bars (XMRUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XMRUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.10 < 0.1; as a trade -1.00R after costs on 1227

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 567 | 297 | +0.018 | [-0.061, +0.096] | 0.7074 |
| high | 187 | 106 | +0.089 | [-0.045, +0.223] | 0.2731 |
| low | 195 | 111 | -0.025 | [-0.154, +0.104] | 0.7460 |
| mid | 185 | 118 | -0.009 | [-0.147, +0.129] | 0.9170 |
| short | 567 | 297 | +0.018 | [-0.061, +0.096] | 0.7074 |
| 1st half | 283 | 146 | -0.013 | [-0.124, +0.099] | 0.8516 |
| 2nd half | 284 | 151 | +0.048 | [-0.063, +0.159] | 0.4727 |
| XMRUSD@H1 | 567 | 297 | +0.018 | [-0.061, +0.096] | 0.7074 |

Target before stop: 13% of events vs 15% baseline (excess -0.021, 90% CI [-0.044, +0.002]).
FDR: p 0.7074, BH q 1.0000 over 517 tests (every formation ever tested, the untested at p = 1).
Detected on 2339 bars of 11366; 567 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1227 trades, E -0.996R, 90% CI [-1.040, -0.951], PF 0.10, total -1221.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XMRUSD@H1 | 1227 | -1221.5 | 0.105 | 495 | 104 of 120 months without bars (2016-04 .. 2024-11) |

_Run time 1 s._
