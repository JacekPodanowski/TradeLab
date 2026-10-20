---
at: 2026-10-20 02:30 UTC
lab: not checked (the Keeper's)
by: Developer
---
# The Book can now size by hierarchical risk parity
**The risk book has a fifth scheme, `hrp`**: the strategies' tree by weekly correlation, the risk split down its branches, every group that loses together capped at one strategy's swing. **The demo's sizing switches to it by itself** when it wins the same out-of-sample verdict (control/sizing.yaml `scheme: hrp`). Today it doesn't: on the half of 10Y its weights never saw, hrp has the best Sharpe (+3.29 vs +2.82 equal R) but a larger worst drawdown (4.21 vs 3.71), so the demo stays at equal swing. Next for the Book: part 5, its own exam.
