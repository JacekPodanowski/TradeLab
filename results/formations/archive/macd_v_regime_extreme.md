# macd_v_regime_extreme · REJECTED

MACD-V extreme against the 200-EMA regime (reversal). Claim: with the detected side, 1.0 ATR within 20 bars.
Tracks: US500, NAS100, GER40, XAUUSD, XTIUSD × M15, H1, H4. Tested 2026-10-17, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.04 < 0.1; as a trade -0.17R after costs on 8110

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 7627 | 2197 | +0.017 | [-0.004, +0.037] | 0.1796 |
| high | 3197 | 1246 | +0.002 | [-0.030, +0.034] | 0.9166 |
| low | 2168 | 1040 | +0.057 | [+0.018, +0.097] | 0.0154 |
| mid | 2262 | 1222 | -0.001 | [-0.038, +0.035] | 0.9539 |
| long | 5457 | 1809 | +0.002 | [-0.022, +0.026] | 0.8870 |
| short | 2170 | 1011 | +0.054 | [+0.016, +0.092] | 0.0199 |
| 1st half | 3813 | 1144 | +0.032 | [+0.004, +0.061] | 0.0631 |
| 2nd half | 3814 | 1054 | +0.001 | [-0.028, +0.031] | 0.9374 |
| GER40@H1 | 306 | 305 | -0.084 | [-0.180, +0.012] | 0.1516 |
| GER40@H4 | 57 | 57 | +0.027 | [-0.195, +0.249] | 0.8403 |
| GER40@M15 | 1207 | 1059 | +0.032 | [-0.016, +0.080] | 0.2665 |
| NAS100@H1 | 340 | 340 | -0.063 | [-0.152, +0.026] | 0.2404 |
| NAS100@H4 | 70 | 70 | -0.018 | [-0.218, +0.183] | 0.8837 |
| NAS100@M15 | 1214 | 1059 | +0.000 | [-0.048, +0.049] | 0.9963 |
| US500@H1 | 317 | 316 | -0.027 | [-0.123, +0.069] | 0.6403 |
| US500@H4 | 60 | 60 | +0.199 | [-0.010, +0.408] | 0.1173 |
| US500@M15 | 1261 | 1075 | +0.025 | [-0.020, +0.071] | 0.3627 |
| XAUUSD@H1 | 292 | 292 | +0.077 | [-0.019, +0.172] | 0.1874 |
| XAUUSD@H4 | 46 | 46 | +0.255 | [+0.013, +0.498] | 0.0838 |
| XAUUSD@M15 | 1105 | 967 | +0.020 | [-0.030, +0.070] | 0.5103 |
| XTIUSD@H1 | 254 | 254 | +0.051 | [-0.082, +0.184] | 0.5291 |
| XTIUSD@H4 | 48 | 48 | -0.176 | [-0.417, +0.066] | 0.2279 |
| XTIUSD@M15 | 1050 | 894 | +0.039 | [-0.012, +0.089] | 0.2129 |

Target before stop: 51% of events vs 50% baseline (excess +0.011, 90% CI [+0.001, +0.021]).
FDR: p 0.1796, BH q 0.5701 over 581 tests (every formation ever tested, the untested at p = 1).
Detected on 8688 bars of 1775840; 7627 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 8110 trades, E -0.169R, 90% CI [-0.188, -0.150], PF 0.69, total -1371.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@M15 | 1306 | -355.2 | 0.502 | 3 | ok |
| US500@H1 | 323 | -58.5 | 0.66 | 0 | ok |
| US500@H4 | 77 | +12.1 | 1.441 | 0 | ok |
| NAS100@M15 | 1266 | -193.1 | 0.711 | 4 | ok |
| NAS100@H1 | 364 | -42.9 | 0.775 | 1 | ok |
| NAS100@H4 | 86 | +2.3 | 1.059 | 0 | ok |
| GER40@M15 | 1261 | -167.1 | 0.747 | 5 | ok |
| GER40@H1 | 320 | -47.5 | 0.733 | 0 | ok |
| GER40@H4 | 65 | +4.5 | 1.16 | 0 | ok |
| XAUUSD@M15 | 1135 | -192.8 | 0.698 | 0 | ok |
| XAUUSD@H1 | 298 | +2.5 | 1.017 | 0 | ok |
| XAUUSD@H4 | 58 | +4.5 | 1.175 | 0 | ok |
| XTIUSD@M15 | 1199 | -303.3 | 0.586 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 290 | -26.2 | 0.838 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 62 | -11.4 | 0.685 | 4 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 241 s._
