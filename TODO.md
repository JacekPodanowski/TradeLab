# TradeLab: what's left

## Rules for this file

- Only real tasks. [IDEAS.md](IDEAS.md) holds proposals for development and improvements, for the owner to decide; they become tasks here only when approved. No tables.
- Order: Rules · Owner's findings · For you · Current · Later · History.
- **Owner's findings**: what the owner noticed (a bug, an odd result, an idea, a question), one bullet each, in any words. **Top priority:** the Manager handles every one first, before anything else in its run, then deletes the bullet and adds a History line saying what was done.
- **For you**: the owner's tasks, each `### Title` and a short description, no numbers.
- **Current**: every task that can be done now. Slots `### Agent 1`, `### Agent 2`, `### Agent 3`, one per session, so the owner can run them at once; each slot starts with the same prompt to paste, only the number changes (`You are Agent N: do every task assigned to you in TODO.md, following CLAUDE.md.`). The slot is only a grouping: under it are the real tasks (`#### Title (T-nn)`: what to do, **Files** it writes, **Docs**, and **⚠ Careful** when it touches files or contracts another task uses).
- **Share the work equally.** Every slot holds about the same amount of work, in a package one session can finish: at most 3 tasks and never two big ones (for example one big, one big and one medium, one medium and two small, three small; small ≈ 1 h, medium ≈ a few hours, big ≈ a whole session). A new task goes to the free slot (not `WORKING`) with the least work. When the slots are full and there is still work that can be done now, open `### Agent 4` rather than overfill a slot or postpone the task; but aim for three.
- **Later**: only blocked tasks. Each says what blocks it (**Blocked by:** an owner's step, another task's result, a date). A task that can be done now never waits here. When its blocker goes away, it moves up to the free slot with the least work. Ids are never reused: a new task gets the highest id + 1.
- **Every task is named by what it does** (owner, 2026-10-02): the title says in plain words what the task does or checks ("Rebuild the Trader for the reconnect fix", not "T-45"), at most about 8 words, and comes first everywhere: headings `#### Title (T-nn)`, History lines, the For you list, status lines and every report to the owner. The id is only a short tag in brackets after the title, for cross-references; never write an id alone.
- **Status lives here, under each slot.** A session takes its slot, renames the heading to `### Agent N · WORKING` and writes one line right under it: `Status: <what it does now, how it's going>`, kept current. It edits only its own slot.
- **A working slot is locked.** Nobody else adds, moves or changes the tasks in a `WORKING` slot, so its package isn't changed mid-way; new or unblocked tasks go to a free slot.
- **Editing another agent's file.** Fast work comes first: you may edit a file another agent is working on rather than wait, but leave a comment at the change (`# NOTE Agent N: changed X for Y`) and add a line `Touched <file>: <what>` under your own Status line.
- **Finish completely; don't hang.** A session doesn't leave its slot waiting for one more check, a long run or numbers to arrive. It finishes what it can now, and anything that can only be checked later (a real run's results, a check after a day on the demo) becomes a new small task: in a free slot if it can be done now, in Later with **Blocked by:** if not. Then the session finishes.
- **Cloud sessions leave the Lab's runs to a local agent.** A cloud session (claude.ai/code) has no `.env`, no `data/` and no running containers. It writes the code and runs the tests of what it changed in a plain venv (CLAUDE.md, Rules of work 10), nothing more. Every step that needs the real data, Docker or the Trader (a real run, `docker compose exec … pytest -q`, a worker pass) becomes a new small task for a local agent: what to run, what counts as passing, and which task it closes. The cloud task finishes, the session merges its branch into `main` and pushes it (CLAUDE.md, Rules of work 9), and the local task, on `main`, closes it.
- **When you finish,** remove `· WORKING`, your Status line and your Touched lines. If you stop unfinished, change it to `· STOPPED` and say in the Status line what's left.
- Done: delete the task and add one line at the top of History: `date · Title (T-nn) · SMALL|BIG · DONE · what came out, in a few words`. Keep the 10 newest lines.

**Names:** the **Trader** is the trading bot (trades, keeps only its journal); the **Lab** is the PC that holds the history, runs research and analysis, and hosts the AI Manager ([CLAUDE.md](CLAUDE.md)).

## Owner's findings

<!-- Jacek: write anything you noticed here, one bullet each, e.g. "- the Strategies page shows no 10Y for index_orb". The Manager takes these first. -->


## For you

## Current

The research tools of Phase 3 are built and ran their first full passes on the Lab (2026-10-01/02): no tuned version, no confirmed formation. On 2026-10-02 the owner lowered the evolver's bar to +0.10R a trade and approved better formation testing and safe research improvements; the cloud session built them (History) and merged them into `main`, and the Lab runs them by itself: the evolver searches every family again, the Formationer re-tests its edges with the cost-aware stop, the bar check writes results/DATA.md. Their results are read (History, 2026-10-05): nothing passed; the Manager's routine now reads the Lab's results every run (MANAGER.md). Tasks that need the PC go under Local agent. `data/` stays on the PC; what a cloud task needs comes as a summary in `results/` (GITHUB.md §5).

### Local agent

`You are the local agent: do every task under "Local agent" in TODO.md, following CLAUDE.md. You have the Lab's data, Docker and the Trader; the cloud session wrote the code.`

Each task: on `main` (`git checkout main && git pull`), run what it says, report the numbers in its own line under it, and add its History line (by its title). The Lab pulls `main` and restarts its workers on new code by itself, and the Trader rebuilds itself an hour after each Manager run when idle (docs/DOCKER.md, The Trader updates itself): a task's "restart" step is only needed for the dashboard.

#### Report the first NAS100 fill's drift and quote age (T-60)
The Trader runs the fresh-quote fix since 2026-10-06 06:41 UTC (T-53). After the next New York open (index_orb enters at 09:35 ET), read the NAS100 market order's `order` row in the Lab's journal: report `slippage`, `drift` and `quote_age_s` here. When ~20 NAS100 fills carry them, audit A-25's next step sets the model's slippage from slippage + drift. **Files:** none. Small. Can be done after 13:40 UTC on a trading day.

### Agent 1

`You are Agent 1: do every task assigned to you in TODO.md, following CLAUDE.md.`

#### Score the evolver's finalists for overfitting (T-58)
Audit A-27, part 1 (free inbox 2026-10-06). The evolver already checks a finalist's ±1-step neighbours are positive; add the plateau score (CyberTraderX/overfit-detector, MIT: the mean of the neighbours within 1.5 grid steps over the finalist's own result; ≥ 0.7 = a plateau, below = a spike) as a line in results/EVOLVER.md for every finalist, and keep only a plateau (a tighter rule: no owner step needed; say it in EVOLUTION.md). With the coarse grid's in-sample results, also report the Spearman rank correlation of the grid in-sample vs its out-of-sample folds where both exist (≥ 0.5 = the ranking holds). **Files:** src/tradelab/evolver/search.py, evolver/report.py, tests/unit/test_evolver*.py. **Docs:** docs/EVOLUTION.md. Medium. **⚠ Careful:** decide.evolver_neighbours stays as strict as it is; this adds to it.

#### Give the evolver combinatorial purged cross-validation (T-59)
Audit A-27, part 2. Replace the 3 walk-forward folds (36 months in-sample, a 5-day embargo) with CPCV: N contiguous groups, K test groups a fold, C(N-1,K-1) out-of-sample paths, a purge of trades whose holding period overlaps a test group and an embargo after it. Reference: eslazarev/purged-cross-validation (MIT, `_cpcv.py`, `_purge.py`, `_paths.py`; credit it in the code) or landtml/purgedcv (MIT); a trade's label span is its open → exit. The decision becomes the share of paths whose out-of-sample mean beats the parent (and the pooled t), never looser than decide.evolver_oos today. The evolver hasn't kept a version yet, so this needs no approval (CLAUDE.md task G). **Files:** src/tradelab/evolver/, src/tradelab/evidence/, tests. **Docs:** docs/EVOLUTION.md, docs/EVIDENCE.md. Big (a whole session). **⚠ Careful:** the Lab runs the evolver all the time: keep the state file compatible or bump the search key so every family is searched again.

## Later

### Levels and trend: read what the Lab brings back (PLAN direction 1)

#### Turn the level and trend filter results into versions (T-54)
Read results/jobs/levels-trend-filters-orb.md and levels-trend-filters-others.md: per family, does a filter (H4 trend, daily trend, room to the next tested H1 level) keep trades that beat the base (`+`) and remove trades below it (`-`), with 100+ trades on each side, outside the intervals, 5Y and 10Y agreeing for index_orb? Yes: that family's next version with the filter (one real change, its reason in the lineage, `tradelab validate`). No: one line in knowledge/failed.md for the filter. If a job says REFUSED because it ran before the code reached main, change a comment in its file and it runs again. **Files:** strategies/<family>/v<N+1>.tsf.yaml, knowledge/. **Docs:** CHANGELOG.md. Small. **Blocked by:** the two jobs' answers in results/jobs/.

#### Judge the level formations and sr_trend_bounce (T-55)
The Formationer's verdicts on sr_multi_touch_bounce and structure_bos_with_daily_trend (do levels and breaks of structure beat random bars?), and sr_trend_bounce's 3Y backfill (its learned context: does a level's bounce rate rise with touches and fall with age?). Update K-liquidity-004 and K-trends-007; archive what failed (task F, with its why); the evolver takes sr_trend_bounce from there. **Files:** formations/, knowledge/, control/portfolio.yaml. Small. **Blocked by:** the verdicts and the 3Y backfill.

#### Detectors v2 from the level and trend research (T-56)
Build what the research shows better into `sr_levels` / `structure`, each tested as a formation or a filter job before a strategy uses it. Read 2026-10-06 (3 of 6 topics, the inbox files deleted, the findings in knowledge/under_test.md and research/REPOS.md): **not** round numbers (failed ours, and Krüger 2026 and Tech Kick 2026: no better than placebo levels) and **not** a prior-day high/low on its own (Krüger: first touches equal to placebo); the claim worth building is the touch count and the level's youth (Chung & Bellotti: a 1-bounce level decays to a coin by ~350 minutes, a 4-bounce one by ~900; Garzarelli 2014). Candidates: a close-confirmed break (close beyond the zone by k ATR, k 0.25-2) that removes or flips the level, an expiry in bars, a double-touch strength score (second pivot within 0.3 ATR, no lower low between: fortunato/pymarket-structure, MIT). The trend part waits for trend-detection-market-structure and multi-timeframe-trend-alignment-evidence. **Files:** src/tradelab/strategy/indicators.py, tests/unit/test_strategy_engine.py, formations/, control/jobs/. **Docs:** docs/STRATEGY_FORMAT.md §3.5. Medium. **Blocked by:** the v1 verdicts (T-55: if v1 levels don't beat random bars, build the v2 lifecycle first) and the 3 trend and filter topics still in research/topics.yaml.

### The random-direction placebo (audit A-26)

#### Read the placebo jobs and act on them (T-57)
Read results/jobs/placebo-orb.md and placebo-others.md: per family and period, `beats the placebo` (p ≤ 0.05 with 100+ pairs) or `no better than a random direction`. **index_orb** first: below its placebo on 5Y or 10Y → its proof in knowledge/compendium.md gets the doubt written in (its result is the open's timing, not the direction), PLAN.md's score drops to 0 of 5, and a version that trades the timing differently (e.g. a straddle: both sides at once) becomes the next idea; above it on both → write the p into the compendium. A family under test below its placebo gets no new version by a filter or a sweep (K-gold-003's rule): archive it once its backfill also fails, with the placebo in its why. A weak pairing (over 20% unpaired) → rerun that family with one position allowed per signal before concluding. **Files:** knowledge/, PLAN.md, strategies/ (archive). Small. **Blocked by:** the two jobs' answers in results/jobs/ (the Lab runs them once this code is on `main`).

### Rough, not yet packages
- Freeze L0–L4 (the foundation code), README Plan Phase 1. **Blocked by:** the week on the demo (from 2026-10-06).
- The VPS: [DOCKER.md → Move the Trader to a VPS](docs/DOCKER.md#move-the-trader-to-a-vps), then the automatic takeover when the VPS is offline for 15 minutes (the manual `tradelab trader takeover` exists). One token pair per app: the VPS and a standby Trader on the PC can't both hold it, so the takeover needs a design that hands the pair over (or a second Open API app). **Blocked by:** the owner's VPS and its token pair.
- Review the partner's `mtf_pullback_xau` `python:` block, then `tradelab validate --run-python`. **Blocked by:** their `python:` block with `trend_label`, `swing_structure`, `momentum_label` (validated as sent 2026-10-01: no python block; asked in TL-2 #12).

## History

2026-10-06 · Merge the loose knowledge topics into one file · SMALL · DONE (owner asked) · knowledge/ = compendium.md (proven) + under_test.md (23 rules waiting for their tests, by topic) + failed.md; a rule only moves forward, to the compendium or to failed.md; the 10 topic files removed, every reference updated
2026-10-06 · Keep only proven knowledge in the compendium · SMALL · DONE (owner asked) · compendium.md = Proven only, read first for strategy work (CLAUDE.md); `tradelab knowledge check` lists the rules under test (tests `test`/`audit` for tool facts); every rule now has a test: formations pdh_pdl_break_continuation, btc_20d_momentum, trend_crash_rebound, strategies tsmom_12m, nas100_overnight_drift, nas100_close_momentum; 8 untestable rules out (dropped.jsonl), volatility.md removed
2026-10-06 · Make the Trader update itself after the Manager's runs · SMALL · DONE (owner asked) · scripts/trader_autodeploy.py + Windows task "TradeLab Trader autodeploy": at 01:07, 07:07, 13:07, 19:07 UTC, if main changed the Trader's code and it is idle, rebuild from a clean main and restart; first deploy 06:5x UTC; docs on the Manager's timings corrected (README, AI_TEAM)
2026-10-06 · Rebuild the Trader for the expiry and fresh-quote fixes (T-53) · SMALL · DONE (local) · image built from origin/main f3b7478 (06c6e61's fix inside), Trader recreated 06:41 UTC: healthy, TRADING, bundle bffe23bf551e applied, 0 errors in its log; the first NAS100 drift values → T-60
2026-10-06 · Run research jobs and formation tests on 4 cores · SMALL · DONE (owner session) · a job's runs and a formation's tracks go side by side through the evolver's pool (`backfill.workers` 4), one by one if a process dies; measured 185 s → 60 s for 8 backtests, the same numbers; also fixed: a lock left by a restarted worker blocked formation tests for 6 hours
2026-10-06 · Update control/agents.yaml to the Manager's routine · SMALL · DONE (owner asked) · the routine's name and link, effort high confirmed, one new strategy a run (task 3), TODO tasks when idle (task 4), the Phase 4 goal
2026-10-06 · Check the Manager's first routine runs · SMALL · DONE (owner) · the routine works and runs at effort high; MANAGER.md Task 4: when tasks 1-3 are done, the Manager takes open TODO.md tasks (free slots, not blocked, not the Local agent's); control/agents.yaml left as a For you task
2026-10-06 · Turn the free inbox into tasks and ideas · SMALL · DONE (owner session) · 11 results read and their sources checked; **the random-direction placebo built** (audit A-26: `job: placebo`, the strategy flip, a paired sign-flip test; jobs for all 8 families sent, T-57 reads them); strategy xauusd_london_continuation (tsmom-backtest, MIT); K-gold-003/004, level sources, 3 archived rules to failed.md; audit A-27 → T-58, T-59; T-56 narrowed; 12 items dropped, REPOS.md updated, 4 topics removed
2026-10-06 · Add a Formations page to the web panel · SMALL · DONE (owner session) · /p/formations: every formation's verdict like the Strategies rows (events, excess in R, 90% CI, q, after costs, the next step from MANAGER.md task 1.6), details on click, the archive folded out; docs/FRONTEND.md; the dashboard container needs a restart to show it
2026-10-06 · Make strategy development a task of every run · SMALL · DONE (owner session) · MANAGER.md: the main job is to find or develop profitable strategies; new Task 3 (strategy development): one new strategy built or discovered every run, Lab online or not, from our knowledge, results, research and the Manager's own judgement; CLAUDE.md task A names it
