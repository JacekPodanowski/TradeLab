# Knowledge: only what we test

How markets really behave, as **short rules we can test on our data**. Three rule files (owner, 2026-10-06), and a rule moves only forward: under_test.md → worked.md or failed.md. A fourth file, compendium.md, is not a rule file: it is the Researcher's report built on the other three (owner, 2026-10-12).

| File | Holds |
|---|---|
| [worked.md](worked.md) | **Only what is proven**: the rules our own tests proved after costs, in full. Every agent reads it first when working on strategies (CLAUDE.md). Its Improvements-that-worked section: the Lab drafts an entry at every version switch (`**Why it worked:** TODO (Executor)`), the Executor writes the why; `tradelab knowledge check` lists the unfinished ones |
| [under_test.md](under_test.md) | The loose rules **waiting for their tests**, in full, grouped by topic. Nothing here is proven |
| [compendium.md](compendium.md) | **"The Nature of Money"**: a scientific report on how the markets work, rewritten once a day by the Researcher (RESEARCHER.md): the current market situation (dated), then the general rules, the market's behaviour, and what works and what doesn't. Its proof is the app's profit. No rules of its own: it cites worked.md and failed.md, and nothing else writes into it. Each past "market now" state is saved, dated, in history/<yyyy-mm-dd>.md |
| [failed.md](failed.md) | One short line per thing we tested that doesn't work, so nobody adds it again; the Lab adds the line itself when it archives (a harvested draft goes to research/intake.jsonl instead: it can be coded wrong) |

## The rule: everything is testable

- **Every rule names its test**: a market claim `**Tested by:** formation <id>`, `strategy <family>` or `job <id>` (a research job in control/jobs/; its file's path works too, `*` allowed); a fact our tools are built on (fills, swaps, the trading day) `test <test_name>` (the unit test that applies it) or `audit A-nn` (measured through research/TOOLS_AUDIT.md); `nothing yet: test being built (PLAN.md)` only for the run in which its test is being written. A rule that can't be tested on our data doesn't go in at all (a reason not to trade can be tested too: a rule that claims "no edge" carries `**Kind:** negative`, and its test failing proves it: `tradelab knowledge check` then says prove, not fail); a design heuristic belongs in EXECUTOR.md's task 3, not here.
- **Proven** (its full text moves from under_test.md to worked.md's Proven): a formation `confirmed` (event study, FDR over every test, after costs), or a strategy whose Lab backfill over 3 years or more has ≥ 100 trades and a 90% interval of R per trade wholly above 0 after costs (results/BACKFILL.md; 5Y and 10Y must agree where they ran). **A one-sided strategy (long only or short only) must also beat the timing placebo, p ≤ 0.05 on 5Y and 10Y** (owner, 2026-10-12, I-023); otherwise it is a "candidate: the drift" (still allowed, sized and judged as a drift bet). Two-sided strategies keep the rule above. The holdout exam comes before real money, not before worked.md. A version on the small-sample route (30–99 trades, its win rate beating its own break-even: docs/EVIDENCE.md §10) is "a small-sample candidate": it may trade on the demo at a quarter of the risk, never proven.
- **Failed** (one line in failed.md, the rule leaves under_test.md): its formation is `rejected` (archived or not: an archived inconclusive one stays under test) or its strategy is archived (CLAUDE.md task F). Before that, the Executor checks why it failed and whether a fix exists (EXECUTOR.md, task 1).
- **Results come in by themselves** (owner, 2026-10-06): every test a rule names (a job, a formation, a strategy's backfill) gets its current answer as one line under the `Tested by` line, written by the Lab when the test ends and checked every 10 minutes (`tradelab knowledge results` by hand), `**Result (job placebo-orb, 2026-10-07):** <the answer in one line> → results/jobs/placebo-orb.md`, replacing that test's earlier line (`knowledge.record_result`; the Lab publishes knowledge/). Moving the rule is still a decision (EXECUTOR.md task 1).
- **Under test**: everything else. It stays in under_test.md, under its topic's heading, with its `Tested by` line; `tradelab knowledge check` lists every rule under test with its tests' state (no list is kept by hand).


## One rule

```markdown
### K-trends-006 · Trends persist more after volatility contraction
**Rule:** one or two sentences, specific enough to be wrong.
**Applies to:** markets, timeframes, conditions.
**Source:** Author (year), title, link; or a forum post, a blog, a video: any lead is welcome. Summary of the evidence.
**Evidence:** paper | practitioner | forum | tested by us
**Tested by:** formation <id> | strategy <family> | job <id> | test <test_name> | audit A-nn
**Result (formation <id>, 2026-10-07):** written by the Lab when the test answers (one line per test, the latest)
**Use:** how we use it: a filter, a strategy idea, or what not to trade.
```

Ids are never reused: a rule that moved to failed.md keeps its id there.
