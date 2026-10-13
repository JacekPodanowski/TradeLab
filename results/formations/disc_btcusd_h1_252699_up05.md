# disc_btcusd_h1_252699_up05 · REJECTED

A steady fall of 3.6 ATR over 12 bars, before a 2-ATR move up within 6 bars (BTCUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: BTCUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.06 R, 90% CI top -0.00 < 0.1; as a trade -0.27R after costs on 1762

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1079 | 889 | -0.060 | [-0.117, -0.003] | 0.0855 |
| high | 444 | 373 | -0.026 | [-0.117, +0.066] | 0.6454 |
| low | 348 | 310 | -0.176 | [-0.271, -0.080] | 0.0026 |
| mid | 287 | 260 | +0.027 | [-0.089, +0.142] | 0.7016 |
| long | 1079 | 889 | -0.060 | [-0.117, -0.003] | 0.0855 |
| 1st half | 539 | 443 | -0.082 | [-0.161, -0.004] | 0.0854 |
| 2nd half | 540 | 446 | -0.038 | [-0.122, +0.046] | 0.4574 |
| BTCUSD@H1 | 1079 | 889 | -0.060 | [-0.117, -0.003] | 0.0855 |

Target before stop: 15% of events vs 16% baseline (excess -0.015, 90% CI [-0.032, +0.002]).
FDR: p 0.0855, BH q 0.3827 over 341 tests (every formation ever tested, the untested at p = 1).
Detected on 3054 bars of 59557; 1079 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1762 trades, E -0.267R, 90% CI [-0.310, -0.224], PF 0.57, total -470.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H1 | 1762 | -470.2 | 0.567 | 6 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 4 s._
