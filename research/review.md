---
at: 2026-10-10 02:20 UTC
lab: online
by: Developer (Opus 5.5)
---
# A model that learns which trades to skip, tested out of sample
**A research job can now ask whether a second, shallow model can pick out a strategy's losing trades before they open** (`job: metalabel`, T-79, the meta-labelling you approved as I-019). It reads what was known at each entry (session, volatility, where price stands in its range, the trend, the last trades' results) and is judged only on trades it never trained on (6 purged time groups and 5 CPCV paths). **It says "helps" only when the trades it would skip clearly lose, on most paths, and the trades it keeps still earn**, so skipping a loser's trades never counts as help. **The first job is sent: index_orb v2 and supertrend v4 on 10 years** (results/jobs/metalabel-winners.md when the Lab answers). Using a model that helps in live trading is the next part, built only after a job says it helps.
