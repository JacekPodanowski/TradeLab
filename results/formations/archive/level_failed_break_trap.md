# level_failed_break_trap · REJECTED

A close beyond a thrice-touched level, reclaimed on the next bar, reverses (reversal). Claim: with the detected side, 1.5 ATR within 20 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × H1, H4. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.04 < 0.1; as a trade -0.11R after costs on 6911

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 6187 | 2179 | +0.014 | [-0.011, +0.039] | 0.3632 |
| high | 2033 | 1108 | +0.017 | [-0.028, +0.062] | 0.5436 |
| low | 2234 | 1136 | +0.041 | [+0.000, +0.081] | 0.0996 |
| mid | 1920 | 1176 | -0.020 | [-0.064, +0.025] | 0.4626 |
| long | 3127 | 1809 | +0.023 | [-0.014, +0.060] | 0.3041 |
| short | 3060 | 1806 | +0.005 | [-0.034, +0.043] | 0.8427 |
| 1st half | 3093 | 1135 | +0.042 | [+0.006, +0.079] | 0.0571 |
| 2nd half | 3094 | 1045 | -0.014 | [-0.049, +0.021] | 0.5033 |
| BTCUSD@H1 | 724 | 539 | -0.015 | [-0.084, +0.054] | 0.7159 |
| BTCUSD@H4 | 117 | 94 | -0.117 | [-0.298, +0.063] | 0.2832 |
| EURUSD@H1 | 794 | 591 | +0.024 | [-0.043, +0.091] | 0.5544 |
| EURUSD@H4 | 219 | 178 | -0.013 | [-0.153, +0.127] | 0.8771 |
| GBPUSD@H1 | 811 | 610 | +0.057 | [-0.011, +0.124] | 0.1649 |
| GBPUSD@H4 | 177 | 154 | +0.219 | [+0.071, +0.367] | 0.0154 |
| NAS100@H1 | 578 | 445 | -0.012 | [-0.094, +0.071] | 0.8188 |
| NAS100@H4 | 158 | 139 | -0.073 | [-0.230, +0.084] | 0.4443 |
| USDJPY@H1 | 799 | 596 | +0.043 | [-0.024, +0.111] | 0.2888 |
| USDJPY@H4 | 161 | 137 | +0.145 | [-0.010, +0.301] | 0.1244 |
| XAUUSD@H1 | 781 | 577 | -0.025 | [-0.094, +0.044] | 0.5472 |
| XAUUSD@H4 | 147 | 126 | +0.084 | [-0.080, +0.249] | 0.3982 |
| XTIUSD@H1 | 596 | 452 | -0.019 | [-0.104, +0.065] | 0.7062 |
| XTIUSD@H4 | 125 | 103 | -0.087 | [-0.271, +0.096] | 0.4303 |

Target before stop: 40% of events vs 39% baseline (excess +0.006, 90% CI [-0.004, +0.016]).
FDR: p 0.3632, BH q 0.6994 over 128 tests (every formation ever tested, the untested at p = 1).
Detected on 8956 bars of 559060; 6187 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 6911 trades, E -0.111R, 90% CI [-0.135, -0.086], PF 0.83, total -765.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 846 | -98.7 | 0.818 | 0 | ok |
| XAUUSD@H4 | 188 | +2.1 | 1.019 | 0 | ok |
| NAS100@H1 | 640 | -40.9 | 0.896 | 0 | ok |
| NAS100@H4 | 211 | -26.1 | 0.806 | 2 | ok |
| EURUSD@H1 | 849 | -102.0 | 0.817 | 1 | ok |
| EURUSD@H4 | 284 | -24.2 | 0.868 | 1 | ok |
| GBPUSD@H1 | 855 | -35.0 | 0.933 | 1 | ok |
| GBPUSD@H4 | 236 | +11.5 | 1.084 | 0 | ok |
| USDJPY@H1 | 866 | -65.6 | 0.881 | 1 | ok |
| USDJPY@H4 | 203 | -19.1 | 0.858 | 0 | ok |
| BTCUSD@H1 | 776 | -202.7 | 0.625 | 10 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 121 | -25.1 | 0.699 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 646 | -114.5 | 0.737 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 190 | -25.8 | 0.791 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 227 s._
