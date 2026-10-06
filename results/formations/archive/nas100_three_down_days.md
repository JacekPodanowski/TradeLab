# nas100_three_down_days · REJECTED

NAS100 after three down days, one of them a strong one (reversal). Claim: with the detected side, 0.5 ATR within 5d.
Tracks: NAS100 × M30. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.08 R, 90% CI top +0.03 < 0.1; as a trade -0.07R after costs on 155

**Claim warning:** random bars reach the 0.5-ATR target first 65% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 112 | 112 | -0.081 | [-0.192, +0.029] | 0.2260 |
| high | 39 | 39 | -0.007 | [-0.194, +0.179] | 0.9468 |
| low | 50 | 50 | +0.037 | [-0.120, +0.195] | 0.6945 |
| mid | 23 | 23 | -0.463 | [-0.720, -0.207] | 0.0052 |
| long | 112 | 112 | -0.081 | [-0.192, +0.029] | 0.2260 |
| 1st half | 56 | 56 | -0.109 | [-0.269, +0.050] | 0.2570 |
| 2nd half | 56 | 56 | -0.053 | [-0.210, +0.104] | 0.5741 |
| NAS100@M30 | 112 | 112 | -0.081 | [-0.192, +0.029] | 0.2260 |

Target before stop: 61% of events vs 65% baseline (excess -0.041, 90% CI [-0.118, +0.036]).
FDR: p 0.2260, BH q 0.5354 over 109 tests (every formation ever tested, the untested at p = 1).
Detected on 198 bars of 130166; 112 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 155 trades, E -0.072R, 90% CI [-0.164, +0.021], PF 0.79, total -11.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M30 | 155 | -11.1 | 0.794 | 0 | ok |

_Run time 13 s._
