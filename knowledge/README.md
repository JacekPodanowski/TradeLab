# The compendium: market knowledge we can use

How markets really behave, kept as **short, practical rules**. The Researcher subagent proposes them. The Manager keeps only what's specific, sourced and usable, merges duplicates and drops noise ([docs/AI_TEAM.md](../docs/AI_TEAM.md#manager-the-ceo)). Everyone reads only the topic they need. No theory for its own sake: every rule says how we can use it.

**One file per topic:**

| File | Topic |
|---|---|
| `trends.md` | How trends start, persist and end; momentum vs mean reversion by horizon |
| `sessions_and_time.md` | Session opens and closes, time-of-day and day-of-week effects, fixings, rollover |
| `volatility.md` | Volatility clustering, compression and expansion, regimes |
| `liquidity_and_stops.md` | Stop clusters, round numbers, sweeps, spreads at opens |
| `algo_footprints.md` | Trading bots: execution (VWAP/TWAP, fixings, rebalancing), stop hunts, trend-following and vol-targeting flows |
| `costs_and_execution.md` | Spreads, slippage, what costs kill which edges |
| `fx.md`, `gold.md`, `indices.md`, `crypto.md`, `energy.md` | What's specific to each market (energy = WTI oil) |

**One rule:**

```markdown
### K-trends-003 · Trends persist more after volatility contraction
**Rule:** one or two sentences, specific enough to be wrong.
**Applies to:** markets, timeframes, conditions.
**Source:** Author (year), title, link. Summary of the evidence (data, period, size of the effect).
**Evidence:** paper | practitioner | tested by us → formations/<id>.yaml (confirmed / rejected)
**Use:** how we use it: a filter, a strategy idea, or what not to trade.
```

Rules that our own tests reject stay in the file, marked `rejected`, so they aren't re-added.
