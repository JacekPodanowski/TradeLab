# fib_0618_retracement_bounce_inverse · REJECTED

The first touch of a swing's 61.8% retracement in a trend bounces (inverse) (continuation). Claim: against the detected side, 1.5 ATR within 20 bars.
Tracks: XAUUSD, NAS100, US500, GER40, EURUSD, GBPUSD, USDJPY, BTCUSD × H1, H4. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.03 R (q 0.045) doesn't pay: -0.10R after costs

## How it was tested

Together with [fib_0618_retracement_bounce](fib_0618_retracement_bounce.md), on the same events, each traded the other way against the other way's baseline: 16949 events, excess +0.031 R, 90% CI [+0.014, +0.048], p 0.0027, BH q 0.0451 (the same events and the same trial, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 24948 trades, E -0.105R, 90% CI [-0.119, -0.091], PF 0.84, total -2617.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 2489 | -202.0 | 0.871 | 4 | ok |
| XAUUSD@H4 | 667 | -3.6 | 0.991 | 0 | ok |
| NAS100@H1 | 2309 | -240.4 | 0.834 | 7 | ok |
| NAS100@H4 | 664 | -58.3 | 0.86 | 4 | ok |
| US500@H1 | 2449 | -579.3 | 0.651 | 22 | ok |
| US500@H4 | 673 | -133.1 | 0.706 | 4 | ok |
| GER40@H1 | 2500 | -160.0 | 0.896 | 13 | ok |
| GER40@H4 | 679 | -40.5 | 0.904 | 2 | ok |
| EURUSD@H1 | 2553 | -366.9 | 0.786 | 3 | ok |
| EURUSD@H4 | 666 | -1.4 | 0.996 | 2 | ok |
| GBPUSD@H1 | 2561 | -246.3 | 0.851 | 6 | ok |
| GBPUSD@H4 | 692 | +15.8 | 1.039 | 0 | ok |
| USDJPY@H1 | 2509 | -106.2 | 0.933 | 11 | ok |
| USDJPY@H4 | 670 | +30.0 | 1.076 | 0 | ok |
| BTCUSD@H1 | 2298 | -423.7 | 0.725 | 49 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 569 | -101.3 | 0.738 | 1 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
