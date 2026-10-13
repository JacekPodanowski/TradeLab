# crypto_fear_extreme_fear_rebound · NEEDS_MORE_DATA

Bitcoin and Ether rise in the month after the crypto fear index reads extreme fear (timing). Claim: with the detected side, 2.0 ATR within 28d.
Tracks: BTCUSD, ETHUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 82 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 82 | 41 | -0.336 | [-0.661, -0.010] | 0.0902 |
| high | 24 | 15 | -0.710 | [-1.111, -0.309] | 0.0076 |
| low | 42 | 27 | -0.131 | [-0.659, +0.397] | 0.6757 |
| mid | 16 | 15 | -0.312 | [-0.875, +0.251] | 0.3452 |
| long | 82 | 41 | -0.336 | [-0.661, -0.010] | 0.0902 |
| 1st half | 40 | 20 | -0.182 | [-0.693, +0.329] | 0.5448 |
| 2nd half | 42 | 21 | -0.482 | [-0.921, -0.043] | 0.0728 |
| BTCUSD@H4 | 41 | 41 | -0.322 | [-0.675, +0.032] | 0.1335 |
| ETHUSD@H4 | 41 | 41 | -0.350 | [-0.698, -0.002] | 0.0980 |

Target before stop: 24% of events vs 35% baseline (excess -0.108, 90% CI [-0.214, -0.002]).
FDR: p 0.0902, BH q - over 527 tests (every formation ever tested, the untested at p = 1).
Detected on 838 bars of 30160; 82 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 5 s._
