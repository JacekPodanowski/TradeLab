# nas100_vix_band_reversion_inverse · REJECTED

VIX-band intraday mean reversion (Nasdaq-100) (inverse) (reversal). Claim: against the detected side, 1.0 ATR within 6 bars.
Tracks: NAS100 × M5. Tested 2026-11-06, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.09 R (q 0.027) doesn't pay: -0.08R after costs

## How it was tested

Together with [nas100_vix_band_reversion](nas100_vix_band_reversion.md), on the same events, each traded the other way against the other way's baseline: 1281 events, excess +0.088 R, 90% CI [+0.044, +0.132], p 0.0009, BH q 0.0274 (the same events and the same trial, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1494 trades, E -0.076R, 90% CI [-0.115, -0.038], PF 0.84, total -113.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 1494 | -113.9 | 0.838 | 5 | ok |
