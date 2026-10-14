# fear_index_extreme_greed_pullback · NEEDS_MORE_DATA

US stocks fall in the month after CNN's fear index closes in extreme greed (timing). Claim: with the detected side, 2.0 ATR within 28d.
Tracks: US500, NAS100 × H4. Tested 2026-10-14, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 20 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 20 | 10 | +0.685 | [-0.201, +1.572] | 0.1902 |
| high | 3 | 3 | +2.100 | [+2.100, +2.100] | 0.0000 |
| low | 11 | 6 | +0.087 | [-1.089, +1.264] | 0.8870 |
| mid | 6 | 5 | +1.075 | [-0.684, +2.834] | 0.2627 |
| short | 20 | 10 | +0.685 | [-0.201, +1.572] | 0.1902 |
| 1st half | 10 | 5 | +0.981 | [-0.586, +2.548] | 0.2530 |
| 2nd half | 10 | 5 | +0.390 | [-1.070, +1.850] | 0.5995 |
| NAS100@H4 | 10 | 10 | +0.710 | [-0.171, +1.592] | 0.1735 |
| US500@H4 | 10 | 10 | +0.661 | [-0.232, +1.553] | 0.2081 |

Target before stop: 50% of events vs 27% baseline (excess +0.231, 90% CI [-0.064, +0.527]).
FDR: p 0.1902, BH q - over 544 tests (every formation ever tested, the untested at p = 1).
Detected on 160 bars of 34177; 20 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 7 s._
