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

### Check the Manager's first routine runs
The routine "TradeLab Manager" (https://claude.ai/code/routines/trig_01KPfqSEA7LeR4iY9ygXKjsy) runs MANAGER.md every 6 hours (00:07, 06:07, 12:07, 18:07 UTC) and pushes straight to `main` (your choice, 2026-10-05). On its page, check the effort is **high** (the API can't set it). If a `main` ruleset exists, the Claude GitHub App must be on its bypass list, or the Manager's pushes are refused (GITHUB.md §4). `control/agents.yaml` (your file) still describes the retired Researcher subagent and the 4-hourly gate: update it when you have a minute; 4 runs a day still fits.

## Current

The research tools of Phase 3 are built and ran their first full passes on the Lab (2026-10-01/02): no tuned version, no confirmed formation. On 2026-10-02 the owner lowered the evolver's bar to +0.10R a trade and approved better formation testing and safe research improvements; the cloud session built them (History) and merged them into `main`, and the Lab runs them by itself: the evolver searches every family again, the Formationer re-tests its edges with the cost-aware stop, the bar check writes results/DATA.md. Their results are read (History, 2026-10-05): nothing passed; the Manager's routine now reads the Lab's results every run (MANAGER.md). Tasks that need the PC go under Local agent. `data/` stays on the PC; what a cloud task needs comes as a summary in `results/` (GITHUB.md §5).

### Local agent

`You are the local agent: do every task under "Local agent" in TODO.md, following CLAUDE.md. You have the Lab's data, Docker and the Trader; the cloud session wrote the code.`

Each task: on `main` (`git checkout main && git pull`), run what it says, report the numbers in its own line under it, and add its History line (by its title). The Lab pulls `main` and restarts its workers on new code by itself: a task's "restart" step is only needed for the Trader and the dashboard.

#### Rebuild the Trader for the expiry and fresh-quote fixes (T-53)
`strategy/orders.py` reads `expire_bars: $param` (Manager 2026-10-05), and `execution/trading.py` now prices a market order from a quote taken just before it, recording `drift` and `quote_age_s` in the order row (Manager 2026-10-06, audit A-25: index_orb loses at 7 points of slippage, and the 6.8 points recorded on NAS100 were measured against a quote seconds old). On `main`: rebuild and restart the Trader; passing = the Trader loads its bundle without LOOP_ERROR (BRIEF/HEALTH), the next BRIEF is normal, and the next market order's `order` row carries `drift` and `quote_age_s` (report the first NAS100 values here). **Files:** none. **Docs:** none. Small; the sooner the better: every NAS100 fill before it is measured the old way.

## Later

### Levels and trend: read what the Lab brings back (PLAN direction 1)

#### Turn the level and trend filter results into versions (T-54)
Read results/jobs/levels-trend-filters-orb.md and levels-trend-filters-others.md: per family, does a filter (H4 trend, daily trend, room to the next tested H1 level) keep trades that beat the base (`+`) and remove trades below it (`-`), with 100+ trades on each side, outside the intervals, 5Y and 10Y agreeing for index_orb? Yes: that family's next version with the filter (one real change, its reason in the lineage, `tradelab validate`). No: one line in knowledge/failed.md for the filter. If a job says REFUSED because it ran before the code reached main, change a comment in its file and it runs again. **Files:** strategies/<family>/v<N+1>.tsf.yaml, knowledge/. **Docs:** CHANGELOG.md. Small. **Blocked by:** the two jobs' answers in results/jobs/.

#### Judge the level formations and sr_trend_bounce (T-55)
The Formationer's verdicts on sr_multi_touch_bounce and structure_bos_with_daily_trend (do levels and breaks of structure beat random bars?), and sr_trend_bounce's 3Y backfill (its learned context: does a level's bounce rate rise with touches and fall with age?). Update K-liquidity-004 and K-trends-007; archive what failed (task F, with its why); the evolver takes sr_trend_bounce from there. **Files:** formations/, knowledge/, control/portfolio.yaml. Small. **Blocked by:** the verdicts and the 3Y backfill.

#### Detectors v2 from the level and trend research (T-56)
Review the 6 topics at the top of research/topics.yaml (task B) and build what they show better into `sr_levels` / `structure` (or a new level type: prior day and week high/low, round numbers), each tested as a formation or a filter job before a strategy uses it. **Files:** src/tradelab/strategy/indicators.py, tests/unit/test_strategy_engine.py, formations/, control/jobs/. **Docs:** docs/STRATEGY_FORMAT.md §3.5. Medium. **Blocked by:** the topics' results in research/inbox/free/.

### Rough, not yet packages
- Freeze L0–L4 (the foundation code), README Plan Phase 1. **Blocked by:** the week on the demo (from 2026-10-06).
- The VPS: [DOCKER.md → Move the Trader to a VPS](docs/DOCKER.md#move-the-trader-to-a-vps), then the automatic takeover when the VPS is offline for 15 minutes (the manual `tradelab trader takeover` exists). One token pair per app: the VPS and a standby Trader on the PC can't both hold it, so the takeover needs a design that hands the pair over (or a second Open API app). **Blocked by:** the owner's VPS and its token pair.
- Review the partner's `mtf_pullback_xau` `python:` block, then `tradelab validate --run-python`. **Blocked by:** their `python:` block with `trend_label`, `swing_structure`, `momentum_label` (validated as sent 2026-10-01: no python block; asked in TL-2 #12).

## History

2026-10-06 · Run research jobs and formation tests on 4 cores · SMALL · DONE (owner session) · a job's runs and a formation's tracks go side by side through the evolver's pool (`backfill.workers` 4), one by one if a process dies; measured 185 s → 60 s for 8 backtests, the same numbers; also fixed: a lock left by a restarted worker blocked formation tests for 6 hours
2026-10-06 · Add a Formations page to the web panel · SMALL · DONE (owner session) · /p/formations: every formation's verdict like the Strategies rows (events, excess in R, 90% CI, q, after costs, the next step from MANAGER.md task 1.6), details on click, the archive folded out; docs/FRONTEND.md; the dashboard container needs a restart to show it
2026-10-06 · Make strategy development a task of every run · SMALL · DONE (owner session) · MANAGER.md: the main job is to find or develop profitable strategies; new Task 3 (strategy development): one new strategy built or discovered every run, Lab online or not, from our knowledge, results, research and the Manager's own judgement; CLAUDE.md task A names it
2026-10-06 · Build level and trend detectors, a strategy, filter tests · BIG · DONE (owner session) · `sr_levels` (support/resistance from swing pivots: touches, age) and `structure` (market-structure trend, small and big by timeframe) in the engine; `job: filter` (each filter as +kept / -removed beside the base); strategy sr_trend_bounce (14 tracks), formations sr_multi_touch_bounce and structure_bos_with_daily_trend, jobs levels-trend-filters-orb/-others; 6 research topics at the top of topics.yaml, which now sets the harvester's order; 8 returned topics removed (results wait in the inbox); PLAN direction 1 staged A-E; follow-ups T-54..T-56
2026-10-06 · Fix the Formationer so formations reach a verdict · SMALL · DONE (owner session) · study 3: each event is the claim's trade in R vs the same trade on random bars (placebo), so `rejected` can fire (16 of 19 sat in needs_more_data); the after-costs backtest runs for every formation (a screen, sure losers rejected); claim warnings (horizon > 50 ATR bars, a target random bars reach first > 60%); `archive suggest` → watch_formations; pwh_pwl_sweep_reversal_eurusd new; 4 flat formations archived; every formation is re-tested by the Lab
2026-10-06 · Research the owner's 57 GitHub repos; Phase 4 target · SMALL · DONE (owner session) · 16 `repo-*` topics (research/topics.yaml), the register research/REPOS.md (states, proven sources), the GitHub rule in CLAUDE.md task B; Phase 4 = ≥ 5 proven strategies (aim 10) before live, the Manager's primary job (MANAGER.md, PLAN.md, README); routine step: every formation with a verdict becomes a strategy or leaves (MANAGER.md task 1.6)
2026-10-06 · Measure the Trader's slippage from a fresh quote (A-25) · SMALL · DONE (Manager routine) · market orders price from a quote taken just before them and record drift and quote age; the Trader needs the T-53 rebuild
2026-10-06 · Let the evolver search a coarse grid · SMALL · DONE (Manager routine) · `search.grid_points: 5` in control/evolution.yaml: each tune param also tries 5 values over its whole range; neighbours checked on both sides; every family is searched again
2026-10-05 · Review GitHub repos and make them top research (owner's finding) · SMALL · DONE (Manager routine) except the rule text in MANAGER.md/CLAUDE.md (the routine can't edit them: under Owner's findings) · PLAN direction 0, 4 GitHub topics, nas100_orb_retrace, audit A-26
2026-10-05 · Stress-test costs in research jobs (A-25) · SMALL · DONE (Manager routine) · `costs:` in a job file (never below the model); jobs index-orb-slippage-3/-7 run index_orb 5Y/10Y at 3 and 7 points; `expire_bars: $param` loads; tests broken on main by the proven-only bundle and research page fixed
2026-10-05 · Read the Lab's runs under the new research rules (T-47) · SMALL · DONE (Manager routine) · every family has its `costs_v2 · ev2` search (the 25 per-symbol ones finished 10-02 20:37, index_orb and london_breakout_au at 60 months 10-03): all refused, nothing reached out of sample, no new version or adjusted family; best near misses +0.07 to +0.10R (journal 2026-10-05)
2026-10-05 · Make the Manager the app's developer · SMALL · DONE (owner, local) · MANAGER.md (the routine: task 1 summary + clean-up with a why before each archive, task 2 development; skips Lab-dependent work while the PC is off), PLAN.md (its plan), knowledge split into compendium.md (1 proven: index_orb) / topic files (7 under test, 23 waiting for a test) / failed.md, `tradelab knowledge check`, free agents take any testable lead; routine every 6 h, pushes to main
