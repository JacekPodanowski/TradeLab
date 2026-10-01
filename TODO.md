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
- **Cloud sessions leave the Lab's runs to a local agent.** A cloud session (claude.ai/code) has no `.env`, no `data/` and no running containers. It writes the code and runs the tests of what it changed in a plain venv (CLAUDE.md, Rules of work 10), nothing more. Every step that needs the real data, Docker or the Trader (a real run, `docker compose exec … pytest -q`, a worker pass) becomes a new small task for a local agent: what to run, what counts as passing, and which task it closes. The cloud task finishes, the session merges its branch into `main` and pushes it (CLAUDE.md, Rules of work 9), and the local task, on `main`, closes it.
- **When you finish,** remove `· WORKING`, your Status line and your Touched lines. If you stop unfinished, change it to `· STOPPED` and say in the Status line what's left.
- Done: delete the task and add one line at the top of History: `date · T-nn · SMALL|BIG · DONE · what, in a few words`. Keep the 10 newest lines.

**Names:** the **Trader** is the trading bot (trades, keeps only its journal); the **Lab** is the PC that holds the history, runs research and analysis, and hosts the AI Manager ([CLAUDE.md](CLAUDE.md)).

## For you

### Switch on the Manager's routine
[GITHUB.md §4](docs/GITHUB.md#4-the-managers-routine-the-gate-and-auto-merge-t-09), steps 1–4: the routine (prompt `agent/prompts/manager.md`, Opus high, 00:07 UTC, API trigger), the two repo secrets, auto-merge + a `main` ruleset requiring `ci / tests` with your admin role and the Claude app on its bypass list (so the Lab and cloud sessions can still push), the `manager` label. The Lab's publishing and pulling are on and checked (T-36). Step 1 is prepared: the routine "TradeLab Manager (deep review)" (https://claude.ai/code/routines/trig_01LSjFFVTdyQGhLpjeMxvZuF: the prompt, Opus 5.5, daily 00:07 UTC) exists **disabled**; on its page add the API trigger (and effort high), then enable it once the secrets are in. Steps 2–4 (secrets, ruleset, label) need your GitHub admin access, and nobody has looked at the Actions tab yet: check that the `lab: …` pushes start no `ci` run and that `brain-gate` runs on a pushed BRIEF.

### Let the local agent drive the demo Trader for the stop-order check (T-38)
The permission check stopped T-38 mid-way: it treats commands against the Trader as a production deploy. The setup was rolled back (the Trader is on its original bundle, no order was placed). Allow those Trader commands for the local agent (or run the steps yourself) and T-38 can run.

## Current

2026-10-01: the cloud session did every agent task (T-23, T-25, T-26, T-22, T-27, T-09, T-15, T-14), one batch at a time, and merged them into `main`. What needs the Lab's data, Docker or the Trader is below under **Local agent**, one task per batch, in order. T-33 (I-014), T-34 (I-010 a) and T-39 (the backfill rerun + I-013) are done too; their Lab checks are T-37, T-38 and T-40. The local agent did T-32, T-36, T-40, T-28 and T-37 (dry run) the same day; the rerun's 1Y/3Y cells are done, which unblocks T-41 and T-29. `data/` stays on the PC (publishing it was refused by the permission check as a possible credential leak; `data/lab/` holds the account login), so **T-43 first**: the Lab writes the summaries the other tasks need into `results/`, which it already publishes. Then T-41, T-13, T-30 and T-31 read `results/` in the cloud; T-29 and T-12 are cloud work already; only T-38 needs the PC.

### Agent 1

`You are Agent 1: do every task assigned to you in TODO.md, following CLAUDE.md.`

#### T-43 · The Lab writes the summaries cloud tasks need into results/ (makes T-41, T-13, T-30, T-31 cloud work)

Cloud code task, MEDIUM. Never raw `data/` (it stays private), only aggregates, R and counts, no account ids:
1. `results/BACKFILL.md`: per family and period, the costs-v1 mean R per trade and N next to the current one (from each cell's `previous` in `data/research/backfill/state.json`), and which 5Y/10Y tracks were re-gated. (T-41)
2. `results/EVOLVER.md`, written by the research worker after each evolver step: per family the last search (`done` key, `duration_s`, `backtests`, `from_cells`, outcome and why), the last 30 `events.jsonl` lines (NEW, SEARCH, drops with `change`, specialize `symbol`), the `oos_fold` rows of the last search from `registry.jsonl`, and whether the evolver waits (`waiting.evolver`). (T-13, T-30, T-31)
3. `results/LAB.md` gets one line: the research worker's CPU workers (`backfill.workers`, `parallel.workers`).
Tests with the code; GITHUB.md §3 lists the new files. Then the Local agent checks one real publish (a small task).

#### T-41 · The rerun's 1Y and 3Y are done: compare old and new costs, then the evolver starts
**Blocked by:** T-43 (do it right after, in this slot; it reads `results/BACKFILL.md`'s old-cost columns instead of the `*.costs_v1.json` files).

When `waiting.evolver` is gone from `tradelab research status` (no 1Y/3Y cell from cost model 1 left): one paragraph in `research/journal/<date>.md` from `results/BACKFILL.md` and the kept `*.costs_v1.json` files: per family, the 3Y mean R per trade under costs 1 and 2 (how much swaps and the rollover spread cost; which families changed sign), and which 5Y/10Y tracks were re-gated (newly skipped, newly promising). Then check the evolver took its turn (`data/evolver/events.jsonl`: a `SEARCH` after the rerun) and that its first parent used the cells (`from_cells` > 0 in `state.json`). A FINDING for the partner draft if costs changed a verdict. SMALL.

#### T-29 · Check batch 2 on the Lab: the inverter's first real case (closes T-22)

On `main`.
1. **T-22, pdh_pdl_sweep:** its backfill cells are rerun under costs v2 by T-39/T-40 (they carry `cost_r` then). When they are done, read the BRIEF's `INVERT` line. If pdh_pdl_sweep is listed: `tradelab strategy invert pdh_pdl_sweep@v1 --drop-management` (it has a break-even, so it's judged on its `no_manage` shadow), `tradelab validate`, merge it: the Lab's backfill tests the new family by itself (its cells appear in `data/research/backfill/`). Either way, one paragraph in `research/journal/<date>.md`: the gate's numbers (n, E, the interval's top, costs per trade, the flip) and the outcome.
Done: one History line for T-29 with the numbers. SMALL.
Note 2026-10-01: today's BRIEF INVERT line lists only formations (nas100_opex_pin, btc_weekend_monday_fade +4), not pdh_pdl_sweep.

### Local agent

`You are the local agent: do every task under "Local agent" in TODO.md, following CLAUDE.md. You have the Lab's data, Docker and the Trader; the cloud session wrote the code.`

Each task: on `main` (`git checkout main && git pull`), run what it says, report the numbers in its own line under it, and close the cloud task it names (History). The Lab pulls `main` and restarts its workers on new code by itself (T-36): a task's "restart" step is only needed for the Trader and the dashboard.

#### T-38 · Stop and limit entries on the demo Trader (closes T-34)

On `main`, after T-37 (the same Trader rebuild runs T-34's code). The Trader now places `open.<side>.order: {type: stop | limit, price, expire_bars}` entries as pending orders like the backtester (STRATEGY_FORMAT.md §3.8). No strategy in the library uses them, so check with a throw-away file the owner never deploys for real. **The Lab publishes `strategies/` and `control/portfolio.yaml` by itself (T-36): first set `git.publish: false` in `control/bot.yaml` on the PC (not committed) so the check file never leaves the PC**, and set it back in step 4.
1. A copy of one simple family as `strategies/zz_pending_check/v1.tsf.yaml` (new `meta.id: zz_pending_check`, EURUSD M5 only) with `open.long.order: {type: stop, price: "close + 20 * atr", expire_bars: 2}`, so the price is far away and won't fill. `tradelab validate` clean. Add `zz_pending_check: {enabled: true}` to `control/portfolio.yaml` **on the PC only, not committed**, and `docker compose exec lab-sync tradelab trader push-config`.
2. At its next signal: the decision row says `PENDING` with an `order_id`; the cTrader app (or `tradelab trader status`) shows one pending buy stop with SL and TP and an expiry; `"pending": 1` in the Trader's status.
3. Two M5 bars later: a decision `EXPIRED` (or `REPLACED` if it signalled again), the order is gone at the broker, `"pending": 0`. Nothing filled, no position.
4. Remove the family from `control/portfolio.yaml` and push the config again; delete `strategies/zz_pending_check/`; `git status` shows nothing from the check; only then put `git.publish` back (`git checkout control/bot.yaml`). Say whether anything surprised you (the broker refusing the order, the expiry not set).
Done: one History line for T-38 (placed, expired or replaced, cancelled at the broker). SMALL.
**Waits for:** the owner (For you): on 2026-10-01 the permission check refused the Trader commands after step 1; everything was rolled back. The Trader already runs T-34's code (rebuilt 14:46 UTC).

## Later

### T-12 · Review the Formationer's first full pass

The research worker tests the 34 formations one per rotation turn (started 2026-09-30 17:34 UTC; verdicts in each `formations/<id>.yaml`, `results/formations/INDEX.md` and the BRIEF `FORMS` line). When it has finished: read INDEX.md, name the strongest and weakest formations with their numbers (events, excess ATR, CI, q, backtest E), and check two things. (1) Do M5 formations with a real edge fail only because a 1-ATR stop is smaller than the costs? (USDJPY gotobi in a trial run: +0.62 ATR edge, −0.49R after costs; IDEAS.md → cost-aware bracket.) (2) The FDR total: the evidence ledger's pool `formations` also holds the 13 tests of a trial pass on 2026-09-30 and every test of the year-tercile study (before I-013's trailing regime; those verdicts were tested again); they all still count in BH's total, which is stricter, never looser. Say whether any formation's q would pass counting only the study-2 tests, and compare the study-1 and study-2 verdicts (how many changed; the look-ahead's effect). (3) The inverses (T-42): which formations moved against their claim, and did their inverse pay after costs (`formations/*_inverse.yaml`)? A confirmed inverse is a strategy idea for the Manager (task B). Then add a FINDING to the partner draft (they asked which gold formations we tested: TL-2 #2). SMALL.
**Blocked by:** the pass finishing under the trailing regime: no `status: untested` or `testing` left in `formations/`, and every verdict's `results` has `study_v: 2`.

**Files:** `DRAFT - TL-<n>.md`, the Manager's note; `formations/*.yaml` only through the Formationer.
**Docs:** [AI_TEAM.md → Formationer](docs/AI_TEAM.md#formationer-python-tool-formerly-the-patterner).

### T-13 · Read the evolver's first pass under costs v2

The research worker runs `evolver.step` in its rotation, with the current code and cost model. The first manual pass (2026-09-30) used costs v1. Its search results can't be reused, so the worker searches every family again (`data/evolver/state.json` → `done`, keys ending in `costs_v2|ev1`: the new evidence rules search every family again). It waits until the backfill's 1Y/3Y cells are rerun under costs v2 (T-39/T-40), then uses them for its early evidence check and its parents' trades.

When every family has a `done` entry with `costs_v2|ev1`, read `data/evolver/events.jsonl`, `registry.jsonl` and the `duration_s` / `backtests` in `state.json`. Then:
- write in the daily note which families were refused by the evidence rule (n and ±), which were searched, any finding or new version, and the hours a full pass takes
- compare with the costs-v1 pass: 6 of 7 families refused by the evidence rule, and ema_pullback's 11 single-change variants found nothing (best d +0.02R), 31 min for 15 tracks
- note that the window is now 36 months with 3 OOS folds (T-15), so the number of trades and the time per search aren't comparable one to one
- if a version was written: check its lineage and that `tradelab validate` is clean.

SMALL.
**Blocked by:** T-43 and T-41, then the worker's first full evolver pass under costs v2 (several hours: the evolver only gets its turn in the rotation).

**Files:** `research/journal/<date>.md` (the Manager's note), `DRAFT - TL-<n>.md` if it changes TL-2 #6.
**Docs:** [EVOLUTION.md §4.1](docs/EVOLUTION.md).

### T-30 · Check batch 3 on the Lab: one evolver search at 36 months (closes T-15)

On `main`. The evolver now reads 36 months (3 OOS folds, 5-day embargo), runs 6 backtests side by side (`parallel.workers`, a process pool), and takes the parent's trades from the backfill's 3Y cells when they split exactly.
1. `docker compose restart research` (not needed if T-36's reload already restarted it on this code). A search in flight from before is dropped once ("the window now has walk-forward folds") and starts again; every family is searched again (the window changed).
2. (Cloud: read `results/EVOLVER.md`, T-43.) Let the worker run one family search to its end (`data/evolver/state.json` → `done.<family>`). Report: `duration_s`, `backtests`, `from_cells`, the outcome and its why, and in `registry.jsonl` the three `oos_fold` rows if it got that far. Watch `docker stats tradelab-research` once during the search: the CPU should go well above 100% (the pool); if the container is limited, say so (no limit is set in `docker-compose.yml` today).
3. T-13's comparison point changed: the costs-v1 pass was 12 months; note in the daily note that searches are 36 months from now on.
Done: one History line for T-30 with the numbers. SMALL.
**Blocked by:** the evolver's first search after the rerun (T-41).

### T-31 · Check batch 4 on the Lab: drops, specialize and handover on real data (closes T-14)

On `main`. Do T-30 first (the same restart covers this code).
1. While the worker's evolver searches every family again (36 months), watch `data/evolver/events.jsonl` for drops (`NEW` with a `change` like `-EURUSD@M5` or `-M5 (timeframe)`) and for `SEARCH` events with a `symbol` (specialize searches start only after a family's general search of the window, only for families trading 2+ symbols, at most one new adjusted family a week).
2. If a version or an adjusted family was written: `tradelab validate` is clean, its `meta.lineage` names the change, and an adjusted one has its line in `control/portfolio.yaml`. Report each with its evidence line.
3. `results/data/findings.csv` exists (the analyzer writes it nightly): the search's candidate order follows it (the first candidates of a search in `registry.jsonl`).
4. Handover can't happen until an adjusted family has live trades; nothing to check yet, say so.
Done: one History line for T-31 with what was dropped, specialized or refused (and why). SMALL.
**Blocked by:** T-30.

### Rough, not yet packages
- Freeze L0–L4 (the foundation code), README Plan Phase 1. **Blocked by:** the week on the demo (from 2026-10-06).
- The VPS: [DOCKER.md → Move the Trader to a VPS](docs/DOCKER.md#move-the-trader-to-a-vps), then the automatic takeover when the VPS is offline for 15 minutes (the manual `tradelab trader takeover` exists). One token pair per app: the VPS and a standby Trader on the PC can't both hold it, so the takeover needs a design that hands the pair over (or a second Open API app). **Blocked by:** the owner's VPS and its token pair.
- Review the partner's `mtf_pullback_xau` `python:` block, then `tradelab validate --run-python`. **Blocked by:** their `python:` block with `trend_label`, `swing_structure`, `momentum_label` (validated as sent 2026-10-01: no python block; asked in TL-2 #12).

## History

2026-10-01 · T-37 · SMALL · DONE (local) · repair-trades: 39 checked, 2 differ (R in the 4th decimal), 0 without deals, 0 failed; written (owner: demo), second dry run 0 differ
2026-10-01 · T-28 · SMALL · DONE (local) · research/analyzer on new code, Trader rebuilt (T-26/T-33/T-34 code); ledger 147 rows, BRIEF `EVIDENCE eta 3 | finding α 0.1 | forward 0/0`; MANAGEMENT has the SD columns; DRAFT - TL-3 started (first costs-v2 numbers + the regime FIX)
2026-10-01 · T-40 · SMALL · DONE (local) · costs-v2 rerun of 152 stale cells in ~60 min (≈150 cells/h, 6 then 4 side by side, ~580% CPU at 6, memory steady), 1Y/3Y done, evolver no longer waits; 4 old BTCUSD 10Y failures (adx on months before BTC's first bar) fixed and retried; `*.costs_v1.json` kept; no inverse formation yet (inside_bar_breakout's inverse passed decide, backtest running)
2026-10-01 · T-36 · SMALL · DONE (local) · Docker suite green (680), first publish (results/LAB.md), publish+pull on; a remote push reached all 3 workers in 4 min 23 s; straight log, ahead/behind 0, no GIT_FAILED; fixed LAB.md committing every hour (names the last src/ change); backfill+evolver now 4 workers (owner)
2026-10-01 · T-32 · SMALL · DONE (local) · mailbox renumbered (TL-1, TL-2, TB-1) and pushed, no new letter from the partner, TB-1 marked read; status: no draft, next TL-3, TL-2 unread by them
2026-10-01 · T-42 · SMALL · DONE (owner: "try to invert formations") · a formation moving against its claim (decide.formation on the negated excess, same trial) is rejected "moves the other way" and its inverse is tested in the same step (mini-backtest after costs) → formations/<id>_inverse.yaml; the INVERT screen read `ci95` only (never listed a formation): fixed
2026-10-01 · T-39 · MEDIUM · DONE (cloud; Lab start T-40) · the backfill reruns cells of an older cost model (stale: fresh dates, old file kept, 5Y/10Y re-gated, `backfill.rerun_old_costs`), fresh cells 6 side by side through the evolver's pool (same numbers, tested), the evolver waits for the 1Y/3Y rerun, the analyzer reads only current-cost cells; I-013: the Formationer's regime from the previous 60 trading days only, old-study verdicts re-tested
2026-10-01 · T-34 · MEDIUM · DONE (cloud; demo check T-38) · the Trader places stop and limit entries like the backtester (I-010 a): `strategy/orders.py` shared, pending with stops + broker expiry, EXPIRED / REPLACED / ORDER_GONE, a fill → tracked position via the poll, pending risk in the safety limits, kept across a restart; tests on the sim broker
2026-10-01 · T-33 · MEDIUM · DONE (cloud; real dry run T-37) · `tradelab trader repair-trades` (I-014): closed trades rebuilt from the broker's deals via the Trader's read-only `GET /deals` and the reconciler's own `close_figures`; dry run by default, `--write` → `trade_fixes` (backup, lock), applied by `read.trades`; tests with planted wrong rows
2026-10-01 · T-35 · MEDIUM · DONE (cloud; switch-on and check: T-36) · the Lab's autocommit: publishes everything it writes (results/ + LAB.md, Z_Communication/, formations/, strategies/ without _inbox/, its portfolio lines), pull and publish bring main in by rebase (a conflict changes nothing, GIT_FAILED), Lab workers restart on main's new src/ (`git.reload_code`), CI skips the Lab's report pushes; CLAUDE.md rule 10 (targeted tests)
