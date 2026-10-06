# btc_20d_momentum · NEEDS_MORE_DATA

Bitcoin's 4-week trend continues for two more weeks (continuation). Claim: with the detected side, 1.0 ATR within 8d.
Tracks: BTCUSD × H4. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 0 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 0 | 0 | - | - | - |

Target before stop: - of events vs - baseline (excess -, 90% CI -).
FDR: p -, BH q - over 101 tests (every formation ever tested, the untested at p = 1).
Detected on 0 bars of 15282; 0 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 9 s._
