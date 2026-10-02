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

### Allow the local agent's Trader commands for the stop-order test
The permission check stopped "Test stop and limit entries on the demo Trader" (T-38) mid-way: it treats commands against the Trader as a production deploy. The setup was rolled back (the Trader is on its original bundle, no order was placed). Allow those Trader commands for the local agent (or run the steps yourself) and the test can run.

## Current

The research tools of Phase 3 are built and ran their first full passes on the Lab (2026-10-01/02): no tuned version, no confirmed formation. On 2026-10-02 the owner lowered the evolver's bar to +0.10R a trade and approved better formation testing and safe research improvements; the cloud session built them (History) and merged them into `main`, and the Lab runs them by itself: the evolver searches every family again, the Formationer re-tests its edges with the cost-aware stop, the bar check writes results/DATA.md. Reading those runs is a cloud task in Later. Two tasks need the PC, below. `data/` stays on the PC; what a cloud task needs comes as a summary in `results/` (GITHUB.md §5).

### Local agent

`You are the local agent: do every task under "Local agent" in TODO.md, following CLAUDE.md. You have the Lab's data, Docker and the Trader; the cloud session wrote the code.`

Each task: on `main` (`git checkout main && git pull`), run what it says, report the numbers in its own line under it, and add its History line (by its title). The Lab pulls `main` and restarts its workers on new code by itself: a task's "restart" step is only needed for the Trader and the dashboard.

#### Rebuild the Trader for the reconnect fix (T-45)
On `main`, at a quiet moment (no position being opened). The cloud session changed the Trader's loop (node/runtime.py, execution/trading.py): a socket that drops in the middle of a bar close is now a reconnect (`BROKER_DISCONNECTED`, then `BROKER_CONNECTED` within ~5 s), not a `LOOP_ERROR`. Those LOOP_ERRORs (17 since 09-29, 5 in the 15:45 BRIEF's window) made the BRIEF say `STATUS error` / `NEEDS_ACTION yes` and would wake the Manager for nothing. The Trader's code is in its image: `docker compose -f deploy/trader/compose.yml up -d --build`, then `tradelab trader status` shows it trading. Check after the next BRIEF: no new `LOOP_ERROR` with `DISCONNECTED`; a drop shows as a reconnect in the BRIEF's HEALTH line. Done: one History line. SMALL.

#### Test stop and limit entries on the demo Trader (T-38)

On `main`, after "Rebuild the Trader for the reconnect fix". The Trader places `open.<side>.order: {type: stop | limit, price, expire_bars}` entries as pending orders like the backtester (STRATEGY_FORMAT.md §3.8). No strategy in the library uses them, so check with a throw-away file the owner never deploys for real. **The Lab publishes `strategies/` and `control/portfolio.yaml` by itself: first set `git.publish: false` in `control/bot.yaml` on the PC (not committed) so the check file never leaves the PC**, and set it back in step 4.
1. A copy of one simple family as `strategies/zz_pending_check/v1.tsf.yaml` (new `meta.id: zz_pending_check`, EURUSD M5 only) with `open.long.order: {type: stop, price: "close + 20 * atr", expire_bars: 2}`, so the price is far away and won't fill. `tradelab validate` clean. Add `zz_pending_check: {enabled: true}` to `control/portfolio.yaml` **on the PC only, not committed**, and `docker compose exec lab-sync tradelab trader push-config`.
2. At its next signal: the decision row says `PENDING` with an `order_id`; the cTrader app (or `tradelab trader status`) shows one pending buy stop with SL and TP and an expiry; `"pending": 1` in the Trader's status.
3. Two M5 bars later: a decision `EXPIRED` (or `REPLACED` if it signalled again), the order is gone at the broker, `"pending": 0`. Nothing filled, no position.
4. Remove the family from `control/portfolio.yaml` and push the config again; delete `strategies/zz_pending_check/`; `git status` shows nothing from the check; only then put `git.publish` back (`git checkout control/bot.yaml`). Say whether anything surprised you (the broker refusing the order, the expiry not set).
Done: one History line (placed, expired or replaced, cancelled at the broker). SMALL.
**Waits for:** the owner (For you: allow the Trader commands); on 2026-10-01 the permission check refused them after step 1 and everything was rolled back.

## Later

### Read the Lab's runs under the new research rules (T-47)
Cloud, from `results/`. (1) **The evolver at +0.10R:** when every family in `results/EVOLVER.md` has a `costs_v2 · ev2` line, list what passed the finding gate, what reached out of sample (the fold rows) and any new version or adjusted family (`tradelab validate` clean, its lineage names the change, an adjusted one has its portfolio line); the first pass's near misses were +0.10 to +0.14R (vwap_reversion −XAUUSD p 0.0003, intraday_momentum entry 15:00, supertrend_adx +adx_rising, squeeze_breakout on gold and oil). (2) **The cost-aware stop:** in `results/formations/INDEX.md`, the formations with a "/ …R at N ATR" backtest (USDJPY gotobi, NAS100 opening range, wide-range bar, the inverses): did any confirm? A confirmed one is a strategy idea (task B). (3) **The bar check:** `results/DATA.md`: suspect months per symbol; a month with many wick spikes or jumps → a local task to fetch it again. Journal paragraph, a FINDING in the partner draft if anything passed, one History line. SMALL.
**Blocked by:** the Lab's passes (the evolver's re-search, mostly cached backtests: a few hours; the bracket: about 6 backtests; the bar check: its first weekly turn).

### Rough, not yet packages
- Freeze L0–L4 (the foundation code), README Plan Phase 1. **Blocked by:** the week on the demo (from 2026-10-06).
- The VPS: [DOCKER.md → Move the Trader to a VPS](docs/DOCKER.md#move-the-trader-to-a-vps), then the automatic takeover when the VPS is offline for 15 minutes (the manual `tradelab trader takeover` exists). One token pair per app: the VPS and a standby Trader on the PC can't both hold it, so the takeover needs a design that hands the pair over (or a second Open API app). **Blocked by:** the owner's VPS and its token pair.
- Review the partner's `mtf_pullback_xau` `python:` block, then `tradelab validate --run-python`. **Blocked by:** their `python:` block with `trend_label`, `swing_structure`, `momentum_label` (validated as sent 2026-10-01: no python block; asked in TL-2 #12).

## History

2026-10-02 · Name every task by what it does (T-51) · SMALL · DONE (owner) · titles first in TODO.md headings, History, status and reports; the id only as a tag (TODO rules, CLAUDE.md)
2026-10-02 · Check the bar data weekly for bad bars (T-50) · SMALL · DONE (cloud) · the research worker writes results/DATA.md weekly: broken bars, wick spikes, minute jumps per symbol, report only (tools audit A-13)
2026-10-02 · Trade formation edges with a cost-aware stop (T-49) · SMALL · DONE (cloud; I-015) · an edge whose 1-ATR trade doesn't confirm is traded once more with a 5×-costs stop (1.5–4 ATR); old verdicts get only that backtest
2026-10-02 · Lower the evolver's bar to +0.10R (T-48) · SMALL · DONE (owner) · decide.evolver_finding min effect 0.15 → 0.10R, rules version 2: every family is searched again
2026-10-02 · Read the Formationer's first full pass (T-12) · SMALL · DONE (cloud) · Formationer pass (37 verdicts, study 2): 0 confirmed, 12 needs data, 25 rejected; the real M5 edges (gotobi +0.60 ATR, NAS100 ORB +0.44) die on costs (→ I-015); study 1→2 changed 4 verdicts, no edge from the look-ahead; inverses: 3 tested, none pays; BRIEF INVERT no longer lists formations the current study judged; TL-3 #4
2026-10-02 · Read the evolver's first full pass (T-13, T-30, T-31) · SMALL · DONE (cloud) · evolver pass under costs v2 (36 months): 11 general + 25 specialize searches, ~2,600 backtests, ~11 h, 148 parent runs from backfill cells; all refused (best d +0.14R < 0.15), none reached OOS, no drops or adjusted families kept, no handover; TL-3 #3
2026-10-01 · Check whether pdh_pdl_sweep pays inverted (T-29) · SMALL · DONE (cloud) · pdh_pdl_sweep not inverted: 3Y no_manage n 3,219, E −0.14R, 90% high −0.09R, costs 0.15R a trade, flip −0.22R < 0.05R (flat signal, the costs are the loss); the 5 other invertible versions fail too; the screen now judges the longest period holding all of a version's tracks
2026-10-01 · Check the Lab's first publish of the new summaries (T-44) · SMALL · DONE (cloud) · the Lab's first publish of T-43's summaries: LAB.md CPU line, BACKFILL.md Costs (13 newly skipped, 0 newly promising), EVOLVER.md (searches use the backfill cells: 7 and 8), data/invert.csv (6 versions)
2026-10-01 · Treat a dropped broker socket as a reconnect (T-46) · SMALL · DONE (cloud; Trader rebuild: T-45) · a broker socket that drops mid-step is a reconnect (`BROKER_DISCONNECTED` → drop → `BROKER_CONNECTED`, the gap noted), not a `LOOP_ERROR` that set the BRIEF's STATUS error and woke the Manager; tools audit A-03/A-11 and IDEAS I-011/I-012 moved to History
2026-10-01 · Compare the backfill under old and new costs (T-41) · SMALL · DONE (cloud) · costs v1 → v2 from the published grids: 3Y −0.069 → −0.074R/tr overall, up to −0.02R on the overnight holders (donchian, supertrend), no family changed sign; 5Y now skipped on donchian, ema_pullback, london_breakout_au, vwap_reversion (partly the new screen.backfill gate); evolver searching again after the rerun; TL-3 #1 got the comparison

