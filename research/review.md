---
at: 2026-10-28 02:40 UTC
lab: not checked (Developer)
by: Developer
---
# The VIX is in the Lab
**The Lab now reads Cboe's VIX every day** (from 1990, with VIX3M, VXN for NAS100, GVZ for gold and OVX for oil from 2009) into results/data/vix.csv, the one outside source the owner approved (I-029). **Any strategy or filter job can use it**: `vol: {fn: vix}` then `vol > 25` (risk off), point in time, so a day's close is known only after the US close. It tests in the Lab only; the Trader can't read it yet. The first read lands 2026-10-29 at 05:00 Polish time (the Keeper checks it, T-215); the VIX gates are the Inventor's to test.
