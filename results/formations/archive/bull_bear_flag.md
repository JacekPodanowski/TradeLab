# bull_bear_flag · REJECTED

Flag after an impulse (continuation) (continuation). Claim: with the detected side, 1.5 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × M15, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 ATR, 90% CI top +0.07 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 6405 | 2331 | +0.017 | [-0.036, +0.070] | 0.5937 |
| high | 2661 | 1421 | +0.032 | [-0.044, +0.109] | 0.4875 |
| low | 1841 | 1163 | +0.047 | [-0.062, +0.156] | 0.4792 |
| mid | 1903 | 1263 | -0.033 | [-0.123, +0.058] | 0.5509 |
| long | 3755 | 1888 | -0.036 | [-0.105, +0.034] | 0.3986 |
| short | 2650 | 1580 | +0.092 | [+0.010, +0.174] | 0.0643 |
| 1st half | 3201 | 1209 | -0.022 | [-0.098, +0.053] | 0.6253 |
| 2nd half | 3204 | 1122 | +0.057 | [-0.017, +0.131] | 0.2066 |
| BTCUSD@H1 | 200 | 199 | +0.234 | [-0.050, +0.517] | 0.1743 |
| BTCUSD@M15 | 488 | 442 | +0.015 | [-0.196, +0.226] | 0.9077 |
| EURUSD@H1 | 288 | 283 | -0.052 | [-0.270, +0.166] | 0.6951 |
| EURUSD@M15 | 618 | 565 | +0.014 | [-0.154, +0.182] | 0.8904 |
| GBPUSD@H1 | 280 | 278 | +0.158 | [-0.111, +0.427] | 0.3338 |
| GBPUSD@M15 | 588 | 553 | -0.049 | [-0.184, +0.086] | 0.5490 |
| NAS100@H1 | 433 | 433 | +0.100 | [-0.142, +0.341] | 0.4963 |
| NAS100@M15 | 815 | 715 | +0.056 | [-0.081, +0.193] | 0.5007 |
| USDJPY@H1 | 253 | 247 | -0.084 | [-0.339, +0.172] | 0.5885 |
| USDJPY@M15 | 618 | 566 | -0.041 | [-0.194, +0.113] | 0.6629 |
| XAUUSD@H1 | 249 | 246 | +0.042 | [-0.236, +0.320] | 0.8031 |
| XAUUSD@M15 | 630 | 578 | -0.075 | [-0.219, +0.069] | 0.3899 |
| XTIUSD@H1 | 318 | 318 | -0.222 | [-0.481, +0.037] | 0.1577 |
| XTIUSD@M15 | 627 | 565 | +0.178 | [+0.021, +0.335] | 0.0625 |

Reached 1.5 ATR: 41% of events vs 42% baseline (excess -0.006, 90% CI [-0.016, +0.004]).
FDR: p 0.5937, BH q 0.8494 over 54 tests (every formation ever tested, the untested at p = 1).
Detected on 7445 bars of 2133103; 6405 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 39 s._
