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
research\inbox\free\git-repos-auto-trading-scan.md see this and reiview it. i think git hub repos could be a wa yto go, add them t othe paln and to resrch lis tat top piority. (if you need more dtail form speciic repo serch it by your own (add this to rules, free agents wil lfind the repo but you can also use them by your won for more detail knowlagne as yo uare the much smarter model, free agnts just find it for you))
  → Manager 2026-10-05 16:35: done: the scan reviewed (every repo checked; journal 2026-10-05), GitHub repos are PLAN.md direction 0 (top priority), the 4 new research topics all ask for repos, and its leads became nas100_orb_retrace, audit A-26 and index_orb filter candidates. Left for you: the routine may not edit its own instructions (MANAGER.md, CLAUDE.md were refused as self-modification), so please paste the rule yourself, e.g. in MANAGER.md after "Research sizes": "**GitHub repos first** (owner, 2026-10-05): repos with code and published results are the top research source. The free agents find them; the Manager may open a specific repo itself (README, the code its tests import, its results) for deeper detail. Licence first: a paid or 'no AI' licence → describe the method, never copy its code. A repo's numbers are a lead; our backtest decides." Then delete this bullet.


## For you

### Check the Manager's first routine runs
The routine "TradeLab Manager" (https://claude.ai/code/routines/trig_01KPfqSEA7LeR4iY9ygXKjsy) runs MANAGER.md every 6 hours (00:07, 06:07, 12:07, 18:07 UTC) and pushes straight to `main` (your choice, 2026-10-05). On its page, check the effort is **high** (the API can't set it). If a `main` ruleset exists, the Claude GitHub App must be on its bypass list, or the Manager's pushes are refused (GITHUB.md §4). `control/agents.yaml` (your file) still describes the retired Researcher subagent and the 4-hourly gate: update it when you have a minute; 4 runs a day still fits.

## Current

The research tools of Phase 3 are built and ran their first full passes on the Lab (2026-10-01/02): no tuned version, no confirmed formation. On 2026-10-02 the owner lowered the evolver's bar to +0.10R a trade and approved better formation testing and safe research improvements; the cloud session built them (History) and merged them into `main`, and the Lab runs them by itself: the evolver searches every family again, the Formationer re-tests its edges with the cost-aware stop, the bar check writes results/DATA.md. Their results are read (History, 2026-10-05): nothing passed; the Manager's routine now reads the Lab's results every run (MANAGER.md). Tasks that need the PC go under Local agent. `data/` stays on the PC; what a cloud task needs comes as a summary in `results/` (GITHUB.md §5).

### Local agent

`You are the local agent: do every task under "Local agent" in TODO.md, following CLAUDE.md. You have the Lab's data, Docker and the Trader; the cloud session wrote the code.`

Each task: on `main` (`git checkout main && git pull`), run what it says, report the numbers in its own line under it, and add its History line (by its title). The Lab pulls `main` and restarts its workers on new code by itself: a task's "restart" step is only needed for the Trader and the dashboard.

#### Rebuild the Trader for the order-expiry param fix (T-53)
`strategy/orders.py` now reads `expire_bars: $param` (Manager 2026-10-05; numbers work as before). On `main`: rebuild and restart the Trader; passing = the Trader loads its bundle without LOOP_ERROR (BRIEF/HEALTH) and the next BRIEF is normal. **Files:** none. **Docs:** none. Small, no hurry: no live family uses a `$param` expiry.

## Later

### Rough, not yet packages
- Freeze L0–L4 (the foundation code), README Plan Phase 1. **Blocked by:** the week on the demo (from 2026-10-06).
- The VPS: [DOCKER.md → Move the Trader to a VPS](docs/DOCKER.md#move-the-trader-to-a-vps), then the automatic takeover when the VPS is offline for 15 minutes (the manual `tradelab trader takeover` exists). One token pair per app: the VPS and a standby Trader on the PC can't both hold it, so the takeover needs a design that hands the pair over (or a second Open API app). **Blocked by:** the owner's VPS and its token pair.
- Review the partner's `mtf_pullback_xau` `python:` block, then `tradelab validate --run-python`. **Blocked by:** their `python:` block with `trend_label`, `swing_structure`, `momentum_label` (validated as sent 2026-10-01: no python block; asked in TL-2 #12).

## History

2026-10-05 · Review GitHub repos and make them top research (owner's finding) · SMALL · DONE (Manager routine) except the rule text in MANAGER.md/CLAUDE.md (the routine can't edit them: under Owner's findings) · PLAN direction 0, 4 GitHub topics, nas100_orb_retrace, audit A-26
2026-10-05 · Stress-test costs in research jobs (A-25) · SMALL · DONE (Manager routine) · `costs:` in a job file (never below the model); jobs index-orb-slippage-3/-7 run index_orb 5Y/10Y at 3 and 7 points; `expire_bars: $param` loads; tests broken on main by the proven-only bundle and research page fixed
2026-10-05 · Read the Lab's runs under the new research rules (T-47) · SMALL · DONE (Manager routine) · every family has its `costs_v2 · ev2` search (the 25 per-symbol ones finished 10-02 20:37, index_orb and london_breakout_au at 60 months 10-03): all refused, nothing reached out of sample, no new version or adjusted family; best near misses +0.07 to +0.10R (journal 2026-10-05)
2026-10-05 · Make the Manager the app's developer · SMALL · DONE (owner, local) · MANAGER.md (the routine: task 1 summary + clean-up with a why before each archive, task 2 development; skips Lab-dependent work while the PC is off), PLAN.md (its plan), knowledge split into compendium.md (1 proven: index_orb) / topic files (7 under test, 23 waiting for a test) / failed.md, `tradelab knowledge check`, free agents take any testable lead; routine every 6 h, pushes to main
2026-10-03 · Let the Lab run free research agents (WebHarvester) · SMALL · DONE (owner, local) · the Manager no longer launches research: it sets research/topics.yaml; the harvester service runs one OpenCode free agent at a time in the WebHarvester repo (only that folder mounted), the research worker queues topics and brings results to research/inbox/free/ (results/HARVESTER.md); the Researcher subagent is retired (docs/FREE_RESEARCH.md)
2026-10-03 · Archive what failed; evolver reads 5 years · SMALL · DONE (owner, local) · tradelab archive (suggest / strategy / formation / restore): 9 families with a 3Y interval below 0 and 23 rejected formations moved to archive/ with their reports, out of the portfolio (the Trader keeps index_orb, london_breakout_au); validation.history_months 36 → 60
2026-10-02 · Fix the stop and limit entries' stop-loss and orphan orders (T-52) · SMALL · DONE (local) · a dropped track's waiting entry is CANCELLED at once (checked on the demo: cancelled at the broker the minute the bundle applied); the SL rule is the backtester's (levels from the signal bar, lots sized from the order price, 1R kept): documented, not changed; research auto's nothing-to-commit crash fixed
2026-10-02 · Test stop and limit entries on the demo Trader (T-38) · SMALL · DONE (local) · placed as a broker stop with expiry (PENDING, order id), REPLACED at the next signal (old cancelled, 1 pending), the broker expired it on its own; found: SL from the close not the order price (≈11× risk if filled), a removed family keeps its pending order → T-52
2026-10-02 · Rebuild the Trader for the reconnect fix (T-45) · SMALL · DONE (local) · rebuilt; found the Trader could not load strategies since 10-01 14:47 (LOOP_ERROR no module sqlalchemy via research.backfill → analyzer: every bundle change) → fixed b754d6f + guard test; no disconnect since, so the reconnect path is not yet seen in a BRIEF
2026-10-02 · Name every task by what it does (T-51) · SMALL · DONE (owner) · titles first in TODO.md headings, History, status and reports; the id only as a tag (TODO rules, CLAUDE.md)
