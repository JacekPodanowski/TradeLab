# TradeLab: what's left

## Rules for this file

- Only real tasks. [IDEAS.md](IDEAS.md) holds proposals for development and improvements, for the owner to decide; they become tasks here only when approved. No tables.
- Order: Rules · For you · Current · Later · History.
- **For you**: the owner's tasks, each `### Title` and a short description, no numbers.
- **Current**: every task that can be done now. Slots `### Agent 1`, `### Agent 2`, `### Agent 3`, one per session, so the owner can run them at once; each slot starts with the same prompt to paste, only the number changes (`You are Agent N: do every task assigned to you in TODO.md, following CLAUDE.md.`). The slot is only a grouping: under it are the real tasks (`#### T-nn · Title`: what to do, **Files** it writes, **Docs**, and **⚠ Careful** when it touches files or contracts another task uses).
- **Share the work equally.** Every slot holds about the same amount of work, in a package one session can finish: at most 3 tasks and never two big ones (for example one big, one big and one medium, one medium and two small, three small; small ≈ 1 h, medium ≈ a few hours, big ≈ a whole session). A new task goes to the free slot (not `WORKING`) with the least work. When the slots are full and there is still work that can be done now, open `### Agent 4` rather than overfill a slot or postpone the task; but aim for three.
- **Later**: only blocked tasks. Each says what blocks it (**Blocked by:** an owner's step, another task's result, a date). A task that can be done now never waits here. When its blocker goes away, it moves up to the free slot with the least work. Ids are never reused: a new task gets the highest id + 1.
- **Status lives here, under each slot.** A session takes its slot, renames the heading to `### Agent N · WORKING` and writes one line right under it: `Status: <what it does now, how it's going>`, kept current. It edits only its own slot.
- **A working slot is locked.** Nobody else adds, moves or changes the tasks in a `WORKING` slot, so its package isn't changed mid-way; new or unblocked tasks go to a free slot.
- **Editing another agent's file.** Fast work comes first: you may edit a file another agent is working on rather than wait, but leave a comment at the change (`# NOTE Agent N: changed X for Y`) and add a line `Touched <file>: <what>` under your own Status line.
- **Finish completely; don't hang.** A session doesn't leave its slot waiting for one more check, a long run or numbers to arrive. It finishes what it can now, and anything that can only be checked later (a real run's results, a check after a day on the demo) becomes a new small task: in a free slot if it can be done now, in Later with **Blocked by:** if not. Then the session finishes.
- **Cloud sessions leave the Lab's runs to a local agent.** A cloud session (claude.ai/code) has no `.env`, no `data/` and no running containers. It writes the code and runs `pytest -q` in a plain venv, nothing more. Every step that needs the real data, Docker or the Trader (a real run, `docker compose exec … pytest -q`, a worker pass) becomes a new small task for a local agent: what to run, what counts as passing, and which task it closes. The cloud task finishes; the local task closes it.
- **When you finish,** remove `· WORKING`, your Status line and your Touched lines. If you stop unfinished, change it to `· STOPPED` and say in the Status line what's left.
- Done: delete the task and add one line at the top of History: `date · T-nn · SMALL|BIG · DONE · what, in a few words`. Keep the 10 newest lines.

**Names:** the **Trader** is the trading bot (trades, keeps only its journal); the **Lab** is the PC that holds the history, runs research and analysis, and hosts the AI Manager ([CLAUDE.md](CLAUDE.md)).

## For you

### Two lines out of `.env`
`LAB_BARS_SOURCE` is no longer used (the Lab always gets its bars through the Trader: one token pair per app). Delete that line, and `LAB_CTRADER_*` if you added them.

### Send the partner draft
[z_inbox/TL-2026-09-30.md](z_inbox/TL-2026-09-30.md) (6 items); move it to `z_inbox/sent/` and paste their reply back.

## Current

Each agent has its prompt; all run at the same time. Nobody commits; the owner does.

### Agent 1

`You are Agent 1: do every task assigned to you in TODO.md, following CLAUDE.md.`

#### T-14 · The evolver's tracks, symbols and adjusted strategies, and proposals from segment findings

The evolver (T-06) tests whole variants: every optional filter on, every `tune` param ±1 step. Two parts of [EVOLUTION.md](docs/EVOLUTION.md) aren't built yet:
1. **§4a:**
   - snapshot `market.favorites` / `market.avoid` into each new version
   - drop a track (symbol@timeframe) whose verdict is `AVOID` after ≥ 100 trades, and a timeframe or symbol whose tracks are all `AVOID`; each drop counts as 1 change
   - **specialize:** a new adjusted family `<base>_<tag>` (`scope.type: adjusted`, `lineage.origin: specialize`) when a backtest tuned only on one symbol's data beats the general settings on it out of sample. Limits: `control/evolution.yaml` → `specialize`, and a handover once the adjusted family wins the symbol.
2. **§4 step 3:** use the analyzer's segment findings (T-10, `findings.csv`, BH) to order the candidates, so the search tries the changes the findings point to first. Every candidate still counts as a variant tried.

Keep the evolver's rules:
- one backtest per `step`
- the registry counts every variant, and BH runs over every variant ever tried in the family
- the holdout stays sealed
- a new file must pass `tradelab validate`
- the owner's statistics rules are never loosened

Tests:
- a track planted as `AVOID` is dropped
- a symbol with a planted edge is specialized once, within the weekly limit
- a family already at the adjusted cap gets none

Done when the full suite passes and the research worker ran it once on the Lab's data. BIG.

**Files:** `src/tradelab/evolver/`, `tests/unit/test_evolver.py`, `strategies/<base>_<tag>/` (origin specialize), `control/portfolio.yaml` (a new family's line, through `evolver/portfolio.py`).
**Docs:** [EVOLUTION.md](docs/EVOLUTION.md) §4a and §4.1, [STRATEGY_FORMAT.md](docs/STRATEGY_FORMAT.md) §3.1a (read).
**⚠ Careful:** the research worker calls `evolver.step` all the time: keep its signature and `data/evolver/` compatible. T-13 reads the same `events.jsonl`.

### Agent 2

`You are Agent 2: do every task assigned to you in TODO.md, following CLAUDE.md.`

#### T-15 · The evolver on 36 months: parallel backtests, backfill reuse, three walk-forward folds

The first real pass (T-06) refused 6 of 7 families under the evidence rule. Our SD is 1.1–1.9R per trade, so pinning E down to ±0.1R takes about 500–1,400 trades. The 8-month in-sample window of today's 12 months holds too few. A longer window gives more trades without loosening any rule. On the first pass's in-sample counts, 36 months passes donchian_trend, pdh_pdl_sweep, london_breakout and intraday_momentum; london_breakout_au needs about 60 months, index_orb more. Do all four together, so the search doesn't get 3× slower:

1. **36 months:** `validation.history_months: 36` in `control/evolution.yaml` (the Manager may tune it; note it in its comment).
2. **Parallel backtests:** the Lab has 8 cores and `evolver.step` runs one backtest at a time. Let a step run the todo units in a process pool (about 6 workers; a setting in `evolution.yaml`), still returning after a bounded amount of work so the research worker's rotation and `stop` keep working. Say in your Status line if the research container needs more CPUs in `docker-compose.yml`.
3. **Reuse the backfill's 3Y cells for the parent:** the backfill's 3Y period is the same 36 months before the holdout. When every track's 3Y cell exists with the same `costs_v` and dates, take the parent's in-sample and out-of-sample trades from its `trade_log` instead of backtesting it. This is only valid if a split continuous run matches separate runs (the warm-up and positions open at the boundary). Test that first; if it doesn't match, keep running the parent.
4. **Three walk-forward folds instead of one split:** 3 rolling (in-sample, out-of-sample) pairs over the 36 months. A variant passes only if the out-of-sample rules of EVOLUTION.md §4 step 4 hold in at least 2 of 3 folds, and on the pooled out-of-sample trades. Every fold's test counts in the registry.

Keep: the holdout sealed, one family per search, BH over every variant ever tried, `step(root, data, stop)` unchanged. Tests:
- the pool gives the same results as one process
- the fold rule refuses a variant that wins in only one fold
- the parent's trades from a 3Y cell equal a backtest's, or the evolver runs the parent

Done when the full suite passes and the worker has run one family search at 36 months; report its time and outcome. EVOLUTION.md §3 and §4.1 get the new numbers. BIG.

**Files:** `src/tradelab/evolver/` (search.py, a small pool helper), `tests/unit/test_evolver.py`, `control/evolution.yaml` (`history_months`, the pool size), `docker-compose.yml` (only the research service's CPU limit, if needed).
**Docs:** [EVOLUTION.md](docs/EVOLUTION.md) §3, §4 step 4, §4.1; [RESEARCH.md](docs/RESEARCH.md) (read: the backfill cells).
**⚠ Careful:** T-14 (Agent 1) works in `evolver/search.py` too: agree via NOTE comments, and keep `data/evolver/` compatible (a changed window re-searches every family, which is fine). T-13 (Later) compares against the 12-month costs-v1 pass: say in your Status line when the window changes.

### Agent 3

`You are Agent 3: do every task assigned to you in TODO.md, following CLAUDE.md.`

Free: when Agent 3 finishes, the next task that can be done now goes here.

#### T-09 · The AI Manager runs by itself

The gate and auto-merge workflows (`.github/workflows/`), the Manager routine (`agent/prompts/manager.md`), and git publish / pull on in `control/bot.yaml`, so the Manager reviews the BRIEF on schedule ([AI_TEAM.md](docs/AI_TEAM.md), [GITHUB.md](docs/GITHUB.md)). The token is ready (2026-09-30: fetch and a dry-run push from `lab-sync` work). Start with GITHUB.md step 2: `tradelab git publish --no-push`, check the commit (the first one adds all of `results/`, which isn't in git yet), push it once by hand, then switch `publish` / `pull` on.

**Files:** `.github/workflows/`, `agent/prompts/manager.md`, `control/bot.yaml` (the `git:` switches).
**Docs:** [AI_TEAM.md](docs/AI_TEAM.md), [GITHUB.md](docs/GITHUB.md).
**⚠ Careful:** `control/agents.yaml` and `control/safety.yaml` are the owner's: propose changes, never make them.

## Later

### T-12 · Review the Formationer's first full pass

The research worker tests the 34 formations one per rotation turn (started 2026-09-30 17:34 UTC; verdicts in each `formations/<id>.yaml`, `results/formations/INDEX.md` and the BRIEF `FORMS` line). When it has finished: read INDEX.md, name the strongest and weakest formations with their numbers (events, excess ATR, CI, q, backtest E), and check two things. (1) Do M5 formations with a real edge fail only because a 1-ATR stop is smaller than the costs? (USDJPY gotobi in a trial run: +0.62 ATR edge, −0.49R after costs; IDEAS.md → cost-aware bracket.) (2) The FDR total: `data/formations/tests.jsonl` also holds 13 tests from a trial pass on 2026-09-30, before the regime was fixed to year × hour (their verdicts were reset); they still count in BH's total, which is stricter, never looser. Say whether any formation's q would pass without them. Then add a FINDING to the partner draft (they asked which gold formations we tested: TL-2026-09-30 #2). SMALL.
**Blocked by:** the pass finishing (no `status: untested` or `testing` left in `formations/`).

**Files:** `z_inbox/TL-<date>.md`, the Manager's note; `formations/*.yaml` only through the Formationer.
**Docs:** [AI_TEAM.md → Formationer](docs/AI_TEAM.md#formationer-python-tool-formerly-the-patterner).

### T-13 · Read the evolver's first pass under costs v2

The research worker runs `evolver.step` in its rotation, with the current code and cost model. The first manual pass (2026-09-30) used costs v1. Its search results can't be reused, so the worker searches every family again (`data/evolver/state.json` → `done`, keys ending in `costs_v2`). All backfill cells are still costs v1, so the evolver's early evidence check is skipped and each family's parent is backtested first.

When every family has a `done` entry with `costs_v2`, read `data/evolver/events.jsonl`, `registry.jsonl` and the `duration_s` / `backtests` in `state.json`. Then:
- write in the daily note which families were refused by the evidence rule (n and ±), which were searched, any finding or new version, and the hours a full pass takes
- compare with the costs-v1 pass: 6 of 7 families refused by the evidence rule, and ema_pullback's 11 single-change variants found nothing (best d +0.02R), 31 min for 15 tracks
- if a version was written: check its lineage and that `tradelab validate` is clean.

SMALL.
**Blocked by:** the worker's first full evolver pass under costs v2. It takes several hours: about 30 min for each family the evidence rule doesn't refuse, and the evolver only gets its turn in the rotation.

**Files:** `research/journal/<date>.md` (the Manager's note), `z_inbox/TL-<date>.md` if it changes TL-2026-09-30 #6.
**Docs:** [EVOLUTION.md §4.1](docs/EVOLUTION.md).

### Rough, not yet packages
- Freeze L0–L4 (the foundation code), README Plan Phase 1. **Blocked by:** the week on the demo (from 2026-10-06).
- The VPS: [DOCKER.md → Move the Trader to a VPS](docs/DOCKER.md#move-the-trader-to-a-vps), then the automatic takeover when the VPS is offline for 15 minutes (the manual `tradelab trader takeover` exists). One token pair per app: the VPS and a standby Trader on the PC can't both hold it, so the takeover needs a design that hands the pair over (or a second Open API app). **Blocked by:** the owner's VPS and its token pair.
- Re-run the backfill grid under `costs_v` 2 (swaps, the rollover spread; T-10): every result before 2026-09-30 is v1 and not comparable. The Manager decides when (it takes the research worker for days).
- Review the partner's `mtf_pullback_xau` `python:` block, then `tradelab validate --run-python`. **Blocked by:** the file arriving from the partner.

## History

2026-09-30 · T-11 · SMALL · DONE · research jobs' sweep variants count in the evolver's BH total per family (as p = 1), with a test
2026-09-30 · T-06 · BIG · DONE · the evolver: single changes + a combo on IS, day-clustered paired test, BH over every variant ever tried, neighbours, OOS, validated v<N+1> + CHANGELOG, promote/retire writer, EVOLVER/EVOLUTION reports; real pass (costs v1): 6 of 7 families refused by the evidence rule, ema_pullback no finding, 31 min for 15 tracks
2026-09-30 · T-07 · BIG · DONE · backtest.run (= a backfill cell, never the holdout), research jobs (control/jobs → results/jobs, BRIEF JOBS line), the worker's rotation (backfill, jobs, evolver, Formationer), the hourly top-up through the Trader (one token pair) + BARS_STALE alert; cache current
2026-09-30 · T-10 · BIG · DONE · open_r from the Trader's per-position profit; the analyzer's MFE/MAE + regime tags, segment findings (BH), findings.csv, SVG charts; the backtester's swaps, spread by hour, stop/limit entries (costs_v 2)
2026-09-30 · T-08 · BIG · DONE · the Formationer: event study vs an hour × regime baseline, BH over every test, mini-backtest after costs, verdicts in formations/*.yaml, results/formations/, the BRIEF FORMS line
2026-09-30 · T-05 · BIG · DONE · the analyzer: metrics with day-clustered CIs, results/ BRIEF/SUMMARY/REVIEW/HEALTH, the panel on real data, the analyzer service
2026-09-30 · T-04 · BIG · DONE · the backtester (BackfillEngine, shadow outcomes); the backfill grid runs on real data
2026-09-30 · T-03 · BIG · DONE · Phase 1: execution on the demo (sizing, safety limits, stops, manager, reconciler, gaps), the Lab's journal tables and hash registry
2026-09-29 · T-02 · BIG · DONE · kick-off research: 34 formations, 11 compendium topics, DATA_SOURCES.md, 10 years of M1 history
2026-09-29 · T-01 · BIG · DONE · skeptic review of the whole app: research/TOOLS_AUDIT.md, I-001 to I-008
