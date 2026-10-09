# cp_broadening_top · NEEDS_MORE_DATA

Broadening top (megaphone) after an uptrend (chart-pattern catalogue, #13) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 37 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 37 | 34 | +0.303 | [+0.026, +0.580] | 0.0731 |
| high | 21 | 19 | +0.061 | [-0.328, +0.451] | 0.7877 |
| low | 8 | 8 | +0.501 | [-0.116, +1.118] | 0.1680 |
| mid | 8 | 8 | +0.740 | [+0.279, +1.200] | 0.0188 |
| short | 37 | 34 | +0.303 | [+0.026, +0.580] | 0.0731 |
| 1st half | 18 | 17 | +0.332 | [-0.077, +0.742] | 0.1759 |
| 2nd half | 19 | 17 | +0.275 | [-0.132, +0.683] | 0.2557 |
| BTCUSD@H1 | 4 | 4 | +0.478 | [-0.699, +1.655] | 0.4096 |
| EURUSD@H1 | 2 | 2 | -0.025 | [-6.243, +6.192] | 0.9836 |
| EURUSD@H4 | 1 | 1 | -1.069 | - | - |
| GBPUSD@H1 | 1 | 1 | +1.018 | - | - |
| GBPUSD@H4 | 1 | 1 | +0.955 | - | - |
| GER40@H1 | 2 | 2 | -0.012 | [-6.008, +5.985] | 0.9922 |
| NAS100@H1 | 8 | 8 | -0.233 | [-0.924, +0.458] | 0.5433 |
| NAS100@H4 | 1 | 1 | +0.983 | - | - |
| US500@H1 | 5 | 5 | +0.644 | [-0.193, +1.481] | 0.1764 |
| US500@H4 | 1 | 1 | +1.068 | - | - |
| USDJPY@H1 | 6 | 6 | +0.350 | [-0.497, +1.196] | 0.4430 |
| XAUUSD@H1 | 3 | 3 | +0.341 | [-1.649, +2.330] | 0.6664 |
| XTIUSD@H1 | 2 | 2 | +0.973 | [+0.879, +1.066] | 0.0097 |

Target before stop: 65% of events vs 48% baseline (excess +0.169, 90% CI [+0.030, +0.309]).
FDR: p 0.0731, BH q - over 190 tests (every formation ever tested, the untested at p = 1).
Detected on 37 bars of 721882; 37 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 390 s._
