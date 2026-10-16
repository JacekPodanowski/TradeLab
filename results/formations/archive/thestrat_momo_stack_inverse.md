# thestrat_momo_stack_inverse · REJECTED

TheStrat momentum-stack pullback continuation (inverse) (continuation). Claim: against the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × M15, M30, H1, H4. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.01 R (q 0.029) doesn't pay: -0.19R after costs

## How it was tested

Together with [thestrat_momo_stack](thestrat_momo_stack.md), on the same events, each traded the other way against the other way's baseline: 95740 events, excess +0.010 R, 90% CI [+0.005, +0.016], p 0.0019, BH q 0.0289 (the same events and the same trial, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 101902 trades, E -0.192R, 90% CI [-0.197, -0.186], PF 0.66, total -19537.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 8385 | -1555.9 | 0.666 | 11 | ok |
| XAUUSD@M30 | 4032 | -628.1 | 0.714 | 2 | ok |
| XAUUSD@H1 | 2063 | -132.5 | 0.874 | 3 | ok |
| XAUUSD@H4 | 458 | -38.1 | 0.842 | 0 | ok |
| NAS100@M15 | 8062 | -2042.0 | 0.551 | 239 | ok |
| NAS100@M30 | 4037 | -723.0 | 0.666 | 28 | ok |
| NAS100@H1 | 2037 | -319.7 | 0.706 | 5 | ok |
| NAS100@H4 | 476 | -22.2 | 0.907 | 0 | ok |
| EURUSD@M15 | 9007 | -1363.8 | 0.72 | 18 | ok |
| EURUSD@M30 | 4464 | -431.2 | 0.812 | 7 | ok |
| EURUSD@H1 | 2178 | -60.3 | 0.943 | 3 | ok |
| EURUSD@H4 | 483 | -35.6 | 0.861 | 1 | ok |
| GBPUSD@M15 | 8779 | -1280.1 | 0.728 | 25 | ok |
| GBPUSD@M30 | 4299 | -474.8 | 0.787 | 12 | ok |
| GBPUSD@H1 | 2165 | -90.8 | 0.915 | 4 | ok |
| GBPUSD@H4 | 455 | -34.8 | 0.856 | 0 | ok |
| USDJPY@M15 | 8439 | -2146.1 | 0.579 | 21 | ok |
| USDJPY@M30 | 4356 | -774.6 | 0.687 | 7 | ok |
| USDJPY@H1 | 2183 | -290.5 | 0.759 | 4 | ok |
| USDJPY@H4 | 482 | -68.7 | 0.748 | 0 | ok |
| BTCUSD@M15 | 7291 | -2589.7 | 0.448 | 344 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@M30 | 3686 | -990.7 | 0.552 | 126 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 1840 | -440.8 | 0.596 | 31 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 452 | -95.3 | 0.641 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@M15 | 6439 | -1905.4 | 0.513 | 14 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@M30 | 3287 | -740.4 | 0.606 | 5 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 1667 | -242.8 | 0.73 | 3 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 400 | -19.9 | 0.902 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
