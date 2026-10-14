# sr_touch_count_bounce_inverse · REJECTED

Support/resistance bounce conditioned on prior touch count (inverse) (reversal). Claim: against the detected side, 1.0 ATR within 10 bars.
Tracks: EURUSD, GBPUSD, XAUUSD, NAS100, US500, XTIUSD × M1, M5, M15, H1, H4. Tested 2026-10-14, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.00 R (q 0.094) doesn't pay: -0.61R after costs; with a 3.32-ATR stop -0.26R

## How it was tested

Together with [sr_touch_count_bounce](sr_touch_count_bounce.md), on the same events, each traded the other way against the other way's baseline: 1806159 events, excess +0.003 R, 90% CI [+0.002, +0.004], p 0.0000, BH q 0.0936 (the same events and the same trial, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 2288099 trades, E -0.606R, 90% CI [-0.609, -0.602], PF 0.23, total -1385469.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@M1 | 362593 | -295514.7 | 0.149 | 8202 | ok |
| EURUSD@M5 | 71823 | -24737.8 | 0.477 | 249 | ok |
| EURUSD@M15 | 22025 | -4024.3 | 0.678 | 34 | ok |
| EURUSD@H1 | 5326 | -512.5 | 0.815 | 13 | ok |
| EURUSD@H4 | 1615 | -136.1 | 0.842 | 2 | ok |
| GBPUSD@M1 | 363883 | -266106.4 | 0.176 | 11959 | ok |
| GBPUSD@M5 | 70425 | -22740.9 | 0.496 | 522 | ok |
| GBPUSD@M15 | 22210 | -3659.8 | 0.702 | 54 | ok |
| GBPUSD@H1 | 5369 | -489.5 | 0.823 | 8 | ok |
| GBPUSD@H4 | 1512 | -95.5 | 0.88 | 1 | ok |
| XAUUSD@M1 | 341932 | -224406.8 | 0.199 | 18399 | ok |
| XAUUSD@M5 | 66553 | -21623.1 | 0.486 | 126 | ok |
| XAUUSD@M15 | 20979 | -3810.7 | 0.674 | 28 | ok |
| XAUUSD@H1 | 5019 | -513.7 | 0.805 | 7 | ok |
| XAUUSD@H4 | 1402 | -163.7 | 0.786 | 0 | ok |
| NAS100@M1 | 275461 | -149458.3 | 0.217 | 75903 | ok |
| NAS100@M5 | 56633 | -20123.0 | 0.42 | 5042 | ok |
| NAS100@M15 | 18443 | -4076.8 | 0.601 | 378 | ok |
| NAS100@H1 | 4472 | -514.9 | 0.776 | 11 | ok |
| NAS100@H4 | 1427 | -195.1 | 0.752 | 4 | ok |
| US500@M1 | 210083 | -135868.3 | 0.132 | 78362 | ok |
| US500@M5 | 55360 | -26940.1 | 0.271 | 9212 | ok |
| US500@M15 | 19805 | -7069.8 | 0.417 | 1059 | ok |
| US500@H1 | 4779 | -1018.8 | 0.617 | 22 | ok |
| US500@H4 | 1436 | -172.5 | 0.774 | 3 | ok |
| XTIUSD@M1 | 198082 | -138607.3 | 0.137 | 45251 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@M5 | 55852 | -26673.1 | 0.323 | 1528 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@M15 | 18050 | -5408.7 | 0.511 | 48 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 4312 | -649.2 | 0.721 | 8 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 1238 | -158.0 | 0.766 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

Costs 0.663 ATR a round trip, so the claim was traded once more with a 3.32-ATR stop (5 x the costs): 1740129 trades, E -0.262R, 90% CI [-0.264, -0.260], PF 0.24: rejected.
