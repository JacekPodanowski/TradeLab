# key_reversal_bar · REJECTED

Key reversal bar on H4 (reversal). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × H4. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 ATR, 90% CI top +0.10 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1511 | 1068 | +0.010 | [-0.076, +0.097] | 0.8460 |
| high | 475 | 399 | +0.094 | [-0.063, +0.252] | 0.3248 |
| low | 610 | 499 | -0.015 | [-0.146, +0.115] | 0.8480 |
| mid | 426 | 381 | -0.047 | [-0.194, +0.100] | 0.5969 |
| long | 659 | 546 | +0.010 | [-0.114, +0.134] | 0.8956 |
| short | 852 | 679 | +0.010 | [-0.104, +0.125] | 0.8804 |
| 1st half | 754 | 545 | +0.057 | [-0.074, +0.188] | 0.4718 |
| 2nd half | 757 | 523 | -0.037 | [-0.150, +0.077] | 0.5949 |
| BTCUSD@H4 | 183 | 182 | -0.158 | [-0.406, +0.090] | 0.2925 |
| EURUSD@H4 | 245 | 244 | -0.018 | [-0.216, +0.179] | 0.8775 |
| GBPUSD@H4 | 228 | 226 | +0.132 | [-0.073, +0.337] | 0.2877 |
| NAS100@H4 | 263 | 263 | +0.035 | [-0.146, +0.217] | 0.7480 |
| USDJPY@H4 | 184 | 183 | -0.072 | [-0.305, +0.162] | 0.6112 |
| XAUUSD@H4 | 203 | 202 | +0.169 | [-0.037, +0.375] | 0.1759 |
| XTIUSD@H4 | 205 | 205 | -0.057 | [-0.241, +0.128] | 0.6131 |

Reached 1.0 ATR: 53% of events vs 52% baseline (excess +0.012, 90% CI [-0.011, +0.034]).
FDR: p 0.8460, BH q 0.9537 over 62 tests (every formation ever tested, the untested at p = 1).
Detected on 1555 bars of 109295; 1511 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 44 s._
