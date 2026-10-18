# Evolution: how the bot learns (v1 → v2 → v3)

The bot improves strategies **by itself, but slowly and within limits**. Every "is this real?" decision here (a finding, a new version, promote, retire) is a gate of the evidence system: [EVIDENCE.md](EVIDENCE.md) (screen, decide at 90%, commit). You should see a handful of well-supported versions per strategy, not v100 the next day. The original file never changes. Every new version explains why it exists.

## 1. Vocabulary

| Term | Meaning |
|---|---|
| **Family** | All versions of one strategy idea (`london_breakout`) |
| **Variant** | One version file (`london_breakout@v3`) |
| **Champion** | The family's current best variant (one per family) |
| **Challenger** | A variant trading in parallel to prove itself (max 2 per family) |
| **Candidate** | A variant created by the evolver and backtested, not yet trading |
| **Retired** | Stopped by the evolver because it is statistically bad. File and data are kept |
| **Archived** | Removed by the Executor or you (`prune`). Frees a slot in the cap |
| **Pinned** | Protected by the Executor or you. The evolver never retires or replaces it |
| **R** | Result divided by the initial risk. +2R = won twice what was risked |
| **Expectancy (E)** | Average R per trade: the main score |

## 2. Lifecycle

```
            (evolver)                (auto)                    (auto)
 climb ───► candidate ─backtest OK─► challenger ─beats champ─► champion
                │                        │                        │
            rejected                 E clearly < 0            replaced by
          (logged only)                  ▼                    better challenger
                                      retired                 (becomes challenger
                                                               or is retired)
 agent/you: prune ─► archived     pin ─► pinned     fork ─► new family / manual version
```

## 3. The limits ("not too often")

All values live in `control/evolution.yaml` (in git). You and the Executor can tune them, and each change is a visible commit.

| Limit | Default | Why |
|---|---|---|
| Variants per family (not archived) | **10** | Hard cap. When it is reached the family becomes `NEEDS_REVIEW` and no new variants are made until you prune |
| Active per family | 3 (1 champion + 2 challengers) | Enough to compare, few enough that each one gets trades |
| Cooldown between new variants in a family | 5 trading days | Prevents version churn |
| New variants per day, all families | 3 | Global brake |
| Evolutions per chain | **10** (`climb.max_evolutions`) | A chain is a climb of one base version; ~15-20 backtests a round, ~200 a chain (~0.5 h on the Lab) |
| Train / check | the 10Y backfill's start → 36 months before the holdout / those 36 months (`climb.history_months` 120, `climb.check_months` 36) | Climb on seven years, check on three it never saw; the 6-month holdout stays sealed |
| Backtests side by side | **4** (`parallel.workers`) | 4 of the Lab's 8 cores (owner: the PC stays usable) |
| Min live trades before promote / retire | 100 / 30 | The floors; the tests are the gates `commit.promote` / `commit.retire` ([EVIDENCE.md §2](EVIDENCE.md)). Retiring a loser early is the safe direction |

## 4. The climb: evolve a strategy step by step from its best version (T-69)

The owner's design (2026-10-09; it replaced the old search, which kept nothing: one change had to add +0.10R a trade and pass LORD++ over every variant ever tried, changes were combined only after passing alone, and most searches ran on losing families). Code: `src/tradelab/evolver/climb.py`; its gates `decide.climb_*` in `control/evidence.yaml` ([EVIDENCE.md](EVIDENCE.md)).

1. **Which strategies, in what order.** Each portfolio family's trading version (an enabled family's champion) or, under test, its version (not archived, not pruned) with the best 10Y swing score among those whose 10Y backfill is finished on ≥ 100 trades (the newest while its own 10Y still runs; Inventor, 2026-10-15: the newest alone climbed versions that had lost to their parent), when its backfill under the current cost model earns it: **10Y total > 0 on ≥ 100 trades**, or **3Y and 5Y totals both > 0 on ≥ 100 trades each**. The 10Y-positive ones first, by 10Y total, then the others by 5Y total; one family's chain at a time; a chain whose base file is gone (the Lab archived the family while it climbed) ends as `gone`. A chain runs once per base version and cost model (`chain_key`): a chain that found nothing waits for a new version. A frozen file (no `evolution:`) has nothing to climb.
2. **The windows.** **Train** = the 10Y backfill's start up to 36 months before the holdout (≈ 2016-04 to 2022-12); **check** = those last 36 months (≈ 2023-01 to 2026-04). The climb sees only train; check is read once, after the chain, and never chooses a step. Fixed per chain (its `window`). The base's trades come from its 10Y backfill cell when the cut splits cleanly (`search.segment`); the base needs ≥ 100 trades on train (`decide.climb_base`).
3. **A round.** Variants of the current best: every `tune` param one step down and one up (the file's ranges plus T-66's default stop and target ranges; a value that breaks a constraint isn't made), in the role order stop, target, exit, filter, market, entry, time; every optional filter switched on or off; and the two **widenings** (`market`, T-121, the swing score design §4; `climb.widen`, on unless set to false): **add a symbol group** (a group of `config/symbol_groups.yaml` not yet traded, at least half of its usable symbols new, all its usable symbols at once, so the climb can't pick the one lucky symbol; usable = active in control/symbols.yaml with M1 bars over the whole train window) and **add a timeframe** (the neighbour of one it trades on the ladder M1, M5, M15, M30, H1, H4, on every symbol it trades). The added tracks run the same document; a widening also needs **its added tracks' own train total > 0** (a group can't ride on the old symbols), and is a ledger trial like any variant. Two widenings of the same kind never combine in one round (a second group waits for the next round). The new version lists the added symbols or timeframes in its `market` (validate's W_SAME_MARKETS doesn't apply to an evolver version). **Better** (`decide.climb_better`, on train, against the current best): by the **swing score** (§4.2; owner, 2026-10-12, I-024, on at once without a shadow step; `objective: score` in control/evolution.yaml): the paired gain at equal swing (both daily series scaled to a daily sd of 1) ≥ 1 standard error, better or equal in ≥ 60% of the train years, ≥ 100 trades, total > 0, R a trade after costs ≥ its round-trip cost (the cost guard); any number of trades, R a trade free. `objective: total` brings back the old rule (`decide.climb_better_total`: total R higher, R a trade not lower, the paired gain of total R ≥ 1 se, 60% of the years). A tuned value also needs its neighbours good: the current value and the one a step further positive (`decide.climb_neighbours`) and on a plateau (their mean R a trade ≥ 70% of its own, `search.plateau_min`).
3a. **Invented filters** (T-144, stage 1 of the swing score design §5, owner-approved 2026-10-13; `climb.invent: [filters]`, only under `objective: score`; `evolver/features.py`). The climb may also propose filters the file never names, from the engine's own vocabulary. Before each full round (never a half-step retry) the current best runs once more on train as the round's **features run**: the same document plus every feature as a `learn.context` value, backtested with `context=True`, so the backtester keeps each trade's values at its signal bar (`trade_context`): the very numbers a filter on them would see. The features (one fixed expression each, their indicators named `inv_*`): `vol` ATR 14 / ATR 100, `range20` and `range100` (the close's place in the last 20 / 100 bars' range), `trend` (close − SMA 50) / ATR 14, `body` (close − open) / ATR 14, `hour` `hour_of_day()`, `weekday` `day_of_week()`, `trend_h4` (close − EMA 50 on H4) / ATR 14, `trend_d1` (close − EMA 20 on D1) / ATR 14. **The proposer** cuts each feature, for both sides together and (when the version trades both) for long and short apart, at the 20/40/60/80% points of the trades' values, each way (keep ≥ the cut, or ≤ it; an unknown value is cut: its condition is false); a cut counts only if it removes ≥ 15% of the trades and keeps ≥ 100; its worth = the kept trades' swing score − all trades' (are the trades it removes worse than the average?). The best 3 with a gain, each on another feature, are tried in the round as optional filters (`inv_<feature>[_long|_short]_<min|max>`, the change marked `invented: {feature, op, cut, side}`); **every cut made** (≈ 70-200 a round) is a trial in the ledger (pool `evolver:<family>`, role `invented`), not only the ones tried. Guards: an invented filter is *better* only on **`decide.climb_invented`** (the swing score rule with a paired gain ≥ **1.5 se**, not 1.0); at most **2 invented filters a chain**, one a feature; **the null chains invent too** (their own features runs on their own shuffled path), so inventing pays only if it beats inventing on noise. A kept invented filter goes into the version's `evolution.optional_filters` and `filters` with its indicators (a later chain may switch it off again), and `lineage.evidence.invented` names it. EVOLUTIONS.md shows per round the filters tried and the cuts made. Exits and entries (the design's stages 2 and 3) come later, each only after the one before earns its keep.
4. **Combine.** The better ones, largest gain first (the score's z), added one at a time: an addition stays only if the whole still meets *better* against the round's start and raises the score (under `objective: total`: the total). The round's best = evolution **e<k>**, written for reading as `results/evolutions/<family>_v<N>_e<k>.tsf.yaml` (never loaded, backfilled or traded). No variant better → one retry at **half the step** (params only); still none, or 10 evolutions → the chain ends.
5. **The pick.** The base and every evolution run on check once: the pick = the **latest** e<k> whose score on check is at least the base's, with a total above 0, on ≥ 100 check trades (`decide.climb_check`; under `objective: total`: total R and R a trade both at least the base's). Each evolution under 100 check trades: "too few trades to check", no version. None holds: the chain found nothing real, and the family waits for a new version.
6. **The noise test** (T-82, tools audit A-27 part 3, owner-approved I-020; `climb.noise_test`). Does the chain find more than the same climb finds where there is no edge? Before the version is written, **null chains** run: the whole climb from the same base on train only (no check), each on its own **shuffled price path** of the tracks' symbols (`evolver/noise.py`; a null chain widens like the real one, and an added symbol's path is built the same way the first time a backtest asks for it, so the paths cover the widened symbol set): every UTC hour of M1 bars is a piece; the trading days go in blocks of 20 (`climb.noise_block_days`, about a month) and the blocks are permuted, so the volatility clusters stay but their order is random; each hour of a day comes from the same hour of a random day of the source block, so nothing inside a day carries on into its next hour while each hour keeps its volatility (the spread profile still fits the clock); each piece's slot mean is taken out and the history's mean put back, so a time-of-day drift never survives but the market's long drift does. The path runs from the first cached month to the train's end (the check years never enter it), and every timeframe is built from its M1 as usual. **The gain** = the evolution's train score − the base's (under `objective: total`: (the evolution's train total − the base's) / the base's train trades): the pick's for the chain, the last evolution's for a null (0 when it kept none); a retest of a chain from before T-120 keeps its total's gain. **p = (1 + nulls at least as good) / (paths + 1) ≤ 0.02** on 100 paths (`decide.climb_noise`; the 0.02 is the owner's): at most 1 null may reach the chain's gain, and the test stops at the second (the bar can't be met any more). Fails: no version, outcome `noise` (a REFUSED event, the family waits for a new version). A null chain records nothing (no ledger trial, registry row, event or evolution file) and its backtest results are deleted when it ends; it invents filters as the real chain does (step 3a). Cost (measured 2026-10-11): a climb backtest on train ≈ 9 CPU-s on the VPS (596 backtests of 17 chains); the shuffled path adds 0-2 s (on the PC, supertrend v2 XAUUSD H1 on train: 6.6 s real, 8.7 s on a path the first time a process builds the symbol's pieces, 5.8-6.8 s after); a null chain that finds nothing ≈ 10-50 backtests; so a passing test ≈ 100 × 35 × 10 s ≈ 10 CPU-h, about 3 h on the VPS's 4 cores (up to ≈ 10 h when the nulls climb as long as the chain did); a failing one ends after a few paths. The evolver lane does nothing else meanwhile. **A retest**: `climb.noise_retest: [C-nnnn]` runs the test once for a chain that already made its version (the gain from its line in chains.jsonl): the answer is a NOISE event, shown under that chain in EVOLUTIONS.md; nothing is changed (what to do with a version that fails is the Executor's or the owner's call).
7. **The version.** The Lab writes the pick as `strategies/<family>/v<N+1>.tsf.yaml` (`evolver/deploy.write_evolved`): `lineage.origin: evolver`, every change of the chain in `lineage.changes`, the steps, the train and check numbers in `lineage.evidence`; it must pass `tradelab validate` (W_ONE_CHANGE doesn't apply to an evolver version: each step was measured on its own), plus a CHANGELOG line. Then it goes the way of any version: the backfill, the placebo and stress jobs, the switch rule (CLAUDE.md task F: by the swing score, `decide.switch_better`, research/candidates.py); the Executor writes the worked.md entry's why from EVOLUTIONS.md. The Trader's bundle takes only proven versions. The family's next chain starts from the new version once that is its base and its backfill is done.
8. **Counted.** Every variant tried on train is a trial in the evidence ledger (pool `evolver:<family>`) and a row in `data/evolver/registry.jsonl`; check results are rows too, never trials.
9. **The hints** (T-69's first step). Every backtest trade carries `mfe_r` / `mae_r` (the best and worst move from the fill to the exit, in R; on the exit bar only the minutes up to the exit) and `post_r` (the best move in its direction after the exit, for as long again as it was held: after a stop, did price come back; after a target, how much further). EVOLUTIONS.md shows per round the starting trades' share of losers that first reached +1R, the winners' median MFE, the target exits and the stops that came back +1R: the why of a change, never its judge. A "jump" variant to the level the trades point to waits until the first chains show one-step moves are too slow.

**Output.** `results/EVOLUTIONS.md`: per chain a row per round (the change, train total and R a trade before → after, tried, better, hints, kept), each evolution's check, the pick and why, the noise test (passed or failed, the gain, how many paths reached it, p) and a retest's answer. `results/EVOLVER.md`: what the evolver waits for, the chain in progress, each family's last chain, the last events. Both from `data/evolver/` (`chains.jsonl`, `state.json`, `events.jsonl`), written by the research worker after each step.

### 4.1 How the evolver runs it (`src/tradelab/evolver/`)

The evolver runs in the research service's **evolver lane** (research/planners.py, [CORES.md](CORES.md)): each backtest unit of the chain's current stage (a variant × track × train or check) is a task on a core, and the decisions between stages are taken in the lane (`decide`: the lifecycle, a new chain, the next stage). In a shell, `tradelab.evolver.step(root, data, stop)` runs one batch of `parallel.workers` units side by side (`evolver/pool.py`) or one decision. A chain spans many steps and survives restarts; its backtest results are kept by document, track, dates and cost model (`data/evolver/runs/`), so nothing runs twice. Only one process steps at a time (`data/evolver/.lock`). While the backfill reruns its cells under a new cost model, the evolver waits (`backfill.evolver_waits`); a chain begun under another cost model is dropped and starts again.

- **Promote / retire** (`commit.promote`, `commit.retire`: the sequential test) run once a UTC day on the live trades in `results/data/trades.csv`. A challenger is compared with the champion only over the challenger's own life. A version the evolver made gets its forward outcome in the ledger (good = promoted, bad = retired or clearly worse than the champion): the calibrator's truth. They're written by the one writer, `evolver/portfolio.py`:
  - `champion: vN`
  - retire = `prune: [vN]` plus `retired: [vN]`. It stops trading and still counts in the cap. A Review decision (prune, pin or keep) clears `retired`, so a prune from the Executor archives it.
- **Events.** `data/evolver/events.jsonl` (NEW, PROMOTE, RETIRE, REFUSED with its reason, NEEDS_REVIEW, SEARCH = a chain started, HANDOVER, NOISE = a retest's answer) becomes the BRIEF `EVOLVER` line, SUMMARY's `EVOLUTION 7d` table and the WHY lines.

### 4.2 The swing score (T-119; the design: docs/superpowers/specs/2026-10-12-swing-score-design.md)

**Swing score = total R ÷ (sd of daily R × √days)**: profit at equal swing, the t-statistic of a version's daily results. Daily R = the R of the trades that **exit** that UTC day, summed over all the version's tracks; the days = every day any of its tracks has M1 bars, the zero days included. Sized to the same daily swing, a version's money is proportional to its score; R a trade counts fully, the number of trades as its square root. `src/tradelab/evolver/score.py` holds it as pure functions: `daily_series`, `combine`, `cell_series`, `score`, `sd_day`, `paired(a, b)` (b's day-by-day gain over a with both scaled to a daily sd of 1: mean, se, z, per year, and the share of years with a gain ≥ 0) and `cost_ok` (R a trade after costs ≥ a multiple of the cell's round-trip `cost_r`). Every backtest records its `days` (the UTC days with M1 bars); every finished backfill cell's summary carries `score`, `sd_day` and `score_days`; a cell from before T-119 falls back to the weekdays of its period. results/data/backtests.csv shows the score per cell and per version × period (docs/REPORTS.md). The climb and the switch judge by it since T-120 (§4 steps 3–6, CLAUDE.md task F; the owner skipped the shadow step, 2026-10-12); `objective: total` in control/evolution.yaml is the way back. The NEW event, EVOLUTIONS.md's summaries and worked.md's switch entries show the scores beside the totals. A change to the climb's rules raises `CLIMB_V` (evolver/climb.py), and every family climbs again: 3 and 4 (2026-10-14) did that under the score with T-121's group and timeframe moves, so the design's step 3 needed no further raise (T-126).

**Replaced on 2026-10-09 (T-69):** the old search (findings against the parent on 70% in-sample, the successive-halving screen, `decide.evolver_finding` with LORD++, the coarse grid, the walk-forward folds of `decide.evolver_oos`, CPCV, and the per-symbol specialize step). Its gates stay in control/evidence.yaml for the history in the ledger; `evolver/cpcv.py` stays as a tool. The shuffled-paths test of the climb is step 6 above (T-82, 2026-10-11): while it runs, the chain is parked in `state.json` (`parked`) and each null chain is the `search`, with its path in `noise`.

## 4a. Symbols and adjusted strategies: the handover

Adjusted families (`<base>_<tag>`, `scope.type: adjusted`; the Executor or you make them by hand, like `london_breakout_au`; the old specialize step that made them automatically is gone) keep their **handover**, daily with promote / retire: `commit.promote` on the symbol's live trades, the adjusted champion against the general champion over the same period. When it wins, the general family's next version leaves the symbol out (validated, one change), becomes its champion, and the old champion is archived (`prune`); a pinned champion is never handed over. When the adjusted family has no active version left, a `NEEDS_REVIEW` asks the Executor to give the symbol back: the handover only narrows what a strategy trades (the climb's widenings, §4 step 3, add whole groups, never one symbol back). `control/evolution.yaml → specialize.handover` switches it off.

## 5. What a generated version looks like

Only `meta.version`, `meta.lineage` and the changed values differ from the parent:

```yaml
meta:
  id: london_breakout
  version: 3
  lineage:
    parent: london_breakout@v2
    origin: evolver
    created: 2026-10-14T22:31Z
    changes:                        # every change of the chain, from the base's values
      - {path: params.rr, from: 2.0, to: 1.5}
      - {path: evolution.optional_filters.adx_min, from: off, to: on}
    evidence:                       # compact, fixed keys, for humans and AI
      chain: C-0003
      evolution: 2
      steps: [rr 2.0→1.75, rr 1.75→1.5; +adx_min]
      window: {train: [2016-04-01, 2023-04-01], check: [2023-04-01, 2026-04-01]}
      train: {base: {n: 1210, total_r: 84.1, r_per_trade: 0.07}, new: {n: 1105, total_r: 121.6, r_per_trade: 0.11}}
      check: {base: {n: 512, total_r: 41.0, r_per_trade: 0.08}, new: {n: 470, total_r: 47.9, r_per_trade: 0.102}}
```

## 6. Who does what

The work is split into three tiers:

| Tier | Who | Does | How often |
|---|---|---|---|
| Mechanical | **Evolver** (bot) | Parameter tuning and optional filters inside the bounds, promote, retire | nightly, within the limits in §3 |
| Analyst | **the Executor** (the one AI) | Reads `results/SUMMARY.md` and `REVIEW.md`, then pins and prunes in `control/portfolio.yaml`, adjusts `control/evolution.yaml`, queues research jobs, writes new versions or families (new rules, new code) as PRs | daily deep review, plus when the gate wakes it |
| Owner | **You** | Look at the web panel and the Executor's daily note, merge PRs, set direction, own `control/safety.yaml` and `.env` | when you want |

- `results/REVIEW.md` lists only the items that need a decision, each with a recommendation (`KEEP`, `PRUNE` or `PIN`). The Executor handles them daily; the web panel's **Review** page lets you do the same with buttons.
- Pruning is how the bad strategies are removed and the best kept. It is also how a capped family starts evolving again.
- To change the *direction* of a family (new bounds, new optional filters, new logic), the Executor or you create a new version (`tradelab fork london_breakout@v3`). The evolver then works inside the new limits.

## 7. Guards against fooling ourselves

- **Overfitting.** The limits in §3; every step must beat the current best on the same train days by a standard error and in most years; a tuned value's neighbours must be good too (a plateau, not a spike); check (three years the climb never saw) picks, and never chooses a step; every variant tried counts in the ledger; then the backfill, the placebo and stress jobs and the switch rule, before anything trades.
- **Costs.** Spread and slippage are measured live and used in backtests. Findings are always computed after costs.
- **Regime change.** Rolling 30-trade E is shown next to the all-time E. The analyzer flags a champion when its recent E falls below the lower end of its CI (`W-DECAY`).
- **Data integrity.** A version's hash is locked on first use, so edited files can't mix their results with the old rules.
