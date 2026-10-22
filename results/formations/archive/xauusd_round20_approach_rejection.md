# xauusd_round20_approach_rejection · REJECTED

Gold $20 round-number rejection, conditioned on approach direction (reversal). Claim: against the detected side, 0.1 ATR within 1 bars.
Tracks: XAUUSD × H1. Tested 2026-10-22, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.00 < 0.1; as a trade -0.06R after costs on 5907

**Claim warning:** random bars reach the 0.1-ATR target first 84% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.1 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 5953 | 1983 | -0.005 | [-0.011, +0.001] | 0.1669 |
| high | 2681 | 951 | -0.013 | [-0.022, -0.004] | 0.0184 |
| low | 1564 | 740 | +0.004 | [-0.008, +0.016] | 0.6127 |
| mid | 1708 | 846 | -0.001 | [-0.012, +0.011] | 0.9167 |
| long | 3115 | 1648 | -0.008 | [-0.016, +0.001] | 0.1561 |
| short | 2838 | 1578 | -0.003 | [-0.011, +0.006] | 0.6359 |
| 1st half | 2976 | 1151 | +0.002 | [-0.007, +0.010] | 0.7547 |
| 2nd half | 2977 | 833 | -0.012 | [-0.021, -0.003] | 0.0273 |
| XAUUSD@H1 | 5953 | 1983 | -0.005 | [-0.011, +0.001] | 0.1669 |

Target before stop: 84% of events vs 84% baseline (excess -0.006, 90% CI [-0.014, +0.001]).
FDR: p 0.1669, BH q - over 597 tests (every formation ever tested, the untested at p = 1).
Detected on 5953 bars of 65510; 5953 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.1 ATR, closed at the horizon), after costs: 5907 trades, E -0.064R, 90% CI [-0.070, -0.057], PF 0.45, total -375.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 5907 | -375.2 | 0.45 | 64 | ok |

_Run time 6 s._
