# crypto_21utc_up_tilt · REJECTED

Crypto 21:00 UTC up-tilt (timing) (timing). Claim: with the detected side, 0.5 ATR within 2 bars.
Tracks: BTCUSD, ETHUSD, SOLUSD, XRPUSD × H1. Tested 2026-11-08, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.32R after costs on 12288

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 13583 | 2290 | +0.001 | [-0.010, +0.011] | 0.9289 |
| high | 4673 | 1228 | -0.002 | [-0.019, +0.014] | 0.8107 |
| low | 4871 | 1281 | +0.001 | [-0.018, +0.019] | 0.9517 |
| mid | 4039 | 1375 | +0.004 | [-0.015, +0.022] | 0.7297 |
| long | 7131 | 2284 | +0.007 | [-0.009, +0.022] | 0.4790 |
| short | 6452 | 2146 | -0.006 | [-0.022, +0.009] | 0.5190 |
| 1st half | 6790 | 1423 | -0.027 | [-0.043, -0.011] | 0.0053 |
| 2nd half | 6793 | 868 | +0.028 | [+0.014, +0.042] | 0.0011 |
| BTCUSD@H1 | 4203 | 2282 | +0.006 | [-0.011, +0.023] | 0.5698 |
| ETHUSD@H1 | 4096 | 2216 | +0.004 | [-0.012, +0.020] | 0.7097 |
| SOLUSD@H1 | 2114 | 1059 | -0.010 | [-0.033, +0.013] | 0.4645 |
| XRPUSD@H1 | 3170 | 1587 | -0.003 | [-0.022, +0.016] | 0.7798 |

Target before stop: 54% of events vs 54% baseline (excess -0.001, 90% CI [-0.009, +0.008]).
FDR: p 0.9289, BH q 1.0000 over 654 tests (every formation ever tested, the untested at p = 1).
Detected on 13583 bars of 206178; 13583 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 12288 trades, E -0.317R, 90% CI [-0.330, -0.304], PF 0.32, total -3889.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H1 | 3998 | -717.6 | 0.517 | 241 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H1 | 3718 | -790.2 | 0.49 | 413 | 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| SOLUSD@H1 | 1878 | -899.7 | 0.146 | 277 | 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03) |
| XRPUSD@H1 | 2694 | -1482.3 | 0.099 | 515 | 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 12 s._
