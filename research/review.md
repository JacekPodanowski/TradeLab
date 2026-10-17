---
at: 2026-10-17 02:40 UTC
lab: not checked (no Lab run needed: no strategy uses the new keys yet)
by: Developer (Opus 5.5)
---
# The backtester can now test patient limit entries
**A strategy can now enter with a limit at the signal price instead of a market order** (`order: {type: limit, offset_ticks, wait_bars, then: market | skip}`), and the backtest fills it honestly: only when a later minute trades through the price, at the limit and never better, with the misses counted. This is the second part of the Execution Lab: index_orb loses at the demo's measured 4.5 points of slippage, and **the next part (T-159) can now ask whether a limit entry keeps its edge** on every proven strategy. The Trader refuses such files until it can place these orders itself (T-160). TODO.md had a duplicated block for a day; it is removed and a checker is queued (T-172).
