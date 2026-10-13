# disc_ethusd_h4_252699_down01 · REJECTED

A steady rise of 1.5 ATR over 12 bars, before a 2-ATR move down within 6 bars (ETHUSD H4) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: ETHUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.07 < 0.1; as a trade -0.23R after costs on 1819

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1191 | 1191 | +0.016 | [-0.042, +0.075] | 0.6482 |
| high | 388 | 388 | +0.133 | [+0.032, +0.234] | 0.0299 |
| low | 507 | 507 | -0.081 | [-0.171, +0.009] | 0.1392 |
| mid | 296 | 296 | +0.029 | [-0.089, +0.147] | 0.6850 |
| short | 1191 | 1191 | +0.016 | [-0.042, +0.075] | 0.6482 |
| 1st half | 595 | 595 | +0.025 | [-0.059, +0.110] | 0.6190 |
| 2nd half | 596 | 596 | +0.007 | [-0.074, +0.088] | 0.8879 |
| ETHUSD@H4 | 1191 | 1191 | +0.016 | [-0.042, +0.075] | 0.6482 |

Target before stop: 19% of events vs 20% baseline (excess -0.012, 90% CI [-0.031, +0.006]).
FDR: p 0.6482, BH q 0.9827 over 487 tests (every formation ever tested, the untested at p = 1).
Detected on 5299 bars of 14878; 1191 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1819 trades, E -0.226R, 90% CI [-0.276, -0.176], PF 0.66, total -410.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| ETHUSD@H4 | 1819 | -410.3 | 0.658 | 12 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |

_Run time 5 s._
