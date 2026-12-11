# nas100_vix_band_reversion · REJECTED

VIX-band intraday mean reversion (Nasdaq-100) (reversal). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: NAS100 × M5. Tested 2026-11-06, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.09 R (q 0.027); the inverse nas100_vix_band_reversion_inverse: rejected

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1281 | 723 | -0.085 | [-0.129, -0.041] | 0.0015 |
| high | 675 | 410 | -0.065 | [-0.124, -0.006] | 0.0702 |
| low | 253 | 174 | -0.005 | [-0.112, +0.101] | 0.9330 |
| mid | 353 | 247 | -0.181 | [-0.263, -0.098] | 0.0004 |
| long | 654 | 354 | -0.140 | [-0.202, -0.079] | 0.0002 |
| short | 627 | 377 | -0.028 | [-0.090, +0.034] | 0.4570 |
| 1st half | 640 | 371 | -0.052 | [-0.117, +0.012] | 0.1842 |
| 2nd half | 641 | 353 | -0.118 | [-0.178, -0.059] | 0.0011 |
| NAS100@M5 | 1281 | 723 | -0.085 | [-0.129, -0.041] | 0.0015 |

Target before stop: 40% of events vs 43% baseline (excess -0.032, 90% CI [-0.054, -0.010]).
FDR: p 0.0015, BH q 0.0274 over 649 tests (every formation ever tested, the untested at p = 1).
Detected on 1677 bars of 778021; 1281 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [nas100_vix_band_reversion_inverse](nas100_vix_band_reversion_inverse.md) (rejected).

_Run time 13 s._
