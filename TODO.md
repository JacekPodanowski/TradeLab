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

Each task: on `main` (`git checkout main && git pull`), run what it says, report the numbers in its own line under it, and add its History line (by its title). The Lab pulls `main` and restarts its workers on new code by itself, and the Trader rebuilds itself an hour after each Manager run when idle (docs/DOCKER.md, The Trader updates itself); the dashboard restarts on new code too.

#### Watch the new research scheduler on the Lab for an hour (T-62)
The research service now runs one scheduler over 6 worker processes (T-61, docs/CORES.md; the 6th core added the same day). On `main`: check `results/LAB.md` shows research and the dashboard on the newest commit (both restart by themselves on new code), then watch the Research page's Cores card for an hour of normal research. Passing: a core shows "helping <lane>" only while its own lane's next list is empty; never more than 6 tasks at once; every lane with work has its own core working; a new task appears within ~2 s without reloading; the bars move in 20% steps. Then Sleep 1 h on the panel: within ~10 min every core shows its stopped task grey with a zzz, `docker top tradelab-research` shows one python process (the workers ended), `WebHarvester/paused` exists; Wake now: the stopped tasks resume (a backfill cell `paused` → done with the same numbers as before). Report what you saw here; problems become a task. **Files:** none. Small.
→ Local agent 2026-10-06 17:25 UTC: all workers on the newest commit (b106e7a); the Lab was idle (every cell, formation and job done), so nothing to watch. The CPCV search key (T-59) makes the evolver search every family again: watch then. Note: progress now moves in 10% steps (85a7504) and formation tests run side by side (b106e7a), so check those instead of 20% steps and one-at-a-time.

### Agent 1

`You are Agent 1: do every task assigned to you in TODO.md, following CLAUDE.md.`

## Later

### Levels and trend: read what the Lab brings back (PLAN direction 1)

#### Detectors v2 from the level and trend research (T-56)
The Inventor's (INVENTOR.md, PLAN.md → Inventions 1), not a session's. Build what the research shows better into `sr_levels` / `structure`, each tested as a formation or a filter job before a strategy uses it. Read 2026-10-06 (3 of 6 topics, the inbox files deleted, the findings in knowledge/under_test.md and research/REPOS.md): **not** round numbers (failed ours, and Krüger 2026 and Tech Kick 2026: no better than placebo levels) and **not** a prior-day high/low on its own (Krüger: first touches equal to placebo); the claim worth building is the touch count and the level's youth (Chung & Bellotti: a 1-bounce level decays to a coin by ~350 minutes, a 4-bounce one by ~900; Garzarelli 2014). Candidates: a close-confirmed break (close beyond the zone by k ATR, k 0.25-2) that removes or flips the level, an expiry in bars, a double-touch strength score (second pivot within 0.3 ATR, no lower low between: fortunato/pymarket-structure, MIT). The trend part waits for trend-detection-market-structure and multi-timeframe-trend-alignment-evidence. **Files:** src/tradelab/strategy/indicators.py, tests/unit/test_strategy_engine.py, formations/, control/jobs/. **Docs:** docs/STRATEGY_FORMAT.md §3.5. Medium. **Blocked by:** the trend topic trend-detection-market-structure (research/topics.yaml). The v1 verdicts are in (2026-10-06): v1 levels and breaks of structure beat random bars nowhere (sr_multi_touch_bounce, structure_bos_with_daily_trend, sr_trend_bounce archived; no filter helped any family), so v2 starts with the level lifecycle (a close-confirmed break, flip, expiry) and must beat random bars as a formation before any strategy uses it. · 2026-10-06 (Inventor): the stops-beyond-levels claim first, on the v1 detector: 4 formations (PLAN Inventions 1b-1e); the lifecycle code waits for their verdicts.

### Rough, not yet packages
- Freeze L0–L4 (the foundation code), README Plan Phase 1. **Blocked by:** the week on the demo (from 2026-10-06).
- The VPS: [DOCKER.md → Move the Trader to a VPS](docs/DOCKER.md#move-the-trader-to-a-vps), then the automatic takeover when the VPS is offline for 15 minutes (the manual `tradelab trader takeover` exists). One token pair per app: the VPS and a standby Trader on the PC can't both hold it, so the takeover needs a design that hands the pair over (or a second Open API app). **Blocked by:** the owner's VPS and its token pair.
- Review the partner's `mtf_pullback_xau` `python:` block, then `tradelab validate --run-python`. **Blocked by:** their `python:` block with `trend_label`, `swing_structure`, `momentum_label` (validated as sent 2026-10-01: no python block; asked in TL-2 #12).

## History

2026-10-07 · A better version replaces the older one; downloads with 3 workers (owner asked) · SMALL · DONE · supertrend_ema200_trend trades v2 instead of v1 (pin v2, prune v1: 10Y +0.09R/tr ±0.06 vs +0.04, placebo p 0.011/0.001, 3x slippage +0.054); the rule in CLAUDE.md task F and MANAGER.md (better on 3Y/5Y/10Y + its placebo and stress passed → switch without asking); history_download.py defaults to 3 workers
2026-10-07 · Let the Inventor build 4 to 10 strategies a run (owner asked) · SMALL · DONE · at least 4 and at most 10 new strategies (families or real new versions) every run, each passing a written bar: hypothesis and mechanism first, not a repeat of failed.md, costs respected, testable to 100 trades; fewer and say why rather than sloppy
2026-10-07 · Backfill new symbols only after their download (Inventor) · SMALL · DONE · a backfill cell of a symbol whose M1 history is still downloading is `held` (formations/widen.py `downloading`), so the new families on US500, GER40 and the other new symbols never fetch their history through the rate-limited Trader
2026-10-07 · Cap a research topic at an hour; Big Pickle only (owner asked) · SMALL · DONE · the free agent cycled 12 h through the free models on broker-costs-comparison; now one model (opencode/big-pickle), one run of at most an hour; the first failed hour restarts the container and runs the same topic again, the second marks it failed; the harvester was restarted
2026-10-07 · Keep the free agents busy; keep the owner's answers · SMALL · DONE · with nothing waiting the Lab queues the idle topic (strategies we haven't tested, a random direction, random sources) at most every 10 minutes; topics marked `for: owner` (the two broker topics) are saved by the Manager as For you tasks and in research/owner/
2026-10-07 · Widen formations only on fully downloaded symbols · SMALL · DONE · the widened tests had used half-downloaded US500 and fetched the rest through the Trader, which the broker rate-limited; widening now needs one unbroken history 2016 to now and waits while a download runs; the 4 premature copies removed (they come back with all 16 symbols)
2026-10-07 · Add XRP, Solana and Monero (T-63, owner's choice) · SMALL · DONE · names checked through the Trader's new GET /symbols (XRPUSD, SOLUSD, XMRUSD), UTC day, rough wide costs; Pepperstone marks Monero unavailable
2026-10-07 · Fix the Trader's self-update (failing since 2026-10-06 07:07) · SMALL · DONE · its build folder pointed at a pruned git worktree, so every hourly update failed and the Trader ran day-old code; a stale folder is now rebuilt; the Trader redeployed on main (10:13 UTC, idle)
2026-10-06 · Let the Trader list the broker's symbols; config reaches it (owner session) · SMALL · DONE · `GET /symbols` (read-only, through the one login) and `TraderClient.symbols()`, so a new symbol is mapped from the broker's real names; the Trader's hourly self-update now also rebuilds on `config/` changes (its image copies the symbol maps and costs, which never reached it before)
2026-10-06 · Add six symbols for research; costs across brokers (owner asked) · SMALL · DONE · US500 (index_orb out of sample), GER40 (the European open), XAGUSD, AUDUSD, USDCAD (oil link), ETHUSD active, their M1 history downloading from 2016 through the Trader; cost estimates in config/costs.yaml (rough, IC Markets-like); US30 left out (index_orb lists it); the free agents' brief follows the active list; topics broker-costs-comparison (a cross-broker cost model) and best-broker-for-automated-trading (EU or US, any API, ranked with pros and cons) first in the list
