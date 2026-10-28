# event_pre_holiday_pre · NEEDS_MORE_DATA

The drift into the last US trading day before a market closure (closes 16:00 New York) (timing). Claim: with the detected side, 2.0 ATR within 23h.
Tracks: US500, NAS100 × H1. Tested 2026-10-28, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.28 R, q 0.314; as a trade +0.08R after costs on 180

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 180 | 90 | +0.277 | [+0.039, +0.516] | 0.0567 |
| high | 54 | 31 | +0.453 | [+0.009, +0.896] | 0.0935 |
| low | 80 | 45 | +0.202 | [-0.164, +0.569] | 0.3586 |
| mid | 46 | 32 | +0.201 | [-0.195, +0.596] | 0.3959 |
| long | 180 | 90 | +0.277 | [+0.039, +0.516] | 0.0567 |
| 1st half | 90 | 45 | +0.332 | [-0.021, +0.685] | 0.1209 |
| 2nd half | 90 | 45 | +0.222 | [-0.110, +0.554] | 0.2677 |
| NAS100@H1 | 90 | 90 | +0.288 | [+0.030, +0.547] | 0.0670 |
| US500@H1 | 90 | 90 | +0.266 | [+0.010, +0.522] | 0.0880 |

Target before stop: 42% of events vs 29% baseline (excess +0.127, 90% CI [+0.045, +0.208]).
FDR: p 0.0567, BH q 0.3135 over 620 tests (every formation ever tested, the untested at p = 1).
Detected on 180 bars of 131140; 180 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 180 trades, E +0.085R, 90% CI [-0.131, +0.300], PF 1.14, total +15.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@H1 | 90 | +2.1 | 1.039 | 0 | ok |
| NAS100@H1 | 90 | +13.2 | 1.25 | 0 | ok |

_Run time 11 s._
