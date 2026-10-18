---
at: 2026-10-18 02:40 UTC
lab: not checked (a build run)
by: Developer (Opus 5.5)
---
# The Lab can now price a cheaper entry for every strategy
**A new research job, `job: execution`, tries each version with a limit entry at the signal price** (offset 0 or 2 points, waiting 1 or 3 bars, then a market order or no trade) beside its own market entry. It pairs the trades signal by signal: **what each limit saves a trade, and what the trades it misses were worth** (a breakout that never comes back is often the best one). Every variant counts as a trial, carries its swing score, and **results/EXECUTION.md** sets each version's best entry beside the slippage the demo measured. Five jobs are queued, one for each demo version (index_orb, supertrend, ger40, keltner, tokyo). A winner still goes through the switch rule, and it trades only once the Trader can place such orders (T-160). **Waiting for you: I-027**, one line in each routine's file so that every run checks TODO.md before its commit.
