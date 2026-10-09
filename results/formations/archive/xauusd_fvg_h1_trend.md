# xauusd_fvg_h1_trend · REJECTED

XAUUSD M15 fair-value-gap in the H1 EMA50/200 trend, London/NY windows (reversal). Claim: with the detected side, 1.0 ATR within 30 bars.
Tracks: XAUUSD × M15. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.04 < 0.1; as a trade -0.16R after costs on 7040

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2788 | 2436 | +0.013 | [-0.018, +0.044] | 0.4910 |
| high | 971 | 878 | +0.004 | [-0.048, +0.057] | 0.8882 |
| low | 957 | 898 | +0.017 | [-0.036, +0.070] | 0.5923 |
| mid | 860 | 807 | +0.018 | [-0.039, +0.074] | 0.6033 |
| long | 1639 | 1450 | +0.002 | [-0.038, +0.042] | 0.9317 |
| short | 1149 | 1035 | +0.028 | [-0.020, +0.077] | 0.3330 |
| 1st half | 1394 | 1218 | +0.014 | [-0.030, +0.058] | 0.5999 |
| 2nd half | 1394 | 1218 | +0.012 | [-0.032, +0.056] | 0.6535 |
| XAUUSD@M15 | 2788 | 2436 | +0.013 | [-0.018, +0.044] | 0.4910 |

Target before stop: 50% of events vs 50% baseline (excess +0.006, 90% CI [-0.010, +0.021]).
FDR: p 0.4910, BH q 0.8381 over 203 tests (every formation ever tested, the untested at p = 1).
Detected on 8173 bars of 261868; 2788 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 7040 trades, E -0.165R, 90% CI [-0.184, -0.146], PF 0.71, total -1159.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 7040 | -1159.2 | 0.707 | 8 | ok |

_Run time 34 s._
