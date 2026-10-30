# h_shallow_session_extreme_fade · REJECTED

Shallow early session extreme fade (reversal). Claim: against the detected side, 0.5 ATR within 30 bars.
Tracks: NAS100, US500 × M5, M15. Tested 2026-10-30, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.08 < 0.1; as a trade -0.23R after costs on 223

**Claim warning:** random bars reach the 0.5-ATR target first 66% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 213 | 159 | -0.012 | [-0.099, +0.075] | 0.8220 |
| high | 83 | 68 | -0.145 | [-0.286, -0.003] | 0.0926 |
| low | 67 | 52 | +0.044 | [-0.103, +0.191] | 0.6178 |
| mid | 63 | 53 | +0.103 | [-0.053, +0.260] | 0.2744 |
| long | 91 | 71 | +0.002 | [-0.137, +0.140] | 0.9847 |
| short | 122 | 88 | -0.022 | [-0.135, +0.091] | 0.7486 |
| 1st half | 106 | 77 | -0.015 | [-0.144, +0.113] | 0.8433 |
| 2nd half | 107 | 82 | -0.008 | [-0.128, +0.111] | 0.9071 |
| NAS100@M15 | 42 | 42 | -0.107 | [-0.301, +0.086] | 0.3558 |
| NAS100@M5 | 61 | 61 | -0.002 | [-0.156, +0.152] | 0.9836 |
| US500@M15 | 50 | 50 | +0.028 | [-0.140, +0.195] | 0.7822 |
| US500@M5 | 60 | 60 | +0.012 | [-0.143, +0.166] | 0.8992 |

Target before stop: 65% of events vs 66% baseline (excess -0.008, 90% CI [-0.065, +0.050]).
FDR: p 0.8220, BH q 1.0000 over 626 tests (every formation ever tested, the untested at p = 1).
Detected on 224 bars of 2062410; 213 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 223 trades, E -0.227R, 90% CI [-0.317, -0.138], PF 0.48, total -50.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 65 | -12.1 | 0.559 | 0 | ok |
| NAS100@M15 | 44 | -7.8 | 0.585 | 0 | ok |
| US500@M5 | 62 | -21.9 | 0.288 | 1 | ok |
| US500@M15 | 52 | -8.8 | 0.573 | 0 | ok |

_Run time 39 s._
