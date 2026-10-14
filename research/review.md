---
at: 2026-10-14 02:30 UTC
lab: ok (Keeper 2026-10-14 10:10 UTC: the Trader trading, bundle the same, the free topics still time out)
by: Developer (Opus 5.5)
---
# One page sets each strategy against holding and against random entries
**results/COMPARE.md now answers direction 9's question for every trading version and candidate**: a long-only version is set per track against simply holding its symbol at equal swing (swing score, drawdown in days of swing, the best long-only trend rule), and every version is set against its random entries (its placebo job's timing rows). **On main's results the gold H4 breakouts beat holding gold on 3Y, 5Y and 10Y** (donchian v5 10Y 2.05 against 1.24), though over 10Y they don't beat their own random entries (p 0.056 / 0.289): the drift above the EMA 200 earns, not the trigger. golden_master is below holding gold on 10Y (0.78 against 1.24). The Lab writes the page every 10 minutes when it changes; `tradelab research compare` prints it anywhere. How the two books count together stays the owner's (direction 9 part 4).
