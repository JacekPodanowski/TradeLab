# TradeLab: what's left

## Rules for this file

- Only real tasks. [IDEAS.md](IDEAS.md) holds proposals for development and improvements, for the owner to decide; they become tasks here only when approved. No tables.
- Order: Rules · Owner's findings · For you · Current · Later · History.
- **Owner's findings**: what the owner noticed (a bug, an odd result, an idea, a question), one bullet each, in any words. **Top priority:** the Manager handles every one first, before anything else in its run, then deletes the bullet and adds a History line saying what was done.
- **For you**: the owner's tasks, each `### Title` and a short description, no numbers.
- **Current**: every task that can be done now. Slots are named by the model they run on (owner, 2026-10-09): `### Haiku 1`, `### Haiku 2`, `### Sonnet 1`, `### Opus 1`, `### Opus 2` and so on, one per session, so the owner can run them at once; each slot starts with the same prompt to paste, only the name changes (`You are Opus 1: do every task assigned to you in TODO.md, following CLAUDE.md.`). The name is the model: put simple, well-specified work in a Haiku slot, well-specified work on existing code in Sonnet, design and statistics in Opus. The slot is only a grouping: under it are the real tasks (`#### Title (T-nn)`: what to do, **Files** it writes, **Docs**, and **⚠ Careful** when it touches files or contracts another task uses).
- **Share the work equally.** Every slot holds about the same amount of work, in a package one session can finish: at most 3 tasks and never two big ones (for example one big, one big and one medium, one medium and two small, three small; small ≈ 1 h, medium ≈ a few hours, big ≈ a whole session). A new task goes to the free slot (not `WORKING`) with the least work. When the slots are full and there is still work that can be done now, open another slot of the right model (`### Opus 2`, `### Sonnet 2` …) rather than overfill a slot or postpone the task; but aim for three.
- **Later**: only blocked tasks. Each says what blocks it (**Blocked by:** an owner's step, another task's result, a date). A task that can be done now never waits here. When its blocker goes away, it moves up to the free slot with the least work. Ids are never reused: a new task gets the highest id + 1.
- **Every task is named by what it does** (owner, 2026-10-02): the title says in plain words what the task does or checks ("Rebuild the Trader for the reconnect fix", not "T-45"), at most about 8 words, and comes first everywhere: headings `#### Title (T-nn)`, History lines, the For you list, status lines and every report to the owner. The id is only a short tag in brackets after the title, for cross-references; never write an id alone.
- **Status lives here, under each slot.** A session takes its slot, renames the heading to `### <Model> N · WORKING` and writes one line right under it: `Status: <what it does now, how it's going>`, kept current. It edits only its own slot.
- **A working slot is locked.** Nobody else adds, moves or changes the tasks in a `WORKING` slot, so its package isn't changed mid-way; new or unblocked tasks go to a free slot.
- **Editing another agent's file.** Fast work comes first: you may edit a file another agent is working on rather than wait, but leave a comment at the change (`# NOTE <slot>: changed X for Y`) and add a line `Touched <file>: <what>` under your own Status line.
- **Finish completely; don't hang.** A session doesn't leave its slot waiting for one more check, a long run or numbers to arrive. It finishes what it can now, and anything that can only be checked later (a real run's results, a check after a day on the demo) becomes a new small task: in a free slot if it can be done now, in Later with **Blocked by:** if not. Then the session finishes.
- **The full test suite runs once, by the last slot still working** (owner, 2026-10-09; the full suite takes minutes of CPU, and several sessions at once make it crawl). If another slot is `WORKING`, a session doesn't run `pytest -q` even where CLAUDE.md (Rules of work 10) asks for it: it runs the test groups of what it changed (those stay mandatory before its commit) and says in its report that the full suite was skipped. It puts `Full suite owed: <its files>, skipped by <slot>` under the Status line of a still-working slot, and writes `full suite skipped, <slot> still working` in its History line. The still-working slot runs the owed suite once for all the owed changes before it finishes. If another slot is still `WORKING` when it finishes, it hands the owed line to that slot instead, so the chain goes on until the last one, which runs the suite and removes the line. If no other slot is `WORKING`, a session runs the full suite as before. Only small errors are expected from a skipped run: a failure is fixed in the run that finds it, and reported in its Status and History lines.
- **Cloud sessions leave the Lab's runs to a local agent.** A cloud session (claude.ai/code) has no `.env`, no `data/` and no running containers. It writes the code and runs the tests of what it changed in a plain venv (CLAUDE.md, Rules of work 10), nothing more. Every step that needs the real data, Docker or the Trader (a real run, `docker compose exec … pytest -q`, a worker pass) becomes a new small task for a local agent: what to run, what counts as passing, and which task it closes. The cloud task finishes, the session merges its branch into `main` and pushes it (CLAUDE.md, Rules of work 9), and the local task, on `main`, closes it.
- **Every slot is named by its model** (owner, 2026-10-09; the slot name is the suggested model): Opus for design, statistics and foundation code, Sonnet for well-specified work on existing code, Haiku for running, reporting and simple tasks (a Haiku session may hand its searches and reads to a Haiku subagent, CLAUDE.md Rules of work 13). A task in Later names its own model.
- **When you finish,** remove `· WORKING`, your Status line and your Touched lines. If you stop unfinished, change it to `· STOPPED` and say in the Status line what's left.
- Done: delete the task and add one line at the top of History: `date · Title (T-nn) · SMALL|BIG · DONE · what came out, in a few words`. Keep the 10 newest lines.

**Names:** the **Trader** is the trading bot (trades, keeps only its journal); the **Lab** is the PC that holds the history, runs research and analysis, and hosts the AI Manager ([CLAUDE.md](CLAUDE.md)).

## Owner's findings

<!-- Jacek: write anything you noticed here, one bullet each, e.g. "- the Strategies page shows no 10Y for index_orb". The Manager takes these first. -->



## For you

### Keep IC Markets, or move to Pepperstone EU? (broker research)
The broker research (research/owner/) finds a near-tie on published costs: **do not switch for cost alone.** FX: Pepperstone EU and IC Markets EU are within about $4 a lot of each other; **IC is about $11 a lot cheaper on gold and about $9 a lot cheaper on Bitcoin** (both our rules' symbols); indices are within 0.1 points where comparable. **Pepperstone EU is the only one of the good brokers with an official Python SDK and a headless order API with stops and limits** (cTrader Open API, both use it). The unknowns (crude oil, ETH, XRP, SOL spreads at Pepperstone EU) are measurable only on a demo. Recommendation (Manager): stay on IC Markets; if you want Pepperstone, run a 2-week parallel demo on the same 16 symbols and log the real spread and swap at both first. Costs unchanged: `config/costs.yaml` already sits at the $7 level both brokers charge.

## Current

The research tools of Phase 3 are built and ran their first full passes on the Lab (2026-10-01/02): no tuned version, no confirmed formation. On 2026-10-02 the owner lowered the evolver's bar to +0.10R a trade and approved better formation testing and safe research improvements; the cloud session built them (History) and merged them into `main`, and the Lab runs them by itself: the evolver searches every family again, the Formationer re-tests its edges with the cost-aware stop, the bar check writes results/DATA.md. Their results are read (History, 2026-10-05): nothing passed; the Manager's routine now reads the Lab's results every run (MANAGER.md). Tasks that need the PC go under Local agent. `data/` stays on the PC; what a cloud task needs comes as a summary in `results/` (GITHUB.md §5).

### Local agent

`You are the local agent: do every task under "Local agent" in TODO.md, following CLAUDE.md. You have the Lab's data, Docker and the Trader; the cloud session wrote the code.`

**Suggested model:** Haiku: run, watch and report numbers; no design work.

Each task: on `main` (`git checkout main && git pull`), run what it says, report the numbers in its own line under it, and add its History line (by its title). The Lab pulls `main` and restarts its workers on new code by itself, and the Trader rebuilds itself an hour after each Manager run when idle (docs/DOCKER.md, The Trader updates itself); the dashboard restarts on new code too.

#### Watch the first climb chain and check EVOLUTIONS.md (T-85)
The climb (T-69) is on `main`. Once the backfill's costs-v3 rerun is done (results/EVOLVER.md stops saying "waits"), the evolver lane starts the first chain by itself (expected first: index_orb@v2, the highest 10Y total). Check: results/EVOLVER.md shows `climbing: C-0001 …` and moves through stages; after it ends, results/EVOLUTIONS.md has its section (rounds with train before → after, hints filled in, the check, the outcome), and results/evolutions/ holds its e<k> files. Passing: one chain finished without an error event, EVOLUTIONS.md readable; report the chain's outcome, rounds, hours and backtests here. A new `strategies/index_orb/v3.tsf.yaml` (origin evolver), if any, must pass `tradelab validate`.
**Suggested model:** Haiku. Small.

#### Check the first meta-label job answers on real trades (T-86)
The meta-label job kind (T-79) is on `main`; job `control/jobs/metalabel-winners.yaml` (index_orb@v2, supertrend_ema200_trend@v4, 10Y) runs by itself in the jobs lane. Check: `results/jobs/metalabel-winners.md` has the table "Meta-label model: out of sample" with a row per strategy, no failed runs, and "without history" under 2% of the trades (more = the feature bars weren't read: report it). Passing: answered without an error; report each row's verdict, kept / skipped N and R added in its History line. Reading what it means is the Inventor's.
**Suggested model:** Haiku. Small.

### Haiku 1

`You are Haiku 1: do every task assigned to you in TODO.md, following CLAUDE.md.`

**Suggested model:** Haiku: running, reporting and simple tasks; hand the searches and reads to a Haiku subagent (CLAUDE.md Rules of work 13).

#### Check the three re-queued converts produced a result (T-84)
The three converted reports without a draft (explore-20261007-1203, explore-20261007-1453, general-economic-laws) were queued again on 2026-10-09 (T-76). When `convert/` is empty: each inbox file must end with `## TradeLab import` (a draft imported, or `No draft: why`). Report the three outcomes in its History line.
**Files:** none. Small.


### Sonnet 1

`You are Sonnet 1: do every task assigned to you in TODO.md, following CLAUDE.md.`

**Suggested model:** whatever its next tasks need (the slot is free).

### Opus 1

`You are Opus 1: do every task assigned to you in TODO.md, following CLAUDE.md.`

**Suggested model:** Opus: design, statistics and foundation code.

#### Test the climb on shuffled price paths (T-82)
Moved up from Later (2026-10-09): the climb (T-69) is on `main`. Audit item A-27, part 3 (research/TOOLS_AUDIT.md; falsify-quant/falsify, method only): run whole climbs on 100 block-shuffled price paths (keeping the volatility clusters); a kept version must beat the best one found on noise: p = (1 + nulls at least as good) / 101 ≤ 0.02. First the Lab's time cost: one chain ≈ 200 backtests (~0.5 h), so ~100 chains a family ≈ 50 h of Lab time: write the estimate into IDEAS.md I-020 and pick a cheaper design if needed (fewer paths, train only, or one family). The 0.02 threshold is a statistics rule: the owner's call. Approved by the owner, 2026-10-09 (IDEAS.md I-020).
**Files:** a new block shuffle in src/tradelab/evolver/ (noise.py), evolver/climb.py, research/planners.py (the lane), control/evidence.yaml (the threshold, the owner's). **Docs:** research/TOOLS_AUDIT.md (A-27), docs/EVOLUTION.md, docs/EVIDENCE.md. Big.

### Opus 2

`You are Opus 2: do every task assigned to you in TODO.md, following CLAUDE.md.`

**Suggested model:** Opus: model design and statistics; one big task per slot (the slot is free).

## Later

### Levels and trend: read what the Lab brings back (PLAN direction 1)

#### Detectors v2 from the level and trend research (T-56)
The Inventor's (INVENTOR.md, PLAN.md → Inventions 1), not a session's. Build what the research shows better into `sr_levels` / `structure`, each tested as a formation or a filter job before a strategy uses it. Read 2026-10-06 (3 of 6 topics, the inbox files deleted, the findings in knowledge/under_test.md and research/REPOS.md): **not** round numbers (failed ours, and Krüger 2026 and Tech Kick 2026: no better than placebo levels) and **not** a prior-day high/low on its own (Krüger: first touches equal to placebo); the claim worth building is the touch count and the level's youth (Chung & Bellotti: a 1-bounce level decays to a coin by ~350 minutes, a 4-bounce one by ~900; Garzarelli 2014). Candidates: a close-confirmed break (close beyond the zone by k ATR, k 0.25-2) that removes or flips the level, an expiry in bars, a double-touch strength score (second pivot within 0.3 ATR, no lower low between: fortunato/pymarket-structure, MIT). The trend part waits for trend-detection-market-structure and multi-timeframe-trend-alignment-evidence. **Files:** src/tradelab/strategy/indicators.py, tests/unit/test_strategy_engine.py, formations/, control/jobs/. **Docs:** docs/STRATEGY_FORMAT.md §3.5. Medium. **Blocked by:** the trend topic trend-detection-market-structure (research/topics.yaml). The v1 verdicts are in (2026-10-06): v1 levels and breaks of structure beat random bars nowhere (sr_multi_touch_bounce, structure_bos_with_daily_trend, sr_trend_bounce archived; no filter helped any family), so v2 starts with the level lifecycle (a close-confirmed break, flip, expiry) and must beat random bars as a formation before any strategy uses it. · 2026-10-06 (Inventor): the stops-beyond-levels claim first, on the v1 detector: 4 formations (PLAN Inventions 1b-1e); the lifecycle code waits for their verdicts.

### Rough, not yet packages
- Freeze L0–L4 (the foundation code), README Plan Phase 1. **Blocked by:** the week on the demo (from 2026-10-06).
- The VPS: [DOCKER.md → Move the Trader to a VPS](docs/DOCKER.md#move-the-trader-to-a-vps), then the automatic takeover when the VPS is offline for 15 minutes (the manual `tradelab trader takeover` exists). One token pair per app: the VPS and a standby Trader on the PC can't both hold it, so the takeover needs a design that hands the pair over (or a second Open API app). **Blocked by:** the owner's VPS and its token pair.
- Review the partner's `mtf_pullback_xau` `python:` block, then `tradelab validate --run-python`. **Blocked by:** their `python:` block with `trend_label`, `swing_structure`, `momentum_label` (validated as sent 2026-10-01: no python block; asked in TL-2 #12).

## History

2026-10-10 · Filter trades with a meta-label model (T-79) · BIG · DONE · `job: metalabel` (research/metalabel.py): per-trade features known at the entry (`backtest(features=True)`), bagged depth-2 trees on R, judged on 6 purged, embargoed time groups (every trade once) and 5 CPCV paths; helps only when the skipped trades clear decide.verdict_avoid on most paths and the kept ones pass screen.job; `+meta` counted for the FDR; job metalabel-winners sent (index_orb v2, supertrend v4, 10Y); the check is T-86; also fixed test_topup's weekend failure (the real clock)
2026-10-10 · Test whether a long-only winner beats any moment, not only a coin (Inventor) · MEDIUM · DONE · `timing: true` in a placebo job adds the `anytime` twin and evidence.stats.timing_placebo (audit A-32); auto placebo jobs carry it; job timing-placebo-winners sent
2026-10-10 · Keep the idle research to 10 unread reports, review the drafts that came with them (owner asked) · SMALL · DONE · the idle topic stops while 10 explore-* reports wait in research/inbox/free/ (harvester.py EXPLORE_INBOX_MAX); MANAGER.md's standing duty reviews each report's strategies and formations at once

2026-10-09 � Make the tests run faster without losing coverage (owner session) � MEDIUM � DONE � scripts/test_changed.py runs only the tests a change reaches (real imports, parallel with xdist, --fast skips tests/slow_tests.txt); full suite 4 min in parallel, --fast 70 s; CLAUDE.md Rules of work 10 rewritten; CI parallel
2026-10-09 · Evolve strategies step by step from their best version (T-69) · BIG · DONE · evolver/climb.py replaces the old search (finding gate, LORD++, CPCV, specialize): rounds of ±1 steps and filter on/off on train (10Y start → 36 months before the holdout), better = total and R/trade up, 80-125% trades, gain ≥ 1 se, ≥ 60% of years, neighbours on a plateau; greedy combine; half-step retry; check (last 36 months) picks; the Lab writes vN+1 (origin evolver) and results/EVOLUTIONS.md; backtest trades carry mfe_r/mae_r/post_r (same results, cost lost in timing noise); gates decide.climb_* in control/evidence.yaml
2026-10-09 · Make the cost model honest at the session edges (T-75) · MEDIUM · DONE · costs v3: a spread profile per symbol in its own time zone (indices ×2-6 outside the cash hours, GER40 by IG's CET schedule, FX/gold/silver ×7 at the rollover), slippage by order type (stop full, market half, indices' market full per A-25, limit none); first rerun: index_orb@v2 unchanged (10Y +0.155R/tr on 1,676: it trades the cash open), FX/gold/supertrend +0.002 to +0.017R/tr (half market slippage); results/data/costs_change.csv
2026-10-09 · Map the repo and the AI team for future agents (owner session) · SMALL · DONE · docs/AI_TEAM.md: the day, who hands what to whom, the three roles; CLAUDE.md: project and code maps brought up to date (16 symbols, SINCE.md, drafts' intake, candidates, to_strategy, widen), a Work fast and precisely section (where each role starts, the shared checkout, line endings)
2026-10-09 · Split the work of the Manager, Inventor and new Developer (owner session) · SMALL · DONE · the Manager decides the everyday cases and hands the Inventor only three kinds (a wrong tool, a working strategy's question, code to build); the Inventor ranks its toughest builds in PLAN.md → For the Developer; the Developer (DEVELOPER.md, Opus medium, 03:07 UTC, switched on by the owner) takes the top one, finishes and tests it; agents.yaml, prompts, CLAUDE.md, AI_TEAM.md, GITHUB.md
2026-10-09 · Convert the chart-pattern catalogues into formations (owner: all, skip duplicates) · MEDIUM · DONE · 19 formations `formations/cp_*.yaml` (untested; draftcheck OK; each fires on our bars, one-bar events); 47 near-identical to a formation already tested or kept, and 56 not codable with our vocabulary, dropped in research/dropped.jsonl; the two inbox files deleted
2026-10-09 · Find and fix the three converted reports that made no draft (T-76) · SMALL · DONE · a convert answer with no draft is queued once more, then reported ("No draft: why" in the inbox file, HARVESTER.md); `tradelab research harvester convert --again <id>`; the three re-queued; the old answers are gone, so the exact cause is not recoverable (1203's only strategy needed a missing month-of-year condition)
2026-10-09 · Fix the four failing tests on main (T-74 follow-up) · SMALL · DONE · the full suite (914 passed) had four: a harvested draft's description lacked its '[GENERAL] Works on:' line (fixed in the file), the expression test read `or (` as a call (keywords skipped), and the archived formation's test was a race with its move
2026-10-09 · Find why the Trader stopped sending rows (T-74) · SMALL · DONE · the PC rebooted without a clean shutdown on 10-07 19:48 UTC and then slept: the Trader was down ~40 h (no positions open); the host CLI timed out on host.docker.internal, now 127.0.0.1 outside containers (sync/lab.py); HEALTH.md reads to 10-09 15:24
2026-10-09 · Sleep and wake the research scheduler on the Lab (T-62) · SMALL · DONE (the active watch is T-78) · Sleep stopped the workers and wrote WebHarvester/paused within a minute; Wake cleared it; the Lab had no research queued, so no core ever worked to watch
2026-10-09 · Check the free agents' first draft files were imported (T-73) · SMALL · DONE · the convert queue is empty (20 reports converted; the chart-pattern catalogues wait for the Manager); the first free result's drafts, the strategies' portfolio lines and backfill cells are in; 3 converted reports produced no draft: opened as T-76
2026-10-09 · Stop badly coded drafts; chart patterns to the Manager (owner asked) · SMALL · DONE · the 8 converted chart patterns were coded wrong (4 never fire, H&S without a head, 2 duplicates): archived as coded wrong; the import now dry-runs every draft on a year of our bars (research/dryrun.py) and refuses one that never fires or is a state; the brief names the traps; the 15 catalogue jobs wait for the Manager (Owner's findings)
2026-10-09 · Keep the free agents running and show how they're doing (owner asked) · SMALL · DONE · opencode.json denies (not asks) reads outside the agents' folder, which ended the first convert job twice with nothing saved; the convert prompt, how.md and check_draft.py say so; the panel's WebHarvester page shows one live line (searches, files written, refused actions, latest step: WebHarvester/live.json); SINCE.md lists harvested drafts that survived (backfill or verdict)
