# nas100_opex_pin_inverse · NEEDS_MORE_DATA

NAS100 on monthly option-expiry Friday, drift back toward the open (inverse) (reversal). Claim: against the detected side, 1.0 ATR within 3h.
Tracks: NAS100 × M5, M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: edge +0.95 ATR (q 0.043), +0.05R/trade, CI spans 0

## How it was tested

Together with [nas100_opex_pin](nas100_opex_pin.md), on the same events and baseline with the claim reversed, so its event study is that one's, negated: 143 events, excess +0.954 ATR, 90% CI [+0.403, +1.506], p 0.0052, BH q 0.0432 (the same trial: its p-value is two-sided, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 143 trades, E +0.046R, 90% CI [-0.139, +0.231], PF 1.10, total +6.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 77 | +2.7 | 1.075 | 0 | ok |
| NAS100@M15 | 66 | +3.9 | 1.132 | 0 | ok |
