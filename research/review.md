---
at: 2026-10-15 02:00 UTC
lab: broken: the analyzer crash-loops at its memory cap (owner's For you: RAM_ANALYZER_MB); the Lab and the Trader ok (the Keeper checks the Lab)
by: Developer (Opus 5.5)
---
# A strategy can now read a second symbol, and the TD count exists
**A rule can read another symbol's bars**: `close@XAGUSD` (its bar at the same close, unknown when that market had none) and `symbol: XAGUSD` on any indicator, so gold/silver ratios, lead-lag and pairs ideas (8 inbox files asked) can be written and backtested. **`zscore(x, n)`, `mean(x, n)` and `stdev(x, n)` work on any expression**, e.g. `zscore(close / close@XAGUSD, 100) < -2`. The backtest, the backfill, the Formationer and the drafts' dry run load the other symbol with the same end, so **the holdout stays sealed**; validate warns `W_OTHER_SYMBOL` because **the Trader can't trade such a rule yet** (its feed comes once one proves out). **DeMark's TD Sequential is an indicator** (`td`: the 9 setup and the 13 countdown), which 7 harvested drafts were refused for.
