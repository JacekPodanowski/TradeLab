# disc_xauusd_h4_252699_down02 · REJECTED

A steady rise of 2.4 ATR over 12 bars, before a 2-ATR move down within 6 bars (XAUUSD H4) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAUUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.06 < 0.1; as a trade -0.12R after costs on 1669

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 916 | 916 | -0.007 | [-0.072, +0.058] | 0.8635 |
| high | 268 | 268 | -0.063 | [-0.178, +0.052] | 0.3677 |
| low | 388 | 388 | -0.002 | [-0.106, +0.102] | 0.9754 |
| mid | 260 | 260 | +0.044 | [-0.075, +0.163] | 0.5415 |
| short | 916 | 916 | -0.007 | [-0.072, +0.058] | 0.8635 |
| 1st half | 458 | 458 | -0.072 | [-0.161, +0.017] | 0.1829 |
| 2nd half | 458 | 458 | +0.058 | [-0.036, +0.153] | 0.3111 |
| XAUUSD@H4 | 916 | 916 | -0.007 | [-0.072, +0.058] | 0.8635 |

Target before stop: 18% of events vs 19% baseline (excess -0.003, 90% CI [-0.024, +0.018]).
FDR: p 0.8635, BH q 1.0000 over 361 tests (every formation ever tested, the untested at p = 1).
Detected on 3917 bars of 17140; 916 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1669 trades, E -0.120R, 90% CI [-0.169, -0.072], PF 0.80, total -201.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H4 | 1669 | -201.0 | 0.797 | 2 | ok |

_Run time 6 s._
