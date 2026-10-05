# Knowledge: only what we test

How markets really behave, as **short rules we can test on our data**. Three places (owner, 2026-10-05):

| File | Holds |
|---|---|
| [compendium.md](compendium.md) | **The final form.** *Proven*: only rules our own tests proved after costs. *Under test*: one line per rule still being tested (the loose topics). *Failed*: a pointer to failed.md |
| `<topic>.md` | The full text of the rules **under test**, one file per topic (below) |
| [failed.md](failed.md) | One short line per thing we tested that doesn't work, so nobody adds it again |

## The rule: everything is testable

- **Every rule names its test**: `**Tested by:** formation <id>` or `strategy <family>`, or `nothing yet: test being built (PLAN.md)` while the Manager builds one. A rule that can't be tested on our price data doesn't go in at all (a reason not to trade can be tested too: a formation whose claim is "no edge").
- **Proven** (it moves to compendium.md's Proven, full text): a formation `confirmed` (event study, FDR over every test, after costs), or a strategy whose Lab backfill over 3 years or more has ≥ 100 trades and a 90% interval of R per trade wholly above 0 after costs (results/BACKFILL.md; 5Y and 10Y must agree where they ran). The holdout exam comes before real money, not before the compendium.
- **Failed** (one line in failed.md, the rule leaves its topic file): its formation is `rejected` or its strategy is archived (CLAUDE.md task F). Before that, the Manager checks why it failed and whether a fix exists (MANAGER.md, task 1).
- **Under test**: everything else. It stays in its topic file with its `Tested by` line, and one line in compendium.md's Under test list.

## Topic files

| File | Topic |
|---|---|
| `trends.md` | How trends start, persist and end; momentum vs mean reversion by horizon |
| `sessions_and_time.md` | Session opens and closes, time-of-day and day-of-week effects, fixings, rollover |
| `volatility.md` | Volatility clustering, compression and expansion, regimes |
| `liquidity_and_stops.md` | Stop clusters, round numbers, sweeps, spreads at opens |
| `algo_footprints.md` | Trading bots: execution (VWAP/TWAP, fixings, rebalancing), stop hunts, trend-following and vol-targeting flows |
| `costs_and_execution.md` | Spreads, slippage, what costs kill which edges |
| `fx.md`, `gold.md`, `indices.md`, `crypto.md`, `energy.md` | What's specific to each market (energy = WTI oil) |

## One rule

```markdown
### K-trends-006 · Trends persist more after volatility contraction
**Rule:** one or two sentences, specific enough to be wrong.
**Applies to:** markets, timeframes, conditions.
**Source:** Author (year), title, link; or a forum post, a blog, a video: any lead is welcome. Summary of the evidence.
**Evidence:** paper | practitioner | forum | tested by us
**Tested by:** formation <id> (its status) | strategy <family> | nothing yet: test being built (PLAN.md)
**Use:** how we use it: a filter, a strategy idea, or what not to trade.
```

Ids are never reused: a rule that moved to failed.md keeps its id there.
