# cp_vertical_run_up · REJECTED

Vertical run up ends (chart-pattern catalogue, #68) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.05 R (q 0.003); the inverse cp_vertical_run_up_inverse: rejected

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 6664 | 2275 | -0.049 | [-0.070, -0.028] | 0.0002 |
| high | 2337 | 1234 | -0.041 | [-0.076, -0.005] | 0.0574 |
| low | 2345 | 1293 | -0.050 | [-0.086, -0.013] | 0.0240 |
| mid | 1982 | 1248 | -0.058 | [-0.095, -0.020] | 0.0110 |
| short | 6664 | 2275 | -0.049 | [-0.070, -0.028] | 0.0002 |
| 1st half | 3331 | 1193 | -0.064 | [-0.094, -0.034] | 0.0005 |
| 2nd half | 3333 | 1083 | -0.034 | [-0.064, -0.004] | 0.0616 |
| BTCUSD@H1 | 474 | 474 | -0.157 | [-0.230, -0.083] | 0.0005 |
| BTCUSD@H4 | 189 | 189 | -0.139 | [-0.249, -0.029] | 0.0387 |
| EURUSD@H1 | 564 | 564 | -0.034 | [-0.102, +0.034] | 0.4138 |
| EURUSD@H4 | 166 | 166 | -0.020 | [-0.144, +0.105] | 0.7939 |
| GBPUSD@H1 | 585 | 585 | -0.017 | [-0.083, +0.049] | 0.6708 |
| GBPUSD@H4 | 157 | 157 | +0.023 | [-0.102, +0.148] | 0.7629 |
| GER40@H1 | 568 | 568 | -0.072 | [-0.139, -0.004] | 0.0797 |
| GER40@H4 | 185 | 185 | +0.044 | [-0.069, +0.156] | 0.5229 |
| NAS100@H1 | 584 | 584 | -0.020 | [-0.087, +0.047] | 0.6223 |
| NAS100@H4 | 191 | 191 | +0.038 | [-0.076, +0.152] | 0.5865 |
| US500@H1 | 587 | 587 | -0.039 | [-0.105, +0.028] | 0.3401 |
| US500@H4 | 181 | 181 | -0.089 | [-0.204, +0.026] | 0.2013 |
| USDJPY@H1 | 612 | 612 | -0.049 | [-0.114, +0.016] | 0.2137 |
| USDJPY@H4 | 174 | 174 | -0.120 | [-0.236, -0.004] | 0.0887 |
| XAUUSD@H1 | 579 | 579 | -0.063 | [-0.129, +0.004] | 0.1214 |
| XAUUSD@H4 | 188 | 188 | +0.002 | [-0.109, +0.113] | 0.9794 |
| XTIUSD@H1 | 540 | 540 | -0.038 | [-0.108, +0.032] | 0.3760 |
| XTIUSD@H4 | 140 | 140 | -0.099 | [-0.230, +0.032] | 0.2123 |

Target before stop: 43% of events vs 46% baseline (excess -0.027, 90% CI [-0.038, -0.016]).
FDR: p 0.0002, BH q 0.0032 over 202 tests (every formation ever tested, the untested at p = 1).
Detected on 7670 bars of 721882; 6664 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [cp_vertical_run_up_inverse](cp_vertical_run_up_inverse.md) (rejected).

_Run time 362 s._
