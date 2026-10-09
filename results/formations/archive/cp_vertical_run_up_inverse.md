# cp_vertical_run_up_inverse · REJECTED

Vertical run up ends (chart-pattern catalogue, #68) (inverse) (reversal). Claim: against the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.05 R (q 0.003) doesn't pay: -0.06R after costs

## How it was tested

Together with [cp_vertical_run_up](cp_vertical_run_up.md), on the same events, each traded the other way against the other way's baseline: 6664 events, excess +0.051 R, 90% CI [+0.029, +0.072], p 0.0001, BH q 0.0032 (the same events and the same trial, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 8089 trades, E -0.056R, 90% CI [-0.075, -0.037], PF 0.88, total -452.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 691 | -23.6 | 0.929 | 3 | ok |
| XAUUSD@H4 | 240 | -8.0 | 0.923 | 1 | ok |
| NAS100@H1 | 699 | -36.9 | 0.887 | 3 | ok |
| NAS100@H4 | 233 | -17.3 | 0.838 | 2 | ok |
| EURUSD@H1 | 675 | -32.7 | 0.904 | 3 | ok |
| EURUSD@H4 | 206 | -7.6 | 0.922 | 0 | ok |
| GBPUSD@H1 | 699 | -53.5 | 0.852 | 3 | ok |
| GBPUSD@H4 | 203 | -15.2 | 0.845 | 1 | ok |
| USDJPY@H1 | 765 | -55.1 | 0.86 | 1 | ok |
| USDJPY@H4 | 232 | +19.2 | 1.206 | 0 | ok |
| BTCUSD@H1 | 567 | -74.3 | 0.749 | 3 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 192 | -5.8 | 0.932 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 659 | -56.4 | 0.827 | 2 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 186 | +0.8 | 1.01 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@H1 | 691 | -86.0 | 0.745 | 3 | ok |
| US500@H4 | 233 | -9.6 | 0.902 | 1 | ok |
| GER40@H1 | 688 | +22.9 | 1.074 | 1 | ok |
| GER40@H4 | 230 | -13.8 | 0.869 | 0 | ok |
