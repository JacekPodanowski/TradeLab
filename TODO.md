# TradeLab: what's left

## Rules for this file

- Only real tasks. [IDEAS.md](IDEAS.md) holds proposals for development and improvements, for the owner to decide; they become tasks here only when approved. No tables.
- Order: Rules · For you · Current · Later · History.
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

## For you

### Switch on the Manager's routine
[GITHUB.md §4](docs/GITHUB.md#4-the-managers-routine-the-gate-and-auto-merge-t-09), steps 1–4: the routine (prompt `agent/prompts/manager.md`, Opus high, 00:07 UTC, API trigger), the two repo secrets, auto-merge + a `main` ruleset requiring `ci / tests` with your admin role and the Claude app on its bypass list (so the Lab and cloud sessions can still push), the `manager` label. The Lab's publishing and pulling are on and checked (T-36). Step 1 is prepared: the routine "TradeLab Manager (deep review)" (https://claude.ai/code/routines/trig_01LSjFFVTdyQGhLpjeMxvZuF: the prompt, Opus 5.5, daily 00:07 UTC) exists **disabled**; on its page add the API trigger (and effort high), then enable it once the secrets are in. Steps 2–4 (secrets, ruleset, label) need your GitHub admin access, and nobody has looked at the Actions tab yet: check that the `lab: …` pushes start no `ci` run and that `brain-gate` runs on a pushed BRIEF.

## Current

The research tools of Phase 3 are built and ran their first full passes on the Lab (2026-10-01/02): no tuned version, no confirmed formation. On 2026-10-02 the owner lowered the evolver's bar to +0.10R a trade and approved better formation testing and safe research improvements; the cloud session built them (History) and merged them into `main`, and the Lab runs them by itself: the evolver searches every family again, the Formationer re-tests its edges with the cost-aware stop, the bar check writes results/DATA.md. Reading those runs is a cloud task in Later. Two tasks need the PC, below. `data/` stays on the PC; what a cloud task needs comes as a summary in `results/` (GITHUB.md §5).

### Agent 1

`You are Agent 1: do every task assigned to you in TODO.md, following CLAUDE.md.`

#### Fix the stop and limit entries' stop-loss and orphan orders (T-52)
Cloud code task, MEDIUM, found by the demo test (T-38, 2026-10-02). **⚠ Careful:** the Trader's code (execution/), foundation: a PR the owner merges, then the local agent rebuilds the Trader.
1. **The stop-loss is set from the signal bar's close, not from the order price.** A buy stop at 1.14153 went to the broker with SL 1.12342 = close 1.12507 − 2 ATR, and the lots were sized on that small distance: filled at 1.14153 the risk would be ~11× the planned 1R. Set SL/TP and the size from the order's price (as the backtester does? check `strategy/orders.py` and the backtester, and test both with the same numbers).
2. **Removing a family from the portfolio leaves its pending order at the broker** (it then lived until the broker's expiry). On a bundle that drops a strategy, cancel its pending orders (decision `CANCELLED`, reason `removed`).
3. Small: `tradelab research auto` crashed with `GitError` when its commit had nothing to commit (research.yaml unchanged); treat "nothing to commit" as success in `gitutil.commit_file`.
Tests on the sim broker. Then a local task: rebuild the Trader and repeat the T-38 test (with an always-true trigger it takes 10 minutes).

### Local agent

`You are the local agent: do every task under "Local agent" in TODO.md, following CLAUDE.md. You have the Lab's data, Docker and the Trader; the cloud session wrote the code.`

Each task: on `main` (`git checkout main && git pull`), run what it says, report the numbers in its own line under it, and add its History line (by its title). The Lab pulls `main` and restarts its workers on new code by itself: a task's "restart" step is only needed for the Trader and the dashboard.

(No local task open: the next one comes after T-52.)

## Later

### Read the Lab's runs under the new research rules (T-47)
Cloud, from `results/`. (1) **The evolver at +0.10R:** when every family in `results/EVOLVER.md` has a `costs_v2 · ev2` line, list what passed the finding gate, what reached out of sample (the fold rows) and any new version or adjusted family (`tradelab validate` clean, its lineage names the change, an adjusted one has its portfolio line); the first pass's near misses were +0.10 to +0.14R (vwap_reversion −XAUUSD p 0.0003, intraday_momentum entry 15:00, supertrend_adx +adx_rising, squeeze_breakout on gold and oil). (2) **The cost-aware stop:** in `results/formations/INDEX.md`, the formations with a "/ …R at N ATR" backtest (USDJPY gotobi, NAS100 opening range, wide-range bar, the inverses): did any confirm? A confirmed one is a strategy idea (task B). (3) **The bar check:** `results/DATA.md`: suspect months per symbol; a month with many wick spikes or jumps → a local task to fetch it again. Journal paragraph, a FINDING in the partner draft if anything passed, one History line. SMALL.
**Blocked by:** the Lab's passes (the evolver's re-search, mostly cached backtests: a few hours; the bracket: about 6 backtests; the bar check: its first weekly turn).

### Rough, not yet packages
- Freeze L0–L4 (the foundation code), README Plan Phase 1. **Blocked by:** the week on the demo (from 2026-10-06).
- The VPS: [DOCKER.md → Move the Trader to a VPS](docs/DOCKER.md#move-the-trader-to-a-vps), then the automatic takeover when the VPS is offline for 15 minutes (the manual `tradelab trader takeover` exists). One token pair per app: the VPS and a standby Trader on the PC can't both hold it, so the takeover needs a design that hands the pair over (or a second Open API app). **Blocked by:** the owner's VPS and its token pair.
- Review the partner's `mtf_pullback_xau` `python:` block, then `tradelab validate --run-python`. **Blocked by:** their `python:` block with `trend_label`, `swing_structure`, `momentum_label` (validated as sent 2026-10-01: no python block; asked in TL-2 #12).

## History

2026-10-02 · Test stop and limit entries on the demo Trader (T-38) · SMALL · DONE (local) · placed as a broker stop with expiry (PENDING, order id), REPLACED at the next signal (old cancelled, 1 pending), the broker expired it on its own; found: SL from the close not the order price (≈11× risk if filled), a removed family keeps its pending order → T-52
2026-10-02 · Rebuild the Trader for the reconnect fix (T-45) · SMALL · DONE (local) · rebuilt; found the Trader could not load strategies since 10-01 14:47 (LOOP_ERROR no module sqlalchemy via research.backfill → analyzer: every bundle change) → fixed b754d6f + guard test; no disconnect since, so the reconnect path is not yet seen in a BRIEF
2026-10-02 · Name every task by what it does (T-51) · SMALL · DONE (owner) · titles first in TODO.md headings, History, status and reports; the id only as a tag (TODO rules, CLAUDE.md)
2026-10-02 · Check the bar data weekly for bad bars (T-50) · SMALL · DONE (cloud) · the research worker writes results/DATA.md weekly: broken bars, wick spikes, minute jumps per symbol, report only (tools audit A-13)
2026-10-02 · Trade formation edges with a cost-aware stop (T-49) · SMALL · DONE (cloud; I-015) · an edge whose 1-ATR trade doesn't confirm is traded once more with a 5×-costs stop (1.5–4 ATR); old verdicts get only that backtest
2026-10-02 · Lower the evolver's bar to +0.10R (T-48) · SMALL · DONE (owner) · decide.evolver_finding min effect 0.15 → 0.10R, rules version 2: every family is searched again
2026-10-02 · Read the Formationer's first full pass (T-12) · SMALL · DONE (cloud) · Formationer pass (37 verdicts, study 2): 0 confirmed, 12 needs data, 25 rejected; the real M5 edges (gotobi +0.60 ATR, NAS100 ORB +0.44) die on costs (→ I-015); study 1→2 changed 4 verdicts, no edge from the look-ahead; inverses: 3 tested, none pays; BRIEF INVERT no longer lists formations the current study judged; TL-3 #4
2026-10-02 · Read the evolver's first full pass (T-13, T-30, T-31) · SMALL · DONE (cloud) · evolver pass under costs v2 (36 months): 11 general + 25 specialize searches, ~2,600 backtests, ~11 h, 148 parent runs from backfill cells; all refused (best d +0.14R < 0.15), none reached OOS, no drops or adjusted families kept, no handover; TL-3 #3
2026-10-01 · Check whether pdh_pdl_sweep pays inverted (T-29) · SMALL · DONE (cloud) · pdh_pdl_sweep not inverted: 3Y no_manage n 3,219, E −0.14R, 90% high −0.09R, costs 0.15R a trade, flip −0.22R < 0.05R (flat signal, the costs are the loss); the 5 other invertible versions fail too; the screen now judges the longest period holding all of a version's tracks
2026-10-01 · Check the Lab's first publish of the new summaries (T-44) · SMALL · DONE (cloud) · the Lab's first publish of T-43's summaries: LAB.md CPU line, BACKFILL.md Costs (13 newly skipped, 0 newly promising), EVOLVER.md (searches use the backfill cells: 7 and 8), data/invert.csv (6 versions)
