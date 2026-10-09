# double_bottom · NEEDS_MORE_DATA

Double bottom (reversal). Claim: with the detected side, 2.5 ATR within 40 bars.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD, NAS100, US500, BTCUSD, XTIUSD × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 0 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 0 | 0 | - | - | - |

Target before stop: - of events vs - baseline (excess -, 90% CI -).
FDR: p -, BH q - over 150 tests (every formation ever tested, the untested at p = 1).
Detected on 0 bars of 644341; 0 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 195 s._
