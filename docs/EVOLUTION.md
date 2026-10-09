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
| **Archived** | Removed by the Manager or you (`prune`). Frees a slot in the cap |
| **Pinned** | Protected by the Manager or you. The evolver never retires or replaces it |
| **R** | Result divided by the initial risk. +2R = won twice what was risked |
| **Expectancy (E)** | Average R per trade: the main score |

## 2. Lifecycle

```
            (evolver)                (auto)                    (auto)
 finding ─► candidate ─backtest OK─► challenger ─beats champ─► champion
                │                        │                        │
            rejected                 E clearly < 0            replaced by
          (logged only)                  ▼                    better challenger
                                      retired                 (becomes challenger
                                                               or is retired)
 agent/you: prune ─► archived     pin ─► pinned     fork ─► new family / manual version
```

## 3. The limits ("not too often")

All values live in `control/evolution.yaml` (in git). You and the Manager can tune them, and each change is a visible commit.

| Limit | Default | Why |
|---|---|---|
| Variants per family (not archived) | **10** | Hard cap. When it is reached the family becomes `NEEDS_REVIEW` and no new variants are made until you prune |
| Active per family | 3 (1 champion + 2 challengers) | Enough to compare, few enough that each one gets trades |
| Min closed trades on parent before a child | 100 | The floor ([EVIDENCE.md §1](EVIDENCE.md)). The old precision gate (the parent's 95% half-width ≤ 0.1R) was dropped on 2026-09-30: at our SD of 1.1–1.9R per trade it needed 500–1,400 trades, and a change is judged by the paired difference, not by the parent alone |
| Cooldown between new variants in a family | 5 trading days | Prevents version churn |
| New variants per day, all families | 3 | Global brake |
| Changes per new version | ≤ 2 (`max_changes_per_version`) | Every result stays attributable to a specific change |
| History a search reads | **60 months** before the holdout (`validation.history_months`; 36 until 2026-10-03, 12 until T-15) | More trades per family; it equals the backfill's 5Y period, whose cells give the parent's trades |
| Out of sample | the last 30%, in **3 walk-forward folds** with a 5-day embargo (`folds`, `embargo_days`) | A change must hold in 2 of 3 periods, not in one lucky stretch |
| Backtests side by side | **4** (`parallel.workers`) | 4 of the Lab's 8 cores (owner: the PC stays usable); a 36-month search would otherwise be ~3× slower |
| Min live trades before promote / retire | 100 / 30 | The floors; the tests are the gates `commit.promote` / `commit.retire` ([EVIDENCE.md §2](EVIDENCE.md)). Retiring a loser early is the safe direction |

## 4. The nightly pipeline (the `analyzer` service: analyzer → evolver)

It runs at **22:30 UTC** (after the NY close). If the PC slept through that time, it runs once on wake.

1. **Measure.** For every variant: N, win rate, E, profit factor, max drawdown in R, the 90% bootstrap confidence interval of E, and costs (spread and slippage in R).
2. **Diagnose.** "Learn from mistakes and wins": find where results differ. The analyzer slices trades and skipped decisions by:
   - hour, weekday, symbol, side, and the volatility regime (ATR percentile) and trend regime (ADX/EMA slope)
   - every `learn.context` value and every `optional_filter` (evaluated even while off), split into quantiles
   - **MFE/MAE** (the maximum favourable and adverse move during each trade):
     - many losers reached more than +1R first → take profit or break-even too far
     - winners rarely reach the take profit → target too far
     - many stop-outs, then price went the planned way → stop too tight
   - **exit reasons** (e.g. `TIME` exits dominating) and **skip codes** (a filter that blocks mostly winners)

   A **finding** is kept only if the segment has ≥ 15 trades, the effect is ≥ 0.15R, and it stays significant after correction for testing many segments (Benjamini–Hochberg, q = 0.1). The correction counts **every variant ever tried** in the family, including those never promoted, not just the segments in one report. Findings are stored in the `findings` table whether they are acted on or not.
3. **Propose.** Turn the strongest finding(s) into at most 2 changes:
   - change a `tune` param within its bounds, e.g. `rr 2.0 → 1.5` because winners' median MFE is 1.6R
   - switch on an `optional_filter`, e.g. `adx_min` because trades with ADX < 18 have E = −0.4R
   - The evolver **cannot** invent new rules, touch `python:`, or edit anything outside `evolution`.
4. **Validate** (walk-forward backtest on broker history, using the same runtime as live):
   - The last **6 months** of history are a **holdout**: no evolver step ever looks at them. A candidate that passes everything below must still be positive there before it goes to demo (the final exam). Backfill periods end where the holdout begins; `tradelab research holdout family@vN --yes` opens it for one version and records every opening ([RESEARCH.md](RESEARCH.md#backfill)).
   - The in-sample period is where the finding came from. The **out-of-sample** period is the most recent 30% of the 60 months, which was *not* used to find it, in **3 walk-forward folds**, each starting 5 days after its boundary (an embargo, López de Prado 2018).
   - Accept only if, out of sample, E_candidate ≥ E_parent + 0.05R, trade count ≥ 60% of the parent's, and max drawdown is no more than 20% worse, on the pooled out-of-sample trades **and in at least 2 of the 3 folds** (the `folds` step of `decide.evolver_oos`). Every fold's test is a row in the registry.
   - The candidate must also not be one of the top 5% of neighbouring parameter values only by luck. Its neighbours (±1 step) must also be positive, so that it isn't a lucky spike.
5. **Deploy.** Write `strategies/<family>/v<N+1>.tsf.yaml` with a `lineage` block and one line in `CHANGELOG.md`. Status: **challenger**, trading on demo right away.
6. **Promote / retire** (live demo results only):
   - challenger → **champion** when both have ≥ 100 trades and P(E_challenger > E_champion) ≥ 0.90 (bootstrap); planned: the sequential test of `commit.promote` (T-17)
   - → **retired** when ≥ 30 trades and the *upper* end of the 90% CI of E is < 0, or drawdown ≤ −15R
   - v1 can be retired like any other version, but its file always stays
7. **Report.** Rebuild `results/`, then publish it to git. See [REPORTS.md](REPORTS.md).

### 4.1 How the evolver runs it (`src/tradelab/evolver/`, T-06)

The evolver runs in the **research worker's** rotation, not in the nightly analyzer: `tradelab.evolver.step(root, data, stop)` does one unit of work (one batch of up to `parallel.workers` backtests side by side in a process pool, `evolver/pool.py`, or one decision) and returns what it did, or `None` when there's nothing to do. A search spans many steps and survives restarts. Only one process steps at a time (`data/evolver/.lock`).

- **Which family.** Every enabled family whose champion has something to tune, once per (parent, window, cost model). The window moves monthly with the holdout, so each family is searched about once a month, and again after the backtester's cost model changes (`costs_v`). A result measured with another cost model is never reused, and while the backfill reruns its 1Y/3Y cells under a new one the evolver waits ([RESEARCH.md](RESEARCH.md), `backfill.evolver_waits`). The parent is the champion: the pinned active version, else `champion:` in `control/portfolio.yaml`, else the oldest active one.
- **Window.** The last `history_months` (60) before the holdout: IS is the first 70%, OOS is the most recent 30% in 3 folds with a 5-day embargo. Every backtest goes through `tradelab.backtest.run.backtest`, which refuses the holdout. A batch gives exactly what the same backtests give one at a time (tested).
- **The parent from the backfill** (T-15). When the backfill's cell of the same period (3Y) exists for a track with the same cost model, the parent's trades over a stretch are taken from it instead of a backtest, if that stretch splits exactly like a separate run (`search.segment`): no trade open across either end, none opened within a day of its start (a day's entry count carries over, and a signal on the bar before the start fills at its open, which a separate run's warm-up never trades). Measured on the engine (`test_a_continuous_engine_run_splits_like_separate_runs`): a run started inside a cell sees the same indicators (they warm up on a fixed window of bars). Otherwise the parent is backtested. `done.from_cells` in `state.json` counts the reused units.
Every decision below is a gate of [EVIDENCE.md](EVIDENCE.md), with its numbers in `control/evidence.yaml`.
- **The evidence rule** (`decide.evolver_parent`). The parent has at least 100 trades (the precision gate was dropped on 2026-09-30). It is checked on the parent's backfill trades inside IS before anything runs (a cheap refusal), then on the evolver's own parent run.
- **The screen** (`screen.evolver`, successive halving). With 5 or more candidates, each first runs on the first 34% of IS against the parent there; the best 1/η (η = 3, at least 2) go on to the full IS. The rest are recorded as tests that count but can't become findings. About a third fewer backtests per search.
- **Candidates and findings** (`decide.evolver_finding`). One variant per single change: each optional filter that is off switched on, and each `tune` param (the file's own plus the default stop and target ranges of TSF 1.2, STRATEGY_FORMAT.md §3.11; a value that breaks one of the file's `constraints` is never made) one step down and up, then its coarse grid: up to `search.grid_points` values spread over its whole range (every choice of a choices list), nearest first (control/evolution.yaml; Manager 2026-10-06: a ±1 step never left a local hill, and 36 searches found nothing). A new grid size searches every family again. Each one is measured against the parent on IS. The difference of E uses a day-clustered standard error that counts the covariance, because both runs trade the same days. Every variant ever tried (candidates, combinations, neighbours, screened-out ones) is a trial in the evidence ledger (pool `evolver:<family>`) and a row in `data/evolver/registry.jsonl`. A **finding** needs:
  - d ≥ 0.10R vs the parent (owner, 2026-10-02; 0.15R before)
  - ≥ 60% of the parent's trades
  - online FDR (LORD++ at α = 0.10, tuned by the calibrator inside 0.05–0.20) over **every variant ever tried in the family**, plus the family's research-job sweep variants (tests that count but can't be findings). A family that keeps finding things earns room; a barren one gets stricter.
- **At most 2 changes.** When two findings touch different things, their combination is tried too (a variant tried as well). The finalist is the finding with the largest d.
- **Neighbours** (`decide.evolver_neighbours`). A tuned finalist's values one step either side (the parent's value when that is one of them) and the parent's value must all have E > 0 on IS. Otherwise it's refused as a lucky spike. Then the **plateau score** (tools audit A-27, 2026-10-06; CyberTraderX/overfit-detector, MIT, the idea adapted): the mean E of those neighbours over the finalist's own E must be ≥ `search.plateau_min` (0.7): the neighbours earn most of what it earns, so it sits on a plateau, not a peak; below, it's refused as a spike (a tighter rule than the neighbour gate alone; the gate itself is unchanged). The neighbours then run the out-of-sample folds beside the finalist and the parent, and the **Spearman rank** of their IS E against their OOS E is reported (≥ 0.5: the search's ranking holds out of sample; a report line, 3-5 points). Both are in results/EVOLVER.md → Finalists. Last, **CPCV** (T-59, tools audit A-28; `validation.cpcv` in control/evolution.yaml; `evolver/cpcv.py`, after eslazarev/purged-cross-validation, MIT): the parent and every candidate the search judged also run the whole OOS window; the window is cut into 6 groups, and on each of the 15 splits with 2 test groups the candidate with the best mean R over the parent's on the training groups (trades touching a test group purged, those opened within `embargo_days` after one embargoed) is scored on the test groups; the 15 splits make 5 out-of-sample paths, and the selection must beat the parent on ≥ 60% of them (`min_share`). It is an extra rule after `decide.evolver_oos`, which stays as it was (tighter only, no owner step); results/EVOLVER.md → CPCV. A new CPCV setting searches every family again (the search key).
- **OOS and deploy** (`decide.evolver_oos`). The parent and the one finalist are run on each OOS fold, and the thresholds of step 4 apply, pooled and in 2 of 3 folds. The limits are checked again, then the file is written with its lineage and must pass `tradelab validate`, or it is removed. A line goes to `strategies/<family>/CHANGELOG.md`.
- **Promote / retire** (`commit.promote`, `commit.retire`: the sequential test) run once a UTC day on the live trades in `results/data/trades.csv`. A challenger is compared with the champion only over the challenger's own life. A version the evolver made gets its forward outcome in the ledger (good = promoted, bad = retired or clearly worse than the champion): the calibrator's truth. They're written by the one writer, `evolver/portfolio.py`:
  - `champion: vN`
  - retire = `prune: [vN]` plus `retired: [vN]`. It stops trading and still counts in the cap. A Review decision (prune, pin or keep) clears `retired`, so a prune from the Manager archives it.
- **Output.** `data/evolver/events.jsonl` (NEW, PROMOTE, RETIRE, REFUSED with its reason, NEEDS_REVIEW, SEARCH) becomes the BRIEF `EVOLVER` line, SUMMARY's `EVOLUTION 7d` table and the WHY lines. The research worker also writes `results/EVOLVER.md` after each step (per family the last search, the last events, the latest out-of-sample folds and candidates; for cloud sessions, which have no `data/`: GITHUB.md §5).
- **Findings first** (§4 step 3, T-14). The parent's kept segment findings and MFE checks in `results/data/findings.csv` order the candidates: a finding on the trend or volatility regime puts the filters about trend (ema, adx, slope …) or volatility (atr, range …) first, a losing side its side's filters, a losing symbol its drop, many losers that first reached +1R (or winners that rarely reach the target) a lower `rr`. Every candidate is still tried and counted; the order matters because LORD++ is a stream, where the first tests get the most alpha-wealth.
- **§4a, as built (T-14):** see §4a below.

## 4a. Symbols and timeframes: favourites, dropping, and adjusted strategies

General strategies try many symbols and timeframes. The analyzer's **fit** table records, per variant and per track (symbol × timeframe), N, E, CI and a verdict: `FAV` (CI > 0), `AVOID` (CI < 0) or `OPEN`. That table drives these automatic actions:

| Action | When | Result |
|---|---|---|
| **Snapshot favourites** | Every new version of a general strategy | `market.favorites` / `market.avoid` filled in (information only) |
| **Drop a track** | ≥ 100 trades on that symbol@timeframe and its verdict is `AVOID` | The next version lists it under `market.avoid`, and the engine skips that track (counts as 1 change) |
| **Drop a timeframe / symbol** | Every track of that timeframe (or symbol) is `AVOID`, or the timeframe's combined CI is < 0 after ≥ 100 trades | Removed from `market.timeframes` / `market.symbols` in the next version (counts as 1 change) |
| **Specialize** | ≥ 100 trades on a symbol (or group), **and** a backtest tuned only on that symbol's data beats the general settings on it out of sample (same thresholds as §4 step 4) | A new **adjusted** family `<base>_<tag>` is created: `scope.type: adjusted`, `lineage.origin: specialize`, description `[ADJUSTED: …]` |

**Handover.** At first the general and the adjusted strategy both trade that symbol, head-to-head. When the adjusted one beats the general one *on that symbol* (the promotion rule from §4 step 6), the general strategy stops trading the symbol and the adjusted one owns it. If the adjusted one gets retired, the symbol goes back to the general strategy.

An adjusted strategy may also narrow the timeframes (e.g. only `M15`), when one timeframe clearly wins on that symbol.

**Limits** (`control/evolution.yaml` → `specialize`): at most 5 adjusted families per general strategy, at most 1 new adjusted family per week across the whole library. An adjusted family never specializes further. The Manager and you can create adjusted strategies by hand at any time (like `london_breakout_au`).

**As built (T-14, `evolver/search.py`, `variants.py`, `deploy.py`, `lifecycle.py`):**
- **The verdicts** come from the search's own data: each track's parent trades in sample (≥ `symbols.drop_track_after_trades`, 100), judged by `decide.verdict` / `decide.verdict_avoid`. The live fit table has too few trades for this yet.
- **Snapshot:** a new version gets `market.favorites` (its FAV tracks; information only). `market.avoid` is filled only by a drop, because the engine skips every track listed there.
- **Drops are candidates** like a filter or a tuned value: one change each (a track → `market.avoid`, a timeframe or symbol whose every track is AVOID → removed), never the last track. A drop must pass the same finding gate (d ≥ 0.10R, ≥ 60% of the parent's trades, LORD++), neighbours (none), and the out-of-sample folds, so a track is dropped only when leaving it out pays out of sample too. Its kept tracks aren't backtested again (the parent's runs are reused).
- **Specialize:** after a family's general search of the window, one search per symbol, tuned on that symbol's tracks only, against the general settings on the same tracks, through every gate above. The symbol with the most parent trades (≥ `min_symbol_trades`) without an adjusted family goes first; only strategies trading two or more symbols. Its variants count in the base family's FDR pool. A winner becomes `strategies/<family>_<symbol>/v1.tsf.yaml` (`scope.type: adjusted`, `lineage.origin: specialize`, only that symbol and its overrides) and a line in `control/portfolio.yaml`.
- **Handover** (daily, with promote / retire): `commit.promote` on the symbol's live trades, the adjusted champion against the general champion over the same period. When it wins, the general family's next version leaves the symbol out (validated, one change), becomes its champion, and the old champion is archived (`prune`); a pinned champion is never handed over. When the adjusted family has no active version left, a `NEEDS_REVIEW` asks the Manager to give the symbol back: the evolver only narrows what a strategy trades.

## 5. What a generated version looks like

Only `meta.version`, `meta.lineage` and the changed values differ from the parent:

```yaml
meta:
  id: london_breakout
  version: 3
  lineage:
    parent: london_breakout@v2
    origin: lab
    created: 2026-10-14T22:31Z
    changes:
      - {path: params.rr, from: 2.0, to: 1.5}
      - {path: evolution.optional_filters.adx_min, from: off, to: on}
    evidence:                       # compact, fixed keys, for humans and AI
      finding_ids: [F-0412, F-0419]
      why: "winners MFE p50=1.6R<TP 2.0R; ADX<20 trades E=-0.38R n=22"
      is:  {n: 64, E: 0.11, pf: 1.21}         # in-sample, parent
      oos: {n: 29, E_parent: 0.04, E_new: 0.19, dd_new: -5.5}
```

## 6. Who does what

The work is split into three tiers:

| Tier | Who | Does | How often |
|---|---|---|---|
| Mechanical | **Evolver** (bot) | Parameter tuning and optional filters inside the bounds, promote, retire | nightly, within the limits in §3 |
| Analyst | **the Manager** (the one AI) | Reads `results/SUMMARY.md` and `REVIEW.md`, then pins and prunes in `control/portfolio.yaml`, adjusts `control/evolution.yaml`, queues research jobs, writes new versions or families (new rules, new code) as PRs | daily deep review, plus when the gate wakes it |
| Owner | **You** | Look at the web panel and the Manager's daily note, merge PRs, set direction, own `control/safety.yaml` and `.env` | when you want |

- `results/REVIEW.md` lists only the items that need a decision, each with a recommendation (`KEEP`, `PRUNE` or `PIN`). The Manager handles them daily; the web panel's **Review** page lets you do the same with buttons.
- Pruning is how the bad strategies are removed and the best kept. It is also how a capped family starts evolving again.
- To change the *direction* of a family (new bounds, new optional filters, new logic), the Manager or you create a new version (`tradelab fork london_breakout@v3`). The evolver then works inside the new limits.

## 7. Guards against fooling ourselves

- **Overfitting.** The limits in §3, out-of-sample validation, the neighbour-robustness check, multiple-testing correction, and ≤ 2 changes per version.
- **Costs.** Spread and slippage are measured live and used in backtests. Findings are always computed after costs.
- **Regime change.** Rolling 30-trade E is shown next to the all-time E. The analyzer flags a champion when its recent E falls below the lower end of its CI (`W-DECAY`).
- **Data integrity.** A version's hash is locked on first use, so edited files can't mix their results with the old rules.
