---
at: 2026-10-23 14:20 UTC
lab: not checked (Keeper's)
by: Developer
---
# The measured costs count the Trader's delay
**A market entry in results/COSTS.md now costs what the backtest assumes it pays**: the Trader's slippage against its fresh quote plus the drift from the bar close's quote, which the backtest fills at (audit A-25). Before, the drift was left out, so COSTS.md could propose a cheaper open than we really pay and make every backtest look better. **The drift is also shown alone, per symbol**, so a slow Trader is visible; it is never a proposal. The Keeper reads the first nightly report (T-199).
