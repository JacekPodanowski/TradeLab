# disc_usdjpy_h4_252699_up01 · REJECTED

A steady rise of 1.5 ATR over 12 bars, before a 2-ATR move up within 6 bars (USDJPY H4) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDJPY × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.08 < 0.1; as a trade +0.02R after costs on 1845

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1177 | 1177 | +0.027 | [-0.030, +0.084] | 0.4325 |
| high | 307 | 307 | +0.102 | [-0.002, +0.206] | 0.1059 |
| low | 539 | 539 | -0.019 | [-0.105, +0.068] | 0.7237 |
| mid | 331 | 331 | +0.032 | [-0.077, +0.141] | 0.6268 |
| long | 1177 | 1177 | +0.027 | [-0.030, +0.084] | 0.4325 |
| 1st half | 588 | 588 | -0.041 | [-0.121, +0.038] | 0.3938 |
| 2nd half | 589 | 589 | +0.095 | [+0.014, +0.177] | 0.0537 |
| USDJPY@H4 | 1177 | 1177 | +0.027 | [-0.030, +0.084] | 0.4325 |

Target before stop: 17% of events vs 18% baseline (excess -0.011, 90% CI [-0.029, +0.007]).
FDR: p 0.4325, BH q 0.8603 over 373 tests (every formation ever tested, the untested at p = 1).
Detected on 5644 bars of 17259; 1177 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1845 trades, E +0.021R, 90% CI [-0.024, +0.066], PF 1.04, total +39.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@H4 | 1845 | +39.0 | 1.04 | 2 | ok |

_Run time 5 s._
