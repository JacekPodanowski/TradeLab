---
at: 2026-10-24 14:12 UTC
lab: not checked (the Keeper's)
by: Developer
---
# Each symbol can now have its own weekend cutoff
**The engine closes a `before_weekend` track at the symbol's own Friday cutoff** (the earlier of 16:45 New York and its measured close minus 15 minutes), the same in backtests and on the Trader; the list of measured closes is still empty, so nothing changed yet. **results/DATA.md now prints the exact lines to add** for each symbol held over the weekend (expected GER40 and UK100), a small Sonnet task once the first report lands (T-200 part 2). **Waiting for the owner:** IDEAS.md I-028, a reserve plan so the Executor and the idle cores keep working when the Inventor misses a night, and the big development D-02 (the Event Lab).
