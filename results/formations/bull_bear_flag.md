# bull_bear_flag · REJECTED

Flag after an impulse (continuation) (continuation). Claim: with the detected side, 1.5 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × M15, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 ATR, 95% CI top +0.08 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 6410 | 2331 | +0.016 | [-0.047, +0.079] | 0.6182 |
| high | 2516 | 1380 | -0.047 | [-0.139, +0.046] | 0.3227 |
| low | 1755 | 1123 | +0.155 | [+0.018, +0.292] | 0.0268 |
| mid | 2139 | 1365 | -0.024 | [-0.122, +0.074] | 0.6279 |
| long | 3756 | 1888 | -0.033 | [-0.116, +0.049] | 0.4302 |
| short | 2654 | 1582 | +0.086 | [-0.012, +0.183] | 0.0844 |
| 1st half | 3205 | 1209 | -0.024 | [-0.115, +0.066] | 0.5947 |
| 2nd half | 3205 | 1123 | +0.056 | [-0.031, +0.144] | 0.2067 |
| BTCUSD@H1 | 201 | 200 | +0.237 | [-0.098, +0.571] | 0.1644 |
| BTCUSD@M15 | 489 | 443 | -0.000 | [-0.251, +0.250] | 0.9981 |
| EURUSD@H1 | 288 | 283 | -0.051 | [-0.310, +0.208] | 0.6991 |
| EURUSD@M15 | 618 | 565 | +0.023 | [-0.174, +0.221] | 0.8161 |
| GBPUSD@H1 | 280 | 278 | +0.149 | [-0.172, +0.470] | 0.3619 |
| GBPUSD@M15 | 588 | 553 | -0.055 | [-0.216, +0.106] | 0.5055 |
| NAS100@H1 | 433 | 433 | +0.070 | [-0.219, +0.360] | 0.6325 |
| NAS100@M15 | 815 | 715 | +0.065 | [-0.097, +0.227] | 0.4302 |
| USDJPY@H1 | 253 | 247 | -0.082 | [-0.387, +0.222] | 0.5949 |
| USDJPY@M15 | 618 | 566 | -0.029 | [-0.212, +0.155] | 0.7595 |
| XAUUSD@H1 | 249 | 246 | +0.033 | [-0.299, +0.364] | 0.8460 |
| XAUUSD@M15 | 630 | 578 | -0.065 | [-0.238, +0.107] | 0.4586 |
| XTIUSD@H1 | 320 | 320 | -0.218 | [-0.527, +0.090] | 0.1653 |
| XTIUSD@M15 | 628 | 566 | +0.164 | [-0.022, +0.351] | 0.0836 |

Reached 1.5 ATR: 41% of events vs 42% baseline (excess -0.007, 95% CI [-0.019, +0.005]).
FDR: p 0.6182, BH q 1.0000 over 41 tests (every formation ever tested, the untested at p = 1).
Detected on 7450 bars of 2133103; 6410 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 53 s._
