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
[GITHUB.md §4](docs/GITHUB.md#4-the-managers-routine-the-gate-and-auto-merge-t-09), steps 1–4: the routine (prompt `agent/prompts/manager.md`, Opus high, 00:07 UTC, API trigger), the two repo secrets, auto-merge + a `main` ruleset requiring `ci / tests` with your admin role and the Claude app on its bypass list (so the Lab and cloud sessions can still push), the `manager` label. The local agent switches the Lab's publishing on without waiting for this (T-36); the Manager's runs need these steps.

## Current

2026-10-01: the cloud session did every agent task (T-23, T-25, T-26, T-22, T-27, T-09, T-15, T-14), one batch at a time, and merged them into `main`. What needs the Lab's data, Docker or the Trader is below under **Local agent**, one task per batch, in order. T-33 (I-014), T-34 (I-010 a) and T-39 (the backfill rerun + I-013) are done too; their Lab checks are T-37, T-38 and T-40. No agent task is open now: Agent slots open again when a new task comes up.

### Local agent

`You are the local agent: do every task under "Local agent" in TODO.md, following CLAUDE.md. You have the Lab's data, Docker and the Trader; the cloud session wrote the code.`

Each task: on `main` (`git checkout main && git pull`), run what it says, report the numbers in its own line under it, and close the cloud task it names (History). Order: T-32, T-36 (it runs the one full Docker test suite for all of them and switches the autocommit on), T-40 (the rerun starts: research time matters most), then the rest. Once T-36 is done the Lab pulls `main` and restarts its workers on new code by itself: a later task's "restart" step is then only needed for the Trader and the dashboard.

#### T-32 · Renumber the mailbox; TL-2 goes to the partner by hand (owner, 2026-10-01)

On `main`. The owner changed the message ids to one count per side (TL-1, TL-2 … / TB-1, TB-2 …). The owner merged the TL-3 draft into TL-2 and sent it to the partner by hand on 2026-10-01 (they don't know the shared repo yet; TL-2 #8 proposes it): `Z_Communication/tradelab/NEW-TL-2.md`, 16 items (#3 the new numbering, #12–#16 the answers to TB-1). The cloud session renamed the files in `Z_Communication/` (TL-M001 → TL-1, TL-M003 → TL-2, TB-M002 → TB-1: names and header ids). Run in the project root:
1. `tradelab partner sync`. If a new letter from them arrived, tell the owner in one line.
2. `tradelab partner renumber`: commits the renames and TL-2's new text in the mailbox and pushes them (the files here are changed already; it says `committed and pushed`, or `nothing to commit`).
3. `tradelab partner read TB-1`: TB-1 is answered (TL-2 #12–#16) and filed (docs/PARTNER.md, IDEAS I-013, T-25/T-26).
4. `tradelab partner status`: no draft, `next_id` TL-3, TL-2 under `ours_not_read_by_them`.
Done: one History line for T-32. SMALL.

#### T-36 · Switch on the Lab's autocommit and check it end to end (closes T-35, T-09's publishing part)

On `main`. The cloud session built it (2026-10-01, [GITHUB.md §3 and §5](docs/GITHUB.md#5-cloud-sessions-and-the-lab)): the Lab commits what it writes (`results/` with the new `results/LAB.md`, `Z_Communication/`, `formations/`, `strategies/` but never `strategies/_inbox/`, `control/portfolio.yaml`) and pushes it hourly; it pulls `main` every 5 min, replaying its own unpushed commits on top (no merge commits; a conflict changes nothing and raises `GIT_FAILED`); lab-sync, research and analyzer restart by themselves when a pull brings new `src/`. Cloud: targeted tests green (test_gitsync, test_codeversion, the worker tests). In the project root on the PC:
1. **Checkout:** `git checkout main && git pull`. `git status`: nothing modified outside the publish paths (stash or commit your own work first: the Lab refuses to pull over it). `.env` has `GIT_TOKEN` (GITHUB.md §1; don't print it).
2. **Tests, once for every local task:** `docker compose up -d` (picks up the new code), then `docker compose exec lab-sync pytest -q`: green (about 10 min). A failure here and not in the cloud is the container's: report it. T-28 to T-31 don't repeat this.
3. **Dry run:** `docker compose exec lab-sync tradelab git status --fetch`: `branch: main`, `token: true`, `behind: 0`, `reload_code: true`, the five publish paths. Then `docker compose exec lab-sync tradelab git publish --no-push` and `git show --stat HEAD`: only files under the publish paths, nothing from `data/`, `.env` or `strategies/_inbox/`; the message reads `lab: results N, … (… UTC)`. Look through the diff for anything that must not leave the PC (an account number, a money amount, an e-mail address, a token): if you find one, `git reset --soft HEAD~1`, stop and tell the owner.
4. **First push, then switch on:** `docker compose exec lab-sync tradelab git publish` (pushes). In `control/bot.yaml` set `git.publish: true` and `git.pull: true`; `git commit -m "Lab: publish and pull on (T-36)" control/bot.yaml && git push`. lab-sync reads it on its next tick (no restart needed).
5. **Check publish:** `docker compose restart lab-sync` (its first tick publishes at once). Within a minute GitHub's `main` has a `lab: …` commit by `tradelab-lab`, and `results/LAB.md` there shows `checkout: main @ <commit>` and lab-sync, research and analyzer on that commit. The Actions tab: no `ci` run for that push (results only), and if it changed `results/BRIEF.md`, a `brain-gate` run whose summary says wake true / false and why.
6. **Check pull and the code reload** (a stand-in for a cloud session's merge): in a second clone (`git clone <the repo's URL> /tmp/tl-check`), add one comment line to `src/tradelab/codeversion.py`, commit `test: Lab reload check (T-36)`, push. Within about 6 minutes: `docker compose logs --since 10m lab-sync research analyzer | grep -i "new code"` shows each of the three exiting, `docker compose ps` shows them up again, and after the next publish (or `docker compose restart lab-sync`) `results/LAB.md` on GitHub shows all three on the new commit. Then `git revert HEAD && git push` in the clone (a second reload), and delete the clone.
7. **Check that main is brought in, not merged over:** while research runs (it writes results/ and formations/), push any small change from the clone to a file the Lab doesn't write (e.g. a line in `research/journal/<today>.md`). After the Lab's next publish, `git log --oneline --graph -8 origin/main` is a straight line (no merge commit) holding both, and `docker compose exec lab-sync tradelab git status`: `ahead: 0, behind: 0`. No `GIT_FAILED` in `data/lab/alerts.jsonl`.
8. If the owner has set the `main` ruleset (GITHUB.md §4 step 3) by now: the Lab's push in step 5 went through (its token is the admin's, on the bypass list). If it was refused, tell the owner which step is missing.
Done: one History line for T-36: the first publish commit (files), the minutes from the test push to all three workers on it, and the straight log. SMALL.

#### T-40 · Start the backfill rerun under costs v2 and check it runs right (closes T-39)

On `main`, after T-36 (the research worker restarts on the new code by itself; else `docker compose restart research`). T-39 built it ([RESEARCH.md → Backfill](docs/RESEARCH.md#backfill)): every done cell from cost model 1 (all 190 of them) is `stale` and runs again, 1Y then 3Y (5Y/10Y re-gated on the new 3Y), 6 cells side by side (`backfill.workers` in `control/bot.yaml`); the evolver waits until no 1Y/3Y cell from cost model 1 is left; the Formationer re-tests every formation verdict from the old study (I-013) after the untested ones. Cloud: targeted tests green (backfill, backtest, formationer, analyzer, worker).
1. `docker compose exec research tradelab research status`: the job reads `backfill 6 cells side by side (…)`, and `waiting.evolver` says how many 1Y/3Y cells it waits for.
2. `docker stats tradelab-research` once: CPU well above 100% (6 processes), memory steady. If the PC struggles (memory near its limit, the Trader's or the panel's response slow), set `backfill.workers: 4` in `control/bot.yaml`, commit and push it, and say so.
3. After an hour: `results/BACKFILL.md` counts fewer `stale` cells; for one rerun cell `data/research/backfill/<family>/v1/` holds both `<…>_1Y.json` (with `"costs_v": 2`) and `<…>_1Y.costs_v1.json`. Report the cells done per hour and the hours left for 1Y + 3Y (cells left ÷ rate). Failed cells: their `error` in `state.json`.
4. `results/formations/INDEX.md`: formations still untested come first; formations re-tested later carry `study_v: 2` in their `results:`. A formation whose market moves against its claim now gets its inverse tested in the same step (T-42): watch for `formations/<id>_inverse.yaml` (nas100_opex_pin is the likely first: −0.99 ATR, q 0.066 under the old study) and name each with its verdict.
Done: one History line for T-40 (cells per hour, hours left, failures). SMALL.

#### T-28 · Check batch 1 on the Lab, then switch the evidence system on (closes T-23, T-25, T-26)

On `main`, after T-36 (it ran the Docker tests). Here:
1. T-23 step 3: `docker compose restart research analyzer` (only these two: the evolver's and the Formationer's locks), then rebuild the Trader at a quiet moment so it runs T-26's fix (the limits read the account at each bar close): `docker compose -f deploy/trader/compose.yml up -d --build` (its code is in its image: a restart alone keeps the old code; T-37 needs the same rebuild, so one rebuild covers both).
2. T-23 step 4, the real run: one formation through the gates (the evolver's search waits for the backfill rerun, T-40; its gates are checked in T-30). Report the BRIEF `EVIDENCE` line and the size of `data/evidence/ledger.jsonl`. The worker no longer starts a calibrator job when it isn't due (`calibrate.due`): the status shows "nothing to do" again when idle.
3. T-25: open one `results/families/<x>.md` with live trades and check the MANAGEMENT table has the three SD columns (empty until the M1 cache covers the trades).
4. T-23 step 5: start the next partner draft, `DRAFT - TL-3.md`, with the first real numbers (TL-2 went out 2026-10-01; its #7 says "the first results on our real data follow"), and a FIX item: their trailing-window regime (TB-1 #18, our TL-2 #14) is built (I-013), every formation is re-tested under it, and the backfill reruns under costs v2.
Done: one History line for T-28 with the numbers. SMALL.

#### T-37 · The first trade repair on the real journal: a dry run (closes T-33)

On `main`, after T-36. `tradelab trader repair-trades` (T-33, I-014) rebuilds every closed trade from the broker's deals through the Trader's new read-only `GET /deals` route; the journal rows are never edited, corrections go to the table `trade_fixes`. The Trader needs the new route: rebuild and restart it at a quiet moment (`docker compose -f deploy/trader/compose.yml up -d --build`, no open positions mid-entry), then:
1. `docker compose exec lab-sync tradelab trader repair-trades` (a dry run). Report: how many trades were checked, how many differ (and in which fields), how many have no deals at the broker (older than its 26-week deal lookup), how many failed, and which days' totals move (the dates and the number of trades; **no money amounts** in anything that leaves the PC).
2. If rows differ: give the owner the list (it stays on the PC) and **don't** write. `--write` only after the owner has read it and says so; then the run prints the backup file, a second dry run says `0 differ`, and the next analyzer run shows the corrected figures.
3. If nothing differs: say so; nothing to write.
Done: one History line for T-37 (checked, differ, no deals, failed; written or waiting for the owner). SMALL.

#### T-38 · Stop and limit entries on the demo Trader (closes T-34)

On `main`, after T-37 (the same Trader rebuild runs T-34's code). The Trader now places `open.<side>.order: {type: stop | limit, price, expire_bars}` entries as pending orders like the backtester (STRATEGY_FORMAT.md §3.8). No strategy in the library uses them, so check with a throw-away file the owner never deploys for real. **The Lab publishes `strategies/` and `control/portfolio.yaml` by itself (T-36): first set `git.publish: false` in `control/bot.yaml` on the PC (not committed) so the check file never leaves the PC**, and set it back in step 4.
1. A copy of one simple family as `strategies/zz_pending_check/v1.tsf.yaml` (new `meta.id: zz_pending_check`, EURUSD M5 only) with `open.long.order: {type: stop, price: "close + 20 * atr", expire_bars: 2}`, so the price is far away and won't fill. `tradelab validate` clean. Add `zz_pending_check: {enabled: true}` to `control/portfolio.yaml` **on the PC only, not committed**, and `docker compose exec lab-sync tradelab trader push-config`.
2. At its next signal: the decision row says `PENDING` with an `order_id`; the cTrader app (or `tradelab trader status`) shows one pending buy stop with SL and TP and an expiry; `"pending": 1` in the Trader's status.
3. Two M5 bars later: a decision `EXPIRED` (or `REPLACED` if it signalled again), the order is gone at the broker, `"pending": 0`. Nothing filled, no position.
4. Remove the family from `control/portfolio.yaml` and push the config again; delete `strategies/zz_pending_check/`; `git status` shows nothing from the check; only then put `git.publish` back (`git checkout control/bot.yaml`). Say whether anything surprised you (the broker refusing the order, the expiry not set).
Done: one History line for T-38 (placed, expired or replaced, cancelled at the broker). SMALL.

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
**Blocked by:** the rerun (T-41), then the worker's first full evolver pass under costs v2 (several hours: the evolver only gets its turn in the rotation).

**Files:** `research/journal/<date>.md` (the Manager's note), `DRAFT - TL-<n>.md` if it changes TL-2 #6.
**Docs:** [EVOLUTION.md §4.1](docs/EVOLUTION.md).

### T-41 · The rerun's 1Y and 3Y are done: compare old and new costs, then the evolver starts

When `waiting.evolver` is gone from `tradelab research status` (no 1Y/3Y cell from cost model 1 left): one paragraph in `research/journal/<date>.md` from `results/BACKFILL.md` and the kept `*.costs_v1.json` files: per family, the 3Y mean R per trade under costs 1 and 2 (how much swaps and the rollover spread cost; which families changed sign), and which 5Y/10Y tracks were re-gated (newly skipped, newly promising). Then check the evolver took its turn (`data/evolver/events.jsonl`: a `SEARCH` after the rerun) and that its first parent used the cells (`from_cells` > 0 in `state.json`). A FINDING for the partner draft if costs changed a verdict. SMALL.
**Blocked by:** the rerun's 1Y and 3Y cells (T-40 says how long).

### T-29 · Check batch 2 on the Lab: the inverter's first real case (closes T-22)

On `main`.
1. **T-22, pdh_pdl_sweep:** its backfill cells are rerun under costs v2 by T-39/T-40 (they carry `cost_r` then). When they are done, run the analyzer (`docker compose restart analyzer` or its next run) and read the BRIEF's `INVERT` line. If pdh_pdl_sweep is listed: `tradelab strategy invert pdh_pdl_sweep@v1 --drop-management` (it has a break-even, so it's judged on its `no_manage` shadow), `tradelab validate`, then backtest `pdh_pdl_sweep_inv@v1` like a new family. Either way, one paragraph in `research/journal/<date>.md`: the gate's numbers (n, E, the interval's top, costs per trade, the flip) and the outcome.
Done: one History line for T-29 with the numbers. SMALL.
**Blocked by:** pdh_pdl_sweep's 3Y cells under costs v2 (T-40's rerun).

### T-30 · Check batch 3 on the Lab: one evolver search at 36 months (closes T-15)

On `main`. The evolver now reads 36 months (3 OOS folds, 5-day embargo), runs 6 backtests side by side (`parallel.workers`, a process pool), and takes the parent's trades from the backfill's 3Y cells when they split exactly.
1. `docker compose restart research` (not needed if T-36's reload already restarted it on this code). A search in flight from before is dropped once ("the window now has walk-forward folds") and starts again; every family is searched again (the window changed).
2. Let the worker run one family search to its end (`data/evolver/state.json` → `done.<family>`). Report: `duration_s`, `backtests`, `from_cells`, the outcome and its why, and in `registry.jsonl` the three `oos_fold` rows if it got that far. Watch `docker stats tradelab-research` once during the search: the CPU should go well above 100% (the pool); if the container is limited, say so (no limit is set in `docker-compose.yml` today).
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

2026-10-01 · T-42 · SMALL · DONE (owner: "try to invert formations") · a formation moving against its claim (decide.formation on the negated excess, same trial) is rejected "moves the other way" and its inverse is tested in the same step (mini-backtest after costs) → formations/<id>_inverse.yaml; the INVERT screen read `ci95` only (never listed a formation): fixed
2026-10-01 · T-39 · MEDIUM · DONE (cloud; Lab start T-40) · the backfill reruns cells of an older cost model (stale: fresh dates, old file kept, 5Y/10Y re-gated, `backfill.rerun_old_costs`), fresh cells 6 side by side through the evolver's pool (same numbers, tested), the evolver waits for the 1Y/3Y rerun, the analyzer reads only current-cost cells; I-013: the Formationer's regime from the previous 60 trading days only, old-study verdicts re-tested
2026-10-01 · T-34 · MEDIUM · DONE (cloud; demo check T-38) · the Trader places stop and limit entries like the backtester (I-010 a): `strategy/orders.py` shared, pending with stops + broker expiry, EXPIRED / REPLACED / ORDER_GONE, a fill → tracked position via the poll, pending risk in the safety limits, kept across a restart; tests on the sim broker
2026-10-01 · T-33 · MEDIUM · DONE (cloud; real dry run T-37) · `tradelab trader repair-trades` (I-014): closed trades rebuilt from the broker's deals via the Trader's read-only `GET /deals` and the reconciler's own `close_figures`; dry run by default, `--write` → `trade_fixes` (backup, lock), applied by `read.trades`; tests with planted wrong rows
2026-10-01 · T-35 · MEDIUM · DONE (cloud; switch-on and check: T-36) · the Lab's autocommit: publishes everything it writes (results/ + LAB.md, Z_Communication/, formations/, strategies/ without _inbox/, its portfolio lines), pull and publish bring main in by rebase (a conflict changes nothing, GIT_FAILED), Lab workers restart on main's new src/ (`git.reload_code`), CI skips the Lab's report pushes; CLAUDE.md rule 10 (targeted tests)
2026-10-01 · owner · SMALL · DONE · TL-2 (16 items, TL-3 merged in) sent to the partner by hand
2026-10-01 · owner · SMALL · DONE · `LAB_BARS_SOURCE` (and `LAB_CTRADER_*`) removed from `.env`
2026-10-01 · T-14 · BIG · DONE (cloud; Lab run T-31) · §4a: per-track verdicts on the parent's IS, drops (track / timeframe / symbol) as gated candidates, favourites snapshot, specialize searches → adjusted <family>_<symbol> (limits, weekly cap, adjusted cap), handover through commit.promote on the symbol; candidates ordered by the analyzer's kept findings (LORD++ stream)
2026-10-01 · T-15 · BIG · DONE (cloud; Lab run T-30) · the evolver on 36 months: 3 walk-forward OOS folds with a 5-day embargo (2 of 3 + pooled, every fold in the registry), 6 backtests side by side (evolver/pool.py, same results as one process), the parent from the backfill's 3Y cells when they split exactly (measured on the engine); PBO merges months into ≤ 16 blocks (36 months hung the holdout exam)
2026-10-01 · T-09 · MEDIUM · DONE (cloud part; switch-on: owner's steps + T-29) · brain-gate workflow + scripts/brain_gate.py (wake reasons and the daily cap from agents.yaml), ci workflow, auto-merge of `manager` PRs on the Manager's own paths (check read from main), agent/prompts/manager.md, GITHUB.md §4
