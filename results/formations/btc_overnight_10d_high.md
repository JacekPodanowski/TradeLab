# btc_overnight_10d_high · REJECTED

BTCUSD on a 10-day high, held over the US night (Mon, Tue, Fri closes) (timing). Claim: with the detected side, 0.3 ATR within 17h.
Tracks: BTCUSD × H1. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.09R after costs on 267

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.3 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 266 | 266 | -0.001 | [-0.035, +0.033] | 0.9550 |
| high | 106 | 106 | +0.007 | [-0.048, +0.061] | 0.8380 |
| low | 118 | 118 | +0.004 | [-0.047, +0.054] | 0.8974 |
| mid | 42 | 42 | -0.035 | [-0.128, +0.057] | 0.5226 |
| long | 266 | 266 | -0.001 | [-0.035, +0.033] | 0.9550 |
| 1st half | 133 | 133 | +0.039 | [-0.010, +0.088] | 0.1922 |
| 2nd half | 133 | 133 | -0.041 | [-0.088, +0.006] | 0.1518 |
| BTCUSD@H1 | 266 | 266 | -0.001 | [-0.035, +0.033] | 0.9550 |

Target before stop: 43% of events vs 42% baseline (excess +0.007, 90% CI [-0.043, +0.058]).
FDR: p 0.9550, BH q 0.9936 over 103 tests (every formation ever tested, the untested at p = 1).
Detected on 266 bars of 59557; 266 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.3 ATR, closed at the horizon), after costs: 267 trades, E -0.086R, 90% CI [-0.126, -0.045], PF 0.56, total -22.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H1 | 267 | -22.8 | 0.56 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 502 s._
