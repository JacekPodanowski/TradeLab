# index_daily_band_break_fade · REJECTED

Equity indices fade a break of the daily Keltner band (reversal). Claim: with the detected side, 1.5 ATR within 30 bars.
Tracks: NAS100, US500, GER40, UK100, JP225 × H4. Tested 2026-10-15, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.08 R, 90% CI top +0.01 < 0.1; as a trade -0.09R after costs on 1426

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 612 | 451 | -0.076 | [-0.166, +0.013] | 0.1616 |
| high | 292 | 210 | -0.086 | [-0.217, +0.045] | 0.2773 |
| low | 168 | 152 | -0.022 | [-0.183, +0.139] | 0.8220 |
| mid | 152 | 125 | -0.117 | [-0.280, +0.047] | 0.2404 |
| long | 252 | 168 | -0.038 | [-0.182, +0.107] | 0.6667 |
| short | 360 | 287 | -0.103 | [-0.217, +0.012] | 0.1388 |
| 1st half | 306 | 224 | -0.168 | [-0.290, -0.046] | 0.0241 |
| 2nd half | 306 | 228 | +0.016 | [-0.115, +0.147] | 0.8400 |
| GER40@H4 | 122 | 122 | -0.017 | [-0.200, +0.166] | 0.8775 |
| JP225@H4 | 116 | 116 | -0.198 | [-0.390, -0.006] | 0.0904 |
| NAS100@H4 | 130 | 130 | -0.106 | [-0.279, +0.067] | 0.3125 |
| UK100@H4 | 111 | 111 | -0.167 | [-0.358, +0.025] | 0.1510 |
| US500@H4 | 133 | 133 | +0.081 | [-0.096, +0.258] | 0.4505 |

Target before stop: 37% of events vs 40% baseline (excess -0.030, 90% CI [-0.066, +0.005]).
FDR: p 0.1616, BH q 0.5762 over 560 tests (every formation ever tested, the untested at p = 1).
Detected on 1517 bars of 85028; 612 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 1426 trades, E -0.091R, 90% CI [-0.155, -0.028], PF 0.86, total -130.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H4 | 351 | -14.0 | 0.936 | 2 | ok |
| US500@H4 | 321 | -14.7 | 0.924 | 3 | ok |
| GER40@H4 | 265 | -23.6 | 0.86 | 1 | ok |
| UK100@H4 | 234 | -25.0 | 0.835 | 0 | ok |
| JP225@H4 | 255 | -53.0 | 0.7 | 0 | ok |

_Run time 32 s._
