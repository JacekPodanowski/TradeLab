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
[DRAFT - TL-M003.md](<DRAFT - TL-M003.md>) (10 items): read it and say "send" (`tradelab partner send`, [COMMUNICATION.md](docs/COMMUNICATION.md)). Their reply TB-M002 is waiting unread in `Z_Communication/trading_bot/`.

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

The first real pass (T-06) refused 6 of 7 families under the old precision gate (±0.1R), which the owner dropped on 2026-09-30 ([EVIDENCE.md](docs/EVIDENCE.md)). A longer window still matters: more trades per family, three folds instead of one split, and more power for the paired test at 90%. Do all four together, so the search doesn't get 3× slower:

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
**⚠ Careful:** T-14 (Agent 1) works in `evolver/search.py` too: agree via NOTE comments, and keep `data/evolver/` compatible (a changed window re-searches every family, which is fine). The evidence system is built (T-16 to T-20): the out-of-sample decision is the gate `decide.evolver_oos`, and the `folds` method in `src/tradelab/evidence/methods/basic.py` takes the folds' results (`folds=[True/False per fold]`) with an embargo gap at each fold boundary ([EVIDENCE.md §4](docs/EVIDENCE.md)): add it as a step there. The search now has a screen stage (successive halving) before the full IS. T-13 (Later) compares against the 12-month costs-v1 pass: say in your Status line when the window changes.

### Agent 3 · STOPPED
Status: T-16 to T-20 built (see History); stopped at the owner's request before the last checks. What's left is T-23 below (small), then T-22.

`You are Agent 3: do every task assigned to you in TODO.md, following CLAUDE.md.`

#### T-23 · The evidence system: the last checks, then switch it on

T-16 to T-20 are built and their own tests pass (test_evidence 22, test_evolver 27, test_formationer + test_formations 85, analyzer / backfill / jobs / dashboard 164). The full suite: 643 passed, 5 failed. Left:
1. **Two failing tests are ours:** `tests/unit/test_topup.py::test_the_worker_takes_the_kinds_in_turn_and_skips_what_has_nothing_to_do` and `::test_missing_evolver_and_formationer_are_skipped`. The worker's `ROTATION` now ends with `"calibrate"` (`research/worker.py`, `# NOTE T-19`); update the tests to the new rotation (or skip `calibrate` in the "nothing to do" path if that's what they check). The three `test_partner.py` failures in the same run belong to T-21 (Agent 4).
2. **The full suite** (`pytest -q`, about 10 minutes): green.
3. **Switch it on:** `docker compose restart research analyzer`, so the worker and the analyzer run the new code. Every family is searched again (the search key now ends `|ev1`), the Formationer goes on with its pass through `decide.formation`, and the ledger imports `registry.jsonl` and `tests.jsonl` on its first read.
4. **The real run** (T-16's "done"): one evolver search and one formation through the gates on the Lab's data. Report the screen (how many candidates went on, backtests saved), the finding gate's LORD++ levels, the BRIEF `EVIDENCE` line, and the size of `data/evidence/ledger.jsonl`.
5. Tell the partner the first real numbers (the draft's #7 says "the first results on our real data follow").

SMALL.

**Files:** `tests/unit/test_topup.py`, maybe `research/worker.py`.
**Docs:** [EVIDENCE.md](docs/EVIDENCE.md).
**⚠ Careful:** the evolver's lock (`data/evolver/.lock`) and the Formationer's (`data/formations/step.lock`): restart only the two services named.

#### T-22 · Invert the clear losers

[IDEAS.md I-012](IDEAS.md) (approved 2026-09-30). A family or formation that is clearly negative (`AVOID`: the whole 90% interval of E below 0 after ≥ 100 trades) gets its opposite trade tested, but only when its loss before costs is clearly bigger than its costs per trade. Otherwise the flip just loses the costs: E(inverted) ≈ −E(before costs) − costs.
1. **The inverter:** `tradelab strategy invert family@vN` writes `strategies/<base>_inv/v1.tsf.yaml`: long ↔ short, stop and target mirrored, the same filters and exits, `lineage: {parent: family@vN, origin: invert}`. Refuse when a rule can't be mirrored cleanly (e.g. a trailing or stop-move rule with no mirror) and say which rule. `strategy/validate.py` accepts `origin: invert`.
2. **The gate:** `screen.invert` in `control/evidence.yaml`: `AVOID` from 100 trades, and the pre-cost loss minus the costs per trade above a margin (bounds as the owner sets them in EVIDENCE.md). The analyzer's verdicts and the Formationer's rejections feed it, and the BRIEF lists the candidates it finds. The Manager (or a research job) creates the inverted family and backtests it as its own candidate. Never estimate it by flipping the sign of R, because swapping the stop and target changes R.
3. **Count it:** every flip is a variant tried in the ledger (the base's family, for FDR), and the inverted family goes through the decide tier like any new version.
4. The first real case: pdh_pdl_sweep (−0.24R ±0.11 on 638 trades, costs v1). Rerun it under costs v2 first; invert only if the gate says so.

Tests:
- an inverted file mirrors a known strategy
- a planted loser whose loss is mostly costs is refused by the gate
- a planted strong loser passes, and its flip wins in the backtest
- the ledger counts the flip

Done when the full suite passes, `tradelab validate` is clean, and pdh_pdl_sweep went through the gate on the Lab's data (report the outcome in the daily note). MEDIUM. The evidence system it needs (T-16) is built.

**Files:** `src/tradelab/strategy/invert.py` (new), `strategy/validate.py` (`origin: invert`, foundation code, approved in I-012), `cli.py`, `control/evidence.yaml` (the `screen.invert` gate), `tests/unit/test_invert.py`, `strategies/<base>_inv/`.

### Agent 4 · WORKING
Status: T-21 (the owner's request, in the owner's session); T-09 not started.
NOTE owner's session (2026-10-01, T-24): on the owner's request `partner.py` was rewritten as a simple inbox (status, sync, send, read; ~200 lines) and `Z_Communication/` is tracked by the TradeLab repo (the mailbox's git data moved to `data/partner/mailbox.git`; published with results/). Don't build on the old version.

`You are Agent 4: do every task assigned to you in TODO.md, following CLAUDE.md.`

#### T-21 · Partner messages through a shared repo

`tradelab partner setup / status / send / receive` ([COMMUNICATION.md §7](docs/COMMUNICATION.md)): the clone is the mailbox (`Z_Communication/tradelab/` ours, `trading_bot/` theirs). Send commits and pushes the open draft only after the owner says "send" (secret scan, numbered name and id), receive pulls and reports their new messages. Tests against a local bare repo. MEDIUM.

**Files:** `src/tradelab/partner.py` (new), `src/tradelab/cli.py` (the `partner` commands), `tests/unit/test_partner.py`, `.claude/settings.json` (ask before `partner send`).
**Docs:** [COMMUNICATION.md](docs/COMMUNICATION.md), [COMMANDS.md](docs/COMMANDS.md).

#### T-09 · The AI Manager runs by itself

The gate and auto-merge workflows (`.github/workflows/`), the Manager routine (`agent/prompts/manager.md`), and git publish / pull on in `control/bot.yaml`, so the Manager reviews the BRIEF on schedule ([AI_TEAM.md](docs/AI_TEAM.md), [GITHUB.md](docs/GITHUB.md)). The token is ready (2026-09-30: fetch and a dry-run push from `lab-sync` work). Start with GITHUB.md step 2: `tradelab git publish --no-push`, check the commit (the first one adds all of `results/`, which isn't in git yet), push it once by hand, then switch `publish` / `pull` on.

**Files:** `.github/workflows/`, `agent/prompts/manager.md`, `control/bot.yaml` (the `git:` switches).
**Docs:** [AI_TEAM.md](docs/AI_TEAM.md), [GITHUB.md](docs/GITHUB.md).
**⚠ Careful:** `control/agents.yaml` and `control/safety.yaml` are the owner's: propose changes, never make them.

## Later

### T-12 · Review the Formationer's first full pass

The research worker tests the 34 formations one per rotation turn (started 2026-09-30 17:34 UTC; verdicts in each `formations/<id>.yaml`, `results/formations/INDEX.md` and the BRIEF `FORMS` line). When it has finished: read INDEX.md, name the strongest and weakest formations with their numbers (events, excess ATR, CI, q, backtest E), and check two things. (1) Do M5 formations with a real edge fail only because a 1-ATR stop is smaller than the costs? (USDJPY gotobi in a trial run: +0.62 ATR edge, −0.49R after costs; IDEAS.md → cost-aware bracket.) (2) The FDR total: the evidence ledger's pool `formations` (imported from `data/formations/tests.jsonl`) also holds 13 tests from a trial pass on 2026-09-30, before the regime was fixed to year × hour (their verdicts were reset); they still count in BH's total, which is stricter, never looser. Say whether any formation's q would pass without them. Then add a FINDING to the partner draft (they asked which gold formations we tested: TL-M003 #2). SMALL.
**Blocked by:** the pass finishing (no `status: untested` or `testing` left in `formations/`).

**Files:** `DRAFT - TL-M<n>.md`, the Manager's note; `formations/*.yaml` only through the Formationer.
**Docs:** [AI_TEAM.md → Formationer](docs/AI_TEAM.md#formationer-python-tool-formerly-the-patterner).

### T-13 · Read the evolver's first pass under costs v2

The research worker runs `evolver.step` in its rotation, with the current code and cost model. The first manual pass (2026-09-30) used costs v1. Its search results can't be reused, so the worker searches every family again (`data/evolver/state.json` → `done`, keys ending in `costs_v2|ev1`: the new evidence rules search every family again). All backfill cells are still costs v1, so the evolver's early evidence check is skipped and each family's parent is backtested first.

When every family has a `done` entry with `costs_v2|ev1`, read `data/evolver/events.jsonl`, `registry.jsonl` and the `duration_s` / `backtests` in `state.json`. Then:
- write in the daily note which families were refused by the evidence rule (n and ±), which were searched, any finding or new version, and the hours a full pass takes
- compare with the costs-v1 pass: 6 of 7 families refused by the evidence rule, and ema_pullback's 11 single-change variants found nothing (best d +0.02R), 31 min for 15 tracks
- if a version was written: check its lineage and that `tradelab validate` is clean.

SMALL.
**Blocked by:** the worker's first full evolver pass under costs v2. It takes several hours: about 30 min for each family the evidence rule doesn't refuse, and the evolver only gets its turn in the rotation.

**Files:** `research/journal/<date>.md` (the Manager's note), `DRAFT - TL-M<n>.md` if it changes TL-M003 #6.
**Docs:** [EVOLUTION.md §4.1](docs/EVOLUTION.md).

### Rough, not yet packages
- Freeze L0–L4 (the foundation code), README Plan Phase 1. **Blocked by:** the week on the demo (from 2026-10-06).
- The VPS: [DOCKER.md → Move the Trader to a VPS](docs/DOCKER.md#move-the-trader-to-a-vps), then the automatic takeover when the VPS is offline for 15 minutes (the manual `tradelab trader takeover` exists). One token pair per app: the VPS and a standby Trader on the PC can't both hold it, so the takeover needs a design that hands the pair over (or a second Open API app). **Blocked by:** the owner's VPS and its token pair.
- Re-run the backfill grid under `costs_v` 2 (swaps, the rollover spread; T-10): every result before 2026-09-30 is v1 and not comparable. The Manager decides when (it takes the research worker for days).
- Review the partner's `mtf_pullback_xau` `python:` block, then `tradelab validate --run-python`. **Blocked by:** the file arriving from the partner.

## History

2026-10-01 · T-24 · SMALL · DONE · the partner inbox made simple: status / sync / send / read, Z_Communication/ tracked by TradeLab (its git data in data/partner/mailbox.git), published with results/; send renumbers instead of refusing
2026-10-01 · T-20 · MEDIUM · DONE · the holdout exam: `tradelab research holdout` runs commit.holdout (E > 0 on the holdout, Deflated Sharpe over every variant tried, PBO over the search's variants by month)
2026-10-01 · T-19 · MEDIUM · DONE · the calibrator: weekly in the worker, tier-2 α from the demo's forward outcomes, the screen's eta from its yield, inside the owner's bounds; BRIEF EVIDENCE line, SUMMARY section
2026-10-01 · T-18 · MEDIUM · DONE · LORD++ online FDR for the evolver's findings (formations keep BH: one batch), successive halving as the evolver's screen stage
2026-10-01 · T-17 · MEDIUM · DONE · always-valid sequential tests for promote / retire (checked daily without inflating errors), forward outcomes in the ledger
2026-10-01 · T-16 · BIG · DONE · the evidence system: control/evidence.yaml (17 gates, owner's bounds), the ledger, 18 methods; evolver, Formationer, analyzer, backfill, jobs decide through gates; 90% everywhere (last checks: T-23)
2026-09-30 · T-21 · MEDIUM · DONE · the read state is in the file name: every message `NEW-TL-M<n>.md` (the header id is the name without the marks), and the other side renames it to `TL-M<n>-READ.md` when it has read it and pushes that rename — `tradelab partner read TB-M<n>`, the only push an agent makes on its own; `status` shows read_by_partner, `receive` ignores renames
2026-09-30 · T-21 · MEDIUM · DONE · the shared partner mailbox: the clone Z_Communication/ is the whole record (tradelab/ ours with the open draft, trading_bot/ theirs verbatim), ids numbered TL-M<n> / TB-M<n> on both sides with no daily limit, `send` checks name+id and the secret scan, our notes in docs/PARTNER.md; z_inbox/ gone
2026-09-30 · T-11 · SMALL · DONE · research jobs' sweep variants count in the evolver's BH total per family (as p = 1), with a test
2026-09-30 · T-06 · BIG · DONE · the evolver: single changes + a combo on IS, day-clustered paired test, BH over every variant ever tried, neighbours, OOS, validated v<N+1> + CHANGELOG, promote/retire writer, EVOLVER/EVOLUTION reports; real pass (costs v1): 6 of 7 families refused by the evidence rule, ema_pullback no finding, 31 min for 15 tracks
