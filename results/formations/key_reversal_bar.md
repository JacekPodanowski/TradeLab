# key_reversal_bar · NEEDS_MORE_DATA

Key reversal bar on H4 (reversal). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × H4. Tested 2026-09-30, period 2016-03 .. 2026-03 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.02 ATR, q 1.000

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 1730 | 1221 | +0.024 | [-0.072, +0.119] | 0.6267 |
| high | 548 | 451 | +0.080 | [-0.088, +0.248] | 0.3510 |
| low | 555 | 472 | -0.021 | [-0.193, +0.152] | 0.8123 |
| mid | 627 | 543 | +0.014 | [-0.127, +0.155] | 0.8457 |
| long | 755 | 629 | +0.022 | [-0.114, +0.159] | 0.7462 |
| short | 975 | 775 | +0.025 | [-0.102, +0.151] | 0.7023 |
| 1st half | 865 | 628 | +0.035 | [-0.108, +0.177] | 0.6336 |
| 2nd half | 865 | 593 | +0.013 | [-0.115, +0.141] | 0.8441 |
| BTCUSD@H4 | 184 | 183 | -0.167 | [-0.459, +0.125] | 0.2603 |
| EURUSD@H4 | 283 | 281 | +0.025 | [-0.194, +0.245] | 0.8203 |
| GBPUSD@H4 | 259 | 257 | +0.158 | [-0.073, +0.389] | 0.1787 |
| NAS100@H4 | 308 | 308 | +0.017 | [-0.178, +0.212] | 0.8632 |
| USDJPY@H4 | 218 | 217 | -0.048 | [-0.299, +0.202] | 0.7040 |
| XAUUSD@H4 | 236 | 235 | +0.147 | [-0.073, +0.367] | 0.1880 |
| XTIUSD@H4 | 242 | 242 | -0.025 | [-0.230, +0.181] | 0.8137 |

Reached 1.0 ATR: 53% of events vs 52% baseline (excess +0.012, 95% CI [-0.013, +0.037]).
FDR: p 0.6267, BH q 1.0000 over 34 tests (every formation ever tested, the untested at p = 1).
Detected on 1781 bars of 108317; 1730 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 78 s._
