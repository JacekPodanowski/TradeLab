# The swing score: judging, sizing and widening strategies (design, 2026-10-12)

Owner session (Opus 5.5) with the owner, 2026-10-12. Owner's decisions: judge strategies by profit at equal swing
(option B), size each family to an equal swing on the demo, let the climb widen as well as narrow, and describe how
the evolver could invent rules (section 5, a later phase). The owner left every number to this design ("choose the
best for research and the best for results").

## Why

Today the climb (a step) and the switch (a better version) accept a change only when it wins on both counts: total
R higher **and** R a trade not lower (`decide.climb_better`; `research/candidates.py` `better()`). With the same $100
on every trade, total R is the money, but the "win both" rule blocks two real improvements:

- a **quality filter**: fewer, better trades, a slightly lower total (blocked by "total higher");
- **more trades**: a looser entry or more markets, slightly lower R a trade, a much higher total (blocked by "R a
  trade not lower").

The switch also has no margin for luck: a version 0.1R ahead replaces the old one, and 3Y, 5Y and 10Y overlap, so
they are close to one test, not three.

The fix: judge by **profit at equal swing**, and size the money so that this is what the account earns.

## 1. The score

**Swing score = total R ÷ (sd of daily R × √days)**, over one period (train, 3Y, 5Y, 10Y), for one version with all
its tracks together (a family's trades on every symbol and timeframe form one daily series).

- **Daily R:** the sum of R of the trades that **exit** that UTC day. **Days:** every day on which any of the
  version's tracks has bars, with or without a trade (the zero days are part of the swing).
- It is the t-statistic of the daily results: √(days) × mean / sd. If each version is sized to the same daily swing,
  its money is proportional to this score. R a trade counts fully, the number of trades as its square root
  (doubling the trades ≈ ×1.4, doubling R a trade ≈ ×2).
- Days, not trades, are the unit (Rules of work 3: trades on the same day are not independent).
- **Where it lives:** one pure function (`evolver/score.py`: `daily_series(trades, days)`, `score(series)`,
  `paired(a, b)`), used by the climb, the switch, the sizing and the reports. Every backfill cell summary gains
  `score` and `sd_day`, and `results/data/backtests.csv` gains a `score` column (per row and per family×period).
- **Floors that stay absolute:** ≥ 100 trades; total R > 0; the **cost guard**: R a trade after costs ≥ the
  round-trip cost a trade in R (the cell's `cost_r`, T-22), i.e. the edge before costs is at least twice the costs.

## 2. Where the score is used

**A climb step is better** (replaces the method behind `decide.climb_better`; the gate keeps its name):

- the score on train higher, by a **paired gain ≥ 1 SE**: both versions' daily series scaled to equal sd, the
  difference day by day, its mean ≥ 1 standard error (z 1.0);
- better or equal in **≥ 60%** of the train years (the same paired, scaled comparison per year);
- the floors above; the neighbours, plateau, check window and noise test stay as they are.

Loose on purpose: research is cheap and the noise test (p ≤ 0.02 against the same climb on shuffled prices) catches
a search that only fitted noise.

**A newer version replaces an older one** (replaces `better()` in `research/candidates.py`; CLAUDE.md task F):

- a higher score in 3Y and 5Y (no margin: they sit inside 10Y and only need to point the same way);
- on 10Y, a **paired gain ≥ 1.3 SE** (about 90% one-sided: the owner's research confidence);
- the floors in each of 3Y, 5Y and 10Y; its own placebo (p ≤ 0.05 on 5Y and 10Y) and 3× slippage tests (totals
  above 0), as now; never over a version the owner pinned by hand, as now.

"R a trade not lower" is dropped from both: the cost guard does its job better.

**Numbers** in `control/evidence.yaml`: `decide.climb_better` method `climb_score` {z 1.0, year_share 0.60};
a new `decide.switch_better` {z 1.3}; `cost_multiple: 1.0` (after costs ≥ 1× the costs). Their `min`/`max` bounds
stay the owner's to set; this design proposes z 1.0–2.0, year_share 0.60–0.80, switch z 1.0–2.0, cost_multiple
1.0–3.0.

The evolver's base rule (10Y total > 0, or 3Y and 5Y > 0, on ≥ 100 trades) and the archive rule stay as they are.

## 3. Sizing to an equal swing (the Trader, demo)

The score is only money if the size follows it. Each **family** gets a size multiplier:

- **w = target ÷ the family's daily sd**, the sd measured on its trading version's 10Y backfill (all its tracks, the
  daily series of section 1).
- **target** = a fixed number of R a day (`control/sizing.yaml` → `target_sd_day`), set once when sizing starts to
  the median daily sd of the enabled families (so today's sizes stay about $100), and then **frozen**. A frozen
  target matters: a cleaner version (a lower sd) of the same family is then given more money, which is the point.
- **Limits:** w within **0.25 – 3.0**; it moves at most ×1.5 (or ÷1.5) per monthly update; a family without a 10Y
  backfill (or under 100 trades on it): w = 1. 3.0 × $100 stays under `control/safety.yaml`
  `max_risk_per_trade_pct` (5× the planned risk), which is not changed.
- **Who writes it:** the Lab, once a month (the first day, after the backfill), `research/sizing.py` →
  `control/sizing.yaml` (`target_sd_day`, `weights: {family: w}`, `updated`, `from: {family: version, sd_day}`).
  `tradelab sizing show` prints it.
- **Who reads it:** the Trader, through its bundle (`node/bundle.py`): `execution/risk.py` risks
  `risk.per_trade × w(family)` (fixed_money), still rounded **down** to the lot step, every safety check
  unchanged. R is still measured against each trade's actual risk, so every report, backtest and 100-trade rule is
  unchanged: sizing changes the money only.
- **Not in this phase:** a tilt towards the highest score (Kelly-like; the scores are too noisy to bet on until 5+
  families have a demo record) and correlation between families (next, once several trade together).

## 4. The climb can widen

Today the climb only narrows a version's market (`evolver/variants.py`: `market.avoid`, `market.timeframes`,
`market.symbols` drops). New moves, each judged by the same score (section 2):

- **Add a symbol group:** a group from `config/symbol_groups.yaml` not yet traded (whole groups, so the climb can't
  pick the one lucky symbol); only symbols with bars on the whole train window.
- **Add a timeframe:** the neighbour of one it trades (M30 ↔ H1 ↔ H4), within the engine's M1–H4.
- **Loosen the entry:** no new move; the entry params already step up and down, and under the score a looser entry
  wins when its extra trades are about as good as the old ones.

Guards for widening:

- the paired gain and the cost guard, as for any move;
- **the added tracks' own trades** must have a positive total on train (a group can't ride on the old symbols);
- the noise test's shuffled paths cover the **widened** symbol set (the null climb may widen too);
- every widening tried is a ledger trial (pool `evolver:<family>`), like any variant.

`variants.tracks_after` learns to add tracks; `climb.moves` offers the two new moves once per round (in the role
order, after `filter`, before `entry`).

## 5. Later phase: the evolver invents rules (described for the owner's decision, not built now)

Today "the evolver can't invent rules" (variants.py): it only tunes params and switches the file's own optional
filters. It could invent them in three stages, each built only after the one before has shown it earns its keep.
The principle throughout: **Python proposes from the engine's vocabulary, the climb judges, the noise test checks
that the search beats luck.** No AI in the loop, no `python:` blocks.

**Stage 1: invented filters, from the trades themselves.** Before a round, a proposer reads the base's train trades
and the features known at each entry (the meta-label features of `research/metalabel.py`: side, hour, weekday,
ATR 14/100, place in the 20- and 100-bar range, trend in ATRs, the last bar's body; plus the D1 and H4 trend and the
session). For each feature it tries a cut at its 20/40/60/80% points, and asks the Inventor's question in score
form: **are the trades this cut removes worse than the average?** The best 3 cuts (each removing ≥ 15% of the
trades, each still leaving ≥ 100) become optional filters, written as conditions in the engine's own vocabulary
(each feature has one fixed expression in `evolver/features.py`, checked by `strategy/expr.py`), and the climb
switches them on or off like the file's own.

**Stage 2: invented exits, from how far trades went.** The climb already records the trades' MFE and MAE (its
"hints": the losers that first reached +1R, …). From those, the proposer adds the exit rules the engine already
runs (`strategy/engine.py`): break-even at k R, a trailing stop from k R, a time exit after n bars
(`session.max_hold_bars`), each as a new
`tune` param with a range, for the climb to tune.

**Stage 3: invented entries (the hardest, last).** The existing entry AND one condition from the vocabulary, or the
trigger's indicator swapped for its relative from a fixed table (EMA ↔ SMA ↔ HMA, a Donchian break ↔ a Keltner
break, …); the mirrored side of a long-only rule through `strategy/invert.py` (already there).

Guards (more freedom needs a stricter bar):

- **the null climbs invent too:** the noise test runs the same proposer on each shuffled path, so inventing only
  pays if it beats inventing on noise; this is the main guard;
- an invented move needs a paired gain of **≥ 1.5 SE** (not 1.0);
- at most **2 invented filters, 1 invented exit, 1 invented entry change** per chain;
- every candidate the proposer makes (not only the ones tried) counts in the ledger;
- the check window and the holdout as now; the lineage marks each invented piece (`origin: invented`) so the
  Manager's "why it worked" can be written and knowledge/failed.md can learn which features never help.

Cost: stage 1 adds ~12 candidates a round (a few backtests each) to every real and null chain; stage 1 is medium,
stages 2–3 big. The owner decides when (IDEAS.md I-024, part 5).

## Order of switching on

1. **Score and shadow:** the score function, the `score` column, and the new climb and switch rules running in
   **shadow** (`control/evolution.yaml` → `objective: total | score | shadow`, first `shadow`): every decision the
   new rule would make differently is written beside the current one (results/EVOLVER.md, results/SINCE.md:
   "would switch / would pick"). A few days of shadow.
2. **Widening moves** (section 4), under the current objective's shadow too.
3. **Sizing and the rule together:** `control/sizing.yaml` written, the Trader sizing from it, and `objective:
   score` on the same day (the score rule without the sizing would lose demo money). `CLIMB_V` goes up, so every
   family climbs again under the score.
4. **Section 5**, stage by stage, after the owner's decision.

## Tests

One file per module, the smallest data that shows each behaviour (Rules of work 10): `test_score.py` (the series,
the zero days, the paired gain, a quality filter that wins on score and loses on total, a thin edge stopped by the
cost guard); the climb's and the switch's existing tests updated to the new rule; `test_sizing.py` (the frozen
target, the limits, the monthly step, the no-10Y default); `test_risk.py` (the multiplier, rounding down, the safety
cap still refuses); `test_variants.py` (add a group, add a neighbour timeframe, the added tracks' own total). The
full suite once before merging (evolver, execution and backtest are shared code).

## Docs

docs/EVOLUTION.md §4 (the climb's rule and moves), docs/EVIDENCE.md (the two gates), docs/ARCHITECTURE.md §6 (the
sizing), CLAUDE.md task F (the better-version rule) and the Code map (`evolver/score.py`, `research/sizing.py`,
`control/sizing.yaml`).
