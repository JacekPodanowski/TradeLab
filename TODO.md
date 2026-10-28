# TradeLab: what's left

## Rules for this file

- Only real tasks. [IDEAS.md](IDEAS.md) holds the big developments and improvements; the agents decide them themselves (owner, 2026-10-27: nobody waits for the owner, CLAUDE.md) and an approved one becomes a task here. No tables.
- Order: Rules · Owner's findings · For you · Current · Later · History.
- **Owner's findings**: what the owner noticed (a bug, an odd result, an idea, a question), one bullet each, in any words. **Top priority:** the Executor handles every one first, before anything else in its run, then deletes the bullet and adds a History line saying what was done.
- **For you**: the owner's tasks, each `### Title` and a short description, no numbers.
- **Current**: every task that can be done now. Slots are named by the model they run on (owner, 2026-10-09): `### Haiku 1`, `### Haiku 2`, `### Sonnet 1`, `### Opus 1`, `### Opus 2` and so on, one per session, so the owner can run them at once; each slot starts with the same prompt to paste, only the name changes (`You are Opus 1: do every task assigned to you in TODO.md, following CLAUDE.md.`). The name is the model: put simple, well-specified work in a Haiku slot, well-specified work on existing code in Sonnet, design and statistics in Opus. The slot is only a grouping: under it are the real tasks (`#### Title (T-nn)`: what to do, **Files** it writes, **Docs**, and **⚠ Careful** when it touches files or contracts another task uses).
- **Share the work equally.** Every slot holds about the same amount of work, in a package one session can finish: at most 3 tasks and never two big ones (for example one big, one big and one medium, one medium and two small, three small; small ≈ 1 h, medium ≈ a few hours, big ≈ a whole session). A new task goes to the free slot (not `WORKING`) with the least work. When the slots are full and there is still work that can be done now, open another slot of the right model (`### Opus 2`, `### Sonnet 2` …) rather than overfill a slot or postpone the task; but aim for three.
- **Later**: only blocked tasks. Each says what blocks it (**Blocked by:** an owner's step, another task's result, a date). A task that can be done now never waits here. When its blocker goes away, it moves up to the free slot with the least work. Ids are never reused: a new task gets the highest id + 1.
- **Every task is named by what it does** (owner, 2026-10-02): the title says in plain words what the task does or checks ("Rebuild the Trader for the reconnect fix", not "T-45"), at most about 8 words, and comes first everywhere: headings `#### Title (T-nn)`, History lines, the For you list, status lines and every report to the owner. The id is only a short tag in brackets after the title, for cross-references; never write an id alone.
- **Status lives here, under each slot.** A session takes its slot, renames the heading to `### <Model> N · WORKING` and writes one line right under it: `Status: <what it does now, how it's going>`, kept current. It edits only its own slot.
- **A working slot is locked.** Nobody else adds, moves or changes the tasks in a `WORKING` slot, so its package isn't changed mid-way; new or unblocked tasks go to a free slot.
- **Editing another agent's file.** Fast work comes first: you may edit a file another agent is working on rather than wait, but leave a comment at the change (`# NOTE <slot>: changed X for Y`) and add a line `Touched <file>: <what>` under your own Status line.
- **Finish completely; don't hang.** A session doesn't leave its slot waiting for one more check, a long run or numbers to arrive. It finishes what it can now, and anything that can only be checked later (a real run's results, a check after a day on the demo) becomes a new small task: in a free slot if it can be done now, in Later with **Blocked by:** if not. Then the session finishes.
- **A task that can't be done is stopped alone** (owner, 2026-10-11): if a task turns out impossible (a step no tool can do, a design question only the owner can answer, a blocker you can't get past now), mark that task only: its heading `#### Title (T-nn) · STOPPED` and one `Stopped: <why, and what's left>` line under it. The rest of the slot is not affected: the session goes on with its other tasks, and a stopped task never holds up the others. A stopped task is not a blocked one (Later is for tasks waiting on a blocker, with **Blocked by:**). It stays in its slot with its reason until the owner, the Executor or the Keeper changes it (KEEPER.md, Task 3, step 6); a session doesn't retry it on its own.
- **The full test suite runs once, by the last slot still working** (owner, 2026-10-09; the full suite takes minutes of CPU, and several sessions at once make it crawl). If another slot is `WORKING`, a session doesn't run `pytest -q` even where CLAUDE.md (Rules of work 10) asks for it: it runs the test groups of what it changed (those stay mandatory before its commit) and says in its report that the full suite was skipped. It puts `- **Cloud sessions leave the Lab's runs to a Haiku check.** A cloud session (claude.ai/code) has no `.env`, no `data/` and no running containers. It writes the code and runs the tests of what it changed in a plain venv (CLAUDE.md, Rules of work 10), nothing more. A check on the running Lab (a test in its container, `research status`, `trader status`, a container's logs, `du` of data/, `docker compose ps`) is an **ops file** the cloud session writes itself: `control/ops/<id>.yaml` (docs/VPS.md → Checks from the cloud), pushed to `main`; the answer is `results/ops/<id>.md` and the session or the next one reads it. Only a step an ops file cannot do (a real run of a new tool, a restart) becomes a new small task in a Haiku slot (run by a session on the owner's PC, which reaches the VPS Lab with `ssh vps1`): what to run, what counts as passing, and which task it closes. The cloud task finishes, the session merges its branch into `main` and pushes it (CLAUDE.md, Rules of work 9), and the Haiku task, on `main`, closes it.
- **The Haiku slots are the Keeper's** (owner, 2026-10-11; KEEPER.md, a Haiku routine at 22:00 and 10:00 UTC): every agent puts there the **checks after time** (once a result lands, after a deploy or a day on the demo) and the **simple tasks that block nothing and can wait** (a re-run, a look at a service, a small fix with its test: what to do and what counts as passing), and the Keeper does up to 3 a run; a Haiku task in Later moves up when its blocker is gone (the Keeper does that too). The Keeper is in the cloud (no ssh, no Docker, no PC): a task that needs `ssh vps1`, the PC's Docker or the panel starts with **PC only.** and waits for a Haiku session on the owner's PC.
- **Every slot is named by its model** (owner, 2026-10-09; the slot name is the suggested model): Opus for design, statistics and foundation code, Sonnet for well-specified work on existing code, Haiku for running, reporting and simple tasks (a Haiku session may hand its searches and reads to a Haiku subagent, CLAUDE.md Rules of work 13). A task in Later names its own model.
- **When you finish,** remove `· WORKING`, your Status line and your Touched lines. Each finished task is deleted and gets its History line; each stopped task stays under the slot with its `· STOPPED` heading and its `Stopped:` line (the why). Then the session ends.
- **Update TODO.md after each task, not at the end** (owner, 2026-10-11): the moment a task is done or stopped, write it here (deleted with its History line, or `· STOPPED` with its `Stopped:` line) and move the Status line to the next task, so the file always shows what is really done even if the session ends early.
- **Approval given means go** (owner, 2026-10-27): when the owner approves what a task was waiting for (an APPROVED in IDEAS.md, "I approve", a yes to a source or a change), the session does not ask again: it records the approval in IDEAS.md, moves the blocked task to a free slot, whose session builds it in its run. It asks again only for what the approval did not name.
- Done: delete the task and add one line at the top of History: `date · Title (T-nn) · SMALL|BIG · DONE · what came out, in a few words`. Keep the 10 newest lines.

**Names:** the **Trader** is the trading bot (trades, keeps only its journal); the **Lab** holds the history and runs research and analysis, 24/7 on the VPS (docs/VPS.md); the PC runs the panel and a helper that lends its cores; the AI agents run in the cloud ([CLAUDE.md](CLAUDE.md)).

## Owner's findings

<!-- Jacek: write anything you noticed here, one bullet each, e.g. "- the Strategies page shows no 10Y for index_orb". The Executor takes these first. -->

- The spread logger WORKS (owner session, Sonnet 5.5, 2026-10-22 10:25 UTC): the Trader was force-deployed twice (`scripts/trader_autodeploy.py --force`, the owner's hard way, demo only), `spreads_on` answered ON, and `data/brokers/spreads/2026-10-22.csv` on the VPS holds IC Markets and Pepperstone quotes (110 and 100 rows in the first minutes). Nothing to do for T-195's switch-on or its Trader-behind case; only the check of `results/brokers/SPREADS.md` after the next hour and, from 2026-10-23, T-196.



## For you

### Choose the free research model (big-pickle silent)
The free model `opencode/big-pickle` gave no answer to `harvester_ping` before and after a harvester restart (09:00 and 09:08 UTC, results/ops/), and 10 topics time out (results/HARVESTER.md). `auth_status` says the OpenCode login works, so the model is slow or down, not an expired key. Keep waiting or pick another free model: the owner's choice.

### Check the Keeper routine on claude.ai
The doctor's "Every routine ran on schedule" line fails: the Keeper wrote nothing from 2026-10-21 10:50 UTC until this run (2026-10-28 09:10 UTC). Check that the "TradeLab Keeper" routine (claude.ai/code/routines) is on, at its hours (00:00 and 12:00 Polish time) and not out of credit.

### Four tests red since the 50-trade archive minimum
DONE (owner session, Sonnet 5.5, 2026-10-27): the Developer was right and the recommended split is built. `archive.min_trades` (50) now only judges **archiving** (a period counts, `archive.judge`, `waiting`); the new `archive.proof_trades` (100, bounds 100 .. 500, control/evidence.yaml) is what every **proof** reads: the placebo and 3x-slippage jobs, the better-version switch (`candidates.py`), the luck and holding verdicts (`luck.py`, `compare.py`, `tradelab research sources|compare`). The 4 tests are green again (test_candidates, test_luck, test_archive, test_compare). Worth having: the 50 gets more versions judged (fewer stuck in "too few"), and an archive on 50 trades still needs the interval wholly below 0; it must not decide proof or a champion switch. The Inventor owns these rules from now on (INVENTOR.md, Rules steward; log: research/RULES_LOG.md).

### Spread log running
(owner session, 2026-10-25) The spread log has run since 2026-10-22, both brokers; read results/brokers/SPREADS.md for IC Markets against Pepperstone. It stays on for the 14 days the summary uses.


### Haiku 1

`You are Haiku 1: do every task assigned to you in TODO.md, following CLAUDE.md.`

**Suggested model:** Haiku: running, reporting and simple tasks; hand the searches and reads to a Haiku subagent (CLAUDE.md Rules of work 13).


#### Check the demo's sizing weights after the fix (T-170)
Progress (Keeper 2026-10-20 10:30 UTC): (1) deployed 957ca92: every Lab service runs 8c701c9 (newer), the Trader still an older image (busy with 8 positions; rebuilds when idle, 13:07 UTC); (2) control/sizing.yaml is `v: 4` (T-190's version), equal_swing, enabled, index_orb 0.534; (3) not checked: `trader_status` gives no per-trade planned risk; needs a trade opened after the Trader's rebuild. Still open.
Haiku. Small. Built by Opus 2 (T-126, 2026-10-16). Due now, its blocker passed (2026-10-18): 2026-10-17 18:00 UTC (the push deployed and a day on the demo). (1) `tradelab ops ask deployed commit=957ca922 --wait`: every Lab service and the Trader run it or newer. (2) control/sizing.yaml on `main` has `v: 3`, `enabled: true`, and `from:` lists all four demo families with their trading versions (supertrend_ema200_trend v9 included); the weights near index_orb 0.53, supertrend_ema200_trend 0.73, ger40_h1_dual_ma_long_trend 1.33, tokyo_fix_gotobi 1.42 (they move only if a 10Y row or a pin changed). (3) `tradelab ops ask trader_status --wait`: each trade opened after the deploy has planned risk = $100 × its family's weight (rounded down to the lot step). Passing: (1)-(3); a trade at $100 flat or a weight missing → a task in a free Opus slot naming the trade and the bundle (`tradelab ops ask bundle --wait`). **Files:** TODO.md. **Docs:** none.


### Sonnet 1

`You are Sonnet 1: do every task assigned to you in TODO.md, following CLAUDE.md.`

**Suggested model:** Sonnet: well-specified work on existing code and data.

### Opus 1`, `### Opus 2` and so on, one per session, so the owner can run them at once; each slot starts with the same prompt to paste, only the name changes (`You are Opus 1: do every task assigned to you in TODO.md, following CLAUDE.md.`). The name is the model: put simple, well-specified work in a Haiku slot, well-specified work on existing code in Sonnet, design and statistics in Opus. The slot is only a grouping: under it are the real tasks (`#### Title (T-nn)`: what to do, **Files** it writes, **Docs**, and **⚠ Careful** when it touches files or contracts another task uses).
- **Share the work equally.** Every slot holds about the same amount of work, in a package one session can finish: at most 3 tasks and never two big ones (for example one big, one big and one medium, one medium and two small, three small; small ≈ 1 h, medium ≈ a few hours, big ≈ a whole session). A new task goes to the free slot (not `WORKING`) with the least work. When the slots are full and there is still work that can be done now, open another slot of the right model (`### Opus 2`, `### Sonnet 2` …) rather than overfill a slot or postpone the task; but aim for three.
- **Later**: only blocked tasks. Each says what blocks it (**Blocked by:** an owner's step, another task's result, a date). A task that can be done now never waits here. When its blocker goes away, it moves up to the free slot with the least work. Ids are never reused: a new task gets the highest id + 1.
- **Every task is named by what it does** (owner, 2026-10-02): the title says in plain words what the task does or checks ("Rebuild the Trader for the reconnect fix", not "T-45"), at most about 8 words, and comes first everywhere: headings `#### Title (T-nn)`, History lines, the For you list, status lines and every report to the owner. The id is only a short tag in brackets after the title, for cross-references; never write an id alone.
- **Status lives here, under each slot.** A session takes its slot, renames the heading to `### <Model> N · WORKING` and writes one line right under it: `Status: <what it does now, how it's going>`, kept current. It edits only its own slot.
- **A working slot is locked.** Nobody else adds, moves or changes the tasks in a `WORKING` slot, so its package isn't changed mid-way; new or unblocked tasks go to a free slot.
- **Editing another agent's file.** Fast work comes first: you may edit a file another agent is working on rather than wait, but leave a comment at the change (`# NOTE <slot>: changed X for Y`) and add a line `Touched <file>: <what>` under your own Status line.
- **Finish completely; don't hang.** A session doesn't leave its slot waiting for one more check, a long run or numbers to arrive. It finishes what it can now, and anything that can only be checked later (a real run's results, a check after a day on the demo) becomes a new small task: in a free slot if it can be done now, in Later with **Blocked by:** if not. Then the session finishes.
- **A task that can't be done is stopped alone** (owner, 2026-10-11): if a task turns out impossible (a step no tool can do, a design question only the owner can answer, a blocker you can't get past now), mark that task only: its heading `#### Title (T-nn) · STOPPED` and one `Stopped: <why, and what's left>` line under it. The rest of the slot is not affected: the session goes on with its other tasks, and a stopped task never holds up the others. A stopped task is not a blocked one (Later is for tasks waiting on a blocker, with **Blocked by:**). It stays in its slot with its reason until the owner, the Executor or the Keeper changes it (KEEPER.md, Task 3, step 6); a session doesn't retry it on its own.
- **The full test suite runs once, by the last slot still working** (owner, 2026-10-09; the full suite takes minutes of CPU, and several sessions at once make it crawl). If another slot is `WORKING`, a session doesn't run `pytest -q` even where CLAUDE.md (Rules of work 10) asks for it: it runs the test groups of what it changed (those stay mandatory before its commit) and says in its report that the full suite was skipped. It puts `- **Cloud sessions leave the Lab's runs to a Haiku check.** A cloud session (claude.ai/code) has no `.env`, no `data/` and no running containers. It writes the code and runs the tests of what it changed in a plain venv (CLAUDE.md, Rules of work 10), nothing more. A check on the running Lab (a test in its container, `research status`, `trader status`, a container's logs, `du` of data/, `docker compose ps`) is an **ops file** the cloud session writes itself: `control/ops/<id>.yaml` (docs/VPS.md → Checks from the cloud), pushed to `main`; the answer is `results/ops/<id>.md` and the session or the next one reads it. Only a step an ops file cannot do (a real run of a new tool, a restart) becomes a new small task in a Haiku slot (run by a session on the owner's PC, which reaches the VPS Lab with `ssh vps1`): what to run, what counts as passing, and which task it closes. The cloud task finishes, the session merges its branch into `main` and pushes it (CLAUDE.md, Rules of work 9), and the Haiku task, on `main`, closes it.
- **The Haiku slots are the Keeper's** (owner, 2026-10-11; KEEPER.md, a Haiku routine at 22:00 and 10:00 UTC): every agent puts there the **checks after time** (once a result lands, after a deploy or a day on the demo) and the **simple tasks that block nothing and can wait** (a re-run, a look at a service, a small fix with its test: what to do and what counts as passing), and the Keeper does up to 3 a run; a Haiku task in Later moves up when its blocker is gone (the Keeper does that too). The Keeper is in the cloud (no ssh, no Docker, no PC): a task that needs `ssh vps1`, the PC's Docker or the panel starts with **PC only.** and waits for a Haiku session on the owner's PC.
- **Every slot is named by its model** (owner, 2026-10-09; the slot name is the suggested model): Opus for design, statistics and foundation code, Sonnet for well-specified work on existing code, Haiku for running, reporting and simple tasks (a Haiku session may hand its searches and reads to a Haiku subagent, CLAUDE.md Rules of work 13). A task in Later names its own model.
- **When you finish,** remove `· WORKING`, your Status line and your Touched lines. Each finished task is deleted and gets its History line; each stopped task stays under the slot with its `· STOPPED` heading and its `Stopped:` line (the why). Then the session ends.
- **Update TODO.md after each task, not at the end** (owner, 2026-10-11): the moment a task is done or stopped, write it here (deleted with its History line, or `· STOPPED` with its `Stopped:` line) and move the Status line to the next task, so the file always shows what is really done even if the session ends early.
- **Approval given means go** (owner, 2026-10-27): when the owner approves what a task was waiting for (an APPROVED in IDEAS.md, "I approve", a yes to a source or a change), the session does not ask again: it records the approval in IDEAS.md, moves the blocked task to a free slot, whose session builds it in its run. It asks again only for what the approval did not name.
- Done: delete the task and add one line at the top of History: `date · Title (T-nn) · SMALL|BIG · DONE · what came out, in a few words`. Keep the 10 newest lines.

**Names:** the **Trader** is the trading bot (trades, keeps only its journal); the **Lab** holds the history and runs research and analysis, 24/7 on the VPS (docs/VPS.md); the PC runs the panel and a helper that lends its cores; the AI agents run in the cloud ([CLAUDE.md](CLAUDE.md)).

## Owner's findings

<!-- Jacek: write anything you noticed here, one bullet each, e.g. "- the Strategies page shows no 10Y for index_orb". The Executor takes these first. -->

- The spread logger WORKS (owner session, Sonnet 5.5, 2026-10-22 10:25 UTC): the Trader was force-deployed twice (`scripts/trader_autodeploy.py --force`, the owner's hard way, demo only), `spreads_on` answered ON, and `data/brokers/spreads/2026-10-22.csv` on the VPS holds IC Markets and Pepperstone quotes (110 and 100 rows in the first minutes). Nothing to do for T-195's switch-on or its Trader-behind case; only the check of `results/brokers/SPREADS.md` after the next hour and, from 2026-10-23, T-196.



## For you

### Choose the free research model (big-pickle silent)
The free model `opencode/big-pickle` gave no answer to `harvester_ping` before and after a harvester restart (09:00 and 09:08 UTC, results/ops/), and 10 topics time out (results/HARVESTER.md). `auth_status` says the OpenCode login works, so the model is slow or down, not an expired key. Keep waiting or pick another free model: the owner's choice.

### Check the Keeper routine on claude.ai
The doctor's "Every routine ran on schedule" line fails: the Keeper wrote nothing from 2026-10-21 10:50 UTC until this run (2026-10-28 09:10 UTC). Check that the "TradeLab Keeper" routine (claude.ai/code/routines) is on, at its hours (00:00 and 12:00 Polish time) and not out of credit.

### Four tests red since the 50-trade archive minimum
DONE (owner session, Sonnet 5.5, 2026-10-27): the Developer was right and the recommended split is built. `archive.min_trades` (50) now only judges **archiving** (a period counts, `archive.judge`, `waiting`); the new `archive.proof_trades` (100, bounds 100 .. 500, control/evidence.yaml) is what every **proof** reads: the placebo and 3x-slippage jobs, the better-version switch (`candidates.py`), the luck and holding verdicts (`luck.py`, `compare.py`, `tradelab research sources|compare`). The 4 tests are green again (test_candidates, test_luck, test_archive, test_compare). Worth having: the 50 gets more versions judged (fewer stuck in "too few"), and an archive on 50 trades still needs the interval wholly below 0; it must not decide proof or a champion switch. The Inventor owns these rules from now on (INVENTOR.md, Rules steward; log: research/RULES_LOG.md).

### Spread log running
(owner session, 2026-10-25) The spread log has run since 2026-10-22, both brokers; read results/brokers/SPREADS.md for IC Markets against Pepperstone. It stays on for the 14 days the summary uses.


### Haiku 1

`You are Haiku 1: do every task assigned to you in TODO.md, following CLAUDE.md.`

**Suggested model:** Haiku: running, reporting and simple tasks; hand the searches and reads to a Haiku subagent (CLAUDE.md Rules of work 13).


#### Check the demo's sizing weights after the fix (T-170)
Progress (Keeper 2026-10-20 10:30 UTC): (1) deployed 957ca92: every Lab service runs 8c701c9 (newer), the Trader still an older image (busy with 8 positions; rebuilds when idle, 13:07 UTC); (2) control/sizing.yaml is `v: 4` (T-190's version), equal_swing, enabled, index_orb 0.534; (3) not checked: `trader_status` gives no per-trade planned risk; needs a trade opened after the Trader's rebuild. Still open.
Haiku. Small. Built by Opus 2 (T-126, 2026-10-16). Due now, its blocker passed (2026-10-18): 2026-10-17 18:00 UTC (the push deployed and a day on the demo). (1) `tradelab ops ask deployed commit=957ca922 --wait`: every Lab service and the Trader run it or newer. (2) control/sizing.yaml on `main` has `v: 3`, `enabled: true`, and `from:` lists all four demo families with their trading versions (supertrend_ema200_trend v9 included); the weights near index_orb 0.53, supertrend_ema200_trend 0.73, ger40_h1_dual_ma_long_trend 1.33, tokyo_fix_gotobi 1.42 (they move only if a 10Y row or a pin changed). (3) `tradelab ops ask trader_status --wait`: each trade opened after the deploy has planned risk = $100 × its family's weight (rounded down to the lot step). Passing: (1)-(3); a trade at $100 flat or a weight missing → a task in a free Opus slot naming the trade and the bundle (`tradelab ops ask bundle --wait`). **Files:** TODO.md. **Docs:** none.


### Sonnet 1

`You are Sonnet 1: do every task assigned to you in TODO.md, following CLAUDE.md.`

**Suggested model:** Sonnet: well-specified work on existing code and data.

#### Enable the families that passed the 6-month check (T-209) · STOPPED
Stopped: (Executor 2026-10-28) `gate.enable()` ran as a dry run and was reverted. It would switch on crypto_donchian_trend (champion v3, which the same gate archives: 5 of 10 years positive), eu_close_selloff_continuation_f v6, gold_friday_calendar_long v1, h_turnaround_tuesday v1 and keltner_d1_trend v2, with no check of the demo section's switch-on tests (10Y interval above 0, placebo and 3x stress answered). Fix first (Sonnet or Opus): make `enable()` skip a version `archive.judge` would archive, and require the demo section's tests; then run it. The 6-month result alone does not put a family on the demo.

### Opus 1

`You are Opus 1: do every task assigned to you in TODO.md, following CLAUDE.md.`

**Suggested model:** Opus: design, statistics and foundation code.

#### Show the demo account's balance in the daily report (T-205)
Opus. Small. Owner order (2026-10-25): the report tells the current balance of the account, updated every day by the Keeper. The Trader already writes an equity row (balance, equity, currency) every 15 minutes (node/runtime.py) and `tradelab/ops.py` MONEY_RE hides money in ops answers, as CLAUDE.md Never asks (no money amounts or account numbers in anything that leaves the repo). Build: (1) an ops kind `balance` (or a line in the analyzer's nightly run) that reads the latest equity row and writes one line, the balance and equity of the demo account, with its time; (2) KEEPER.md Task 1: once a day the Keeper asks it and puts the line in its RAPORT.md entry; (3) CLAUDE.md Never: one exception for this one line (the demo account's balance and equity, never the login, a token or the live account), only if the owner confirms where it may appear: git (RAPORT.md) or only the panel and a file on the VPS. Passing: the line appears with today's time; tests for the new kind; no login or token in any output. **Files:** ops.py, scripts/lab_ops.py, KEEPER.md, CLAUDE.md. **Docs:** VPS.md.


### Haiku 2

`You are Haiku 2: do every task assigned to you in TODO.md, following CLAUDE.md.`

**Suggested model:** Haiku: running, reporting and simple tasks; hand the searches and reads to a Haiku subagent (CLAUDE.md Rules of work 13).

#### Enter the FOMC, CPI and NFP dates 2016-2026 (T-206)
**PC only.** Haiku. Medium. The event calendar (docs/EVENTS.md, Developer 2026-10-26) holds the US market's holidays, half days and expiries, but no release dates: the cloud routines cannot reach the official pages (the agent proxy denies federalreserve.gov, bls.gov, ecb.europa.eu, bankofengland.co.uk, bea.gov, boj.or.jp; measured 2026-10-26), and a date typed from memory is a wrong test. **Never type a date from memory: every date comes off the official page, or that year is left out.** Do, on the owner's PC (pull `main` first): for each year 2016-2026, open https://www.bls.gov/schedule/news_release/<year>_sched.htm, copy the whole schedule table into a text file and run `tradelab events add --kind CPI --year <year> --source <that URL> --file <file>` and the same with `--kind NFP` (the same page holds the Consumer Price Index and the Employment Situation rows; `add` ignores everything that is not a date, so one paste serves both kinds, and it writes nothing while the count looks wrong: read what it says before using `--force`). Then the FOMC: https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm for 2021-2026 and https://www.federalreserve.gov/monetarypolicy/fomchistorical<year>.htm for 2016-2020, `--kind FOMC` (a two-day meeting's decision day is its second day: `add` takes a range's last day by itself; leave the unscheduled 2020 meetings out). **Passing:** `tradelab events check` has 0 errors, its coverage table shows 8 FOMC, 12 CPI and 12 NFP a year for 2016-2025 (2026 may be short where the schedule isn't published yet), and every note about a count or an unusual day is explained in the History line (the BLS does move a release, and a shutdown delayed some of 2025). Commit `config/events/*.yaml` to `main`. **Files:** config/events/<year>.yaml. **Docs:** none (EVENTS.md has the recipe). PCE, GDP, ECB, BoE and BoJ follow in T-208 once this works.



### Haiku 3

`You are Haiku 3: do every task assigned to you in TODO.md, following CLAUDE.md.`

**Suggested model:** Haiku: running, reporting and simple tasks; hand the searches and reads to a Haiku subagent (CLAUDE.md Rules of work 13).

#### Check the backfill rows of keltner v8 (T-169)
Haiku. Small. Built by Sonnet 1 (T-152, 2026-10-16). **Met 2026-10-27:** the Lab's backfill of keltner_breakout@v8 (10Y, 5Y, 3Y rows in results/data/backtests.csv). Read v8's rows and v6's for the same symbols and periods (from the csv, not your own arithmetic). Passing: History says the swing score (or total R and R a trade) of v8 against v6 on 3Y, 5Y and 10Y, and whether the switch rule (research/candidates.py) took v8; if v8 won, a line in knowledge/worked.md Improvements that worked. **Files:** TODO.md, knowledge/worked.md (only if v8 won). **Docs:** none.

#### Check the luck bootstrap holds the sweeps (T-164)
Haiku. Small. **Met 2026-10-27:** 2026-10-17 (the Lab's next daily luck run after the Developer's push of 2026-10-16) for part 1; a sweep or filter job on 5Y or 10Y answered after 2026-10-16 (results/jobs/<id>.md dated after it) for part 2. (1) results/data/luck.csv on `main`: every row's `at` ends `luck v3` and the header has the `sweeps` column; results/COMPARE.md → Against luck still lists every trading version. (2) once such a job is answered: luck.csv's `sweeps` > 0 on that period, and `tradelab ops ask logs service=research lines=300 --wait` shows no `luck` or `daily` error. Passing: both; a fail → a task in a free Opus slot naming the line. **Files:** TODO.md. **Docs:** none.

#### Observe the free research topics that timed out on 2026-10-12 (T-145)
Haiku (the Keeper). Small. Owner: ignore for now, keep it in mind and observe. **Met 2026-10-27:** 2026-10-20 (a week of results). The Keeper restarts the harvester container when free topics time out (KEEPER.md, Task 1). The three explore topics `explore-20261012-1552`, `-1752` and `-1954` timed out on the free model ("free limit?", results/HARVESTER.md). Passing: one History line saying whether their results arrived (how many) or are still missing, and whether the restarts helped. If still missing after the date, one For you line: the free research model needs changing, the owner's choice. **Files:** TODO.md. **Docs:** none.


### Haiku 4

`You are Haiku 4: do every task assigned to you in TODO.md, following CLAUDE.md.`

**Suggested model:** Haiku: running, reporting and simple tasks; hand the searches and reads to a Haiku subagent (CLAUDE.md Rules of work 13).

#### Check the new symbols' history and the data size (T-127)
Progress (Keeper 2026-10-28 09:10 UTC): results/DATA.md (pass of 2026-10-23) lists all seven new symbols, 112-183 months each, 0 broken bars; data/ is 6.43 GB on the VPS, over the 5.5 GB this task asks for (the disk limit is 70 GB, not at risk). Not checked: the UK100 stray files (no ops kind lists files). Still open.
**Met 2026-10-27:** the weekly data check (results/DATA.md, last full pass 2026-10-09) lists none of the seven new symbols yet: its next pass, after 2026-10-16, does.
Haiku (the Keeper). Small. T-124's download finished 2026-10-12 01:32 UTC (all seven 100%; XNGUSD starts 2017-07, 113 months; UK100's M1 folder holds 253 files, 131 expected: check for stray files). Passing: results/DATA.md shows each new symbol from 2016 (about 120 months or more; JP225, UK100 and XNGUSD may start later: write when), no broken bars, the suspect months noted; results/VPS.md's data/ under about 5.5 GB. Report the months and sizes in History. Failing: a symbol stuck or missing → a Sonnet task with the log lines.

## Later

### The 6-month gate (owner, 2026-10-26)

#### Check the new rules on the Lab's numbers (T-210)
Sonnet. Small. **Blocked by:** T-209 (gate.csv has every version's years and 3x-slippage 10Y). Read what archive auto archived under the best-year (under 40%), positive-years (6 of 10) and 0.03R-at-3x-slippage rules and list any family that looks wrong; the numbers are control/evidence.yaml → archive. Only 61 of the versions had trade logs on the PC, so the full effect is not known yet.

#### Start new versions at a quarter of the risk until 100 trades (T-212)
Opus. Medium. A version kept with 50 to 99 trades has a margin of about +-0.4R; trade it at a quarter of the normal risk (the small-sample route allows it) until it reaches 100 trades. No owner's yes needed (owner, 2026-10-27: nobody waits for the owner): the Developer decides the sizing change itself (IDEAS.md `APPROVED (Developer, <date>)`).

### The event calendar's other kinds

#### Enter the PCE, GDP, ECB, BoE and BoJ dates 2016-2026 (T-208)
**PC only.** Haiku. Medium. **Blocked by:** T-206 (the same recipe, proven on the US big three). The same as T-206 for the remaining kinds, each from its own official schedule (docs/EVENTS.md names them): PCE and GDP from bea.gov, ECB from ecb.europa.eu (**`--time 13:45` up to the decision of June 2022 and `--time 14:15` from 21 July 2022**: the ECB moved it, so each year up to 2022 goes in as two calls), BoE from bankofengland.co.uk (12:00 London), BoJ from boj.or.jp (`--time` from the page: it varies). **Passing:** `tradelab events check` 0 errors and the coverage table full for those kinds, every count note explained in the History line. **Files:** config/events/<year>.yaml. **Docs:** none.

### The weekend flatten per symbol (TOOLS_AUDIT A-07)

#### Give each symbol its own weekend cutoff, part 2 (T-200)
Sonnet. Small. **Blocked by:** T-202 (the first results/DATA.md with the Friday close section). Part 1 is on `main` (Developer 2026-10-24): the engine closes a `before_weekend` track without `flatten.at` at `symbols.weekend_cutoff(symbol)` (the earlier of Friday 16:45 New York and the symbol's measured close in `WEEK_CLOSE_NY` minus 15 min; the dict is empty, so nothing changed yet), the backtest and the Trader alike; DATA.md measures each symbol against its own cutoff and prints, under "The Friday close and the weekend flatten", the exact `WEEK_CLOSE_NY` lines for the symbols held over the weekend (expected GER40, UK100 at 16:00). Do: copy those lines into `WEEK_CLOSE_NY` in src/tradelab/symbols.py (one line each, the comment as printed), `python scripts/test_changed.py`, then a backfill note: every family using `flatten.before_weekend` on a listed symbol (`grep -rl before_weekend strategies/ --include=*.tsf.yaml`, not archive/: ger40_four_ema_long, ger40_late_lunch_long, ftse_rebalance_auction_short …) gets `tradelab research backfill --next family@vN` and one line in research/journal (its numbers change). **Passing:** the tests pass, DATA.md's next pass shows those symbols' cutoff 15:45 and 0% misses. **Files:** src/tradelab/symbols.py, research/journal/. **Docs:** research/TOOLS_AUDIT.md A-07 (done).

### Checks after time

#### Check the Lab reads the VIX file each day (T-215)
Haiku. Small. Built by the Developer (2026-10-28, T-153 part b: research/vix.py). **Blocked by:** 2026-10-29 05:00 Polish time (the research worker's first daily read after the push). (1) results/data/vix.csv on `main`: header `date,vix,vix3m,vxn,gvz,ovx`, first row 1990-01-02, about 9,300 rows, the last one the previous US trading day; vix3m, vxn, gvz, ovx filled from 2009. (2) `tradelab ops ask logs service=research lines=300 --wait`: a `vix: N days` line, no `vix:` warning (a Cboe file blocked from the VPS → the FRED line or the warning names it). **Passing:** (1)-(2); History names the row count and the last day. A missing file or a warning for every series → a task in a free Opus slot with the log lines. **Files:** TODO.md. **Docs:** none.

#### Check the Event Lab's first study and news-avoid jobs on the Lab (T-214)
Haiku. Small. Built by the Developer (2026-10-27, the Event Lab part 3: formations/eventlab.py). **Blocked by:** the Formationer's verdict of `event_opex_pre` (results/formations/event_opex_pre.md on `main`) and the first answered `auto-news-*` job (results/jobs/auto-news-*.md). (1) formations/event_opex_pre.yaml has a `results:` block with `events` ≥ 100 (about 120 a symbol: one a month, US500 and NAS100) and a status. (2) Each answered results/jobs/auto-news-<family>-v<N>.md has rows for the base, `+no_holiday_day`, `-no_holiday_day`, `+no_opex_day`, `-no_opex_day`, the `+` rows with trades. (3) `tradelab ops ask logs service=research lines=300 --wait` shows no `event lab:` warning. **Passing:** (1)-(3); report in History the verdict and any family whose `+` row beats its base. A study with 0 events or a `+` row with 0 trades → a task in a free Opus slot naming the file (the event functions read nothing on the Lab: T-213 first). **Files:** TODO.md. **Docs:** none.

#### Check COSTS.md measures the demo's swaps (T-203)
Haiku. Small. Built by the Developer (2026-10-25: execution/trading.py writes each trade's `swap`, analyzer/costs.py → COSTS.md "## Swaps"). **Blocked by:** the Trader running the commit of 2026-10-25 (`tradelab ops ask deployed commit=<the developer commit of 2026-10-25> --wait`, the Trader included) and then a demo trade held over a rollover closing after it (the gold or BTC trends hold nights), plus the next nightly analyzer run. Read results/COSTS.md on `main`: the section `## Swaps` has a row for that trade's symbol and side (not `- none recorded yet`), its `model` equal to config/costs.yaml's `swap` for that side, and `x model` a plain number. Passing: History names each row (symbol, side, N, median, x model). Still `- none recorded yet` after such a trade → `tradelab ops ask logs service=analyzer lines=200 --wait` and the trade's journal row (`trader_status`): a task in a free Opus slot naming whether the row has `swap`. **Files:** TODO.md. **Docs:** none.

#### Check DATA.md shows each symbol's Friday close (T-202)
Haiku. Small. Built by the Developer (2026-10-24: research/datacheck.py). **Blocked by:** the weekly data check's next full pass after 2026-10-24 (results/DATA.md's "Last full pass" dated 2026-10-30 or later; this pass reads every month once more, so it may take longer). Passing: DATA.md has the section "The Friday close and the weekend flatten" with every symbol of its first table, about 52 Fridays each (fewer for US30), the 24/7 coins closing at 24:00 and missing nothing, the FX pairs and gold at ~17:00; report in History which symbols it names as held over the weekend (expected: GER40 and UK100 on M1-M30). Then T-200 moves up to a free Opus slot. Failing: the section missing or empty → a Sonnet task with the research log lines (`tradelab ops ask logs service=research --wait`). **Files:** TODO.md. **Docs:** none.

#### Check the nightly test run is green after the Lab-env fix (T-194)
Haiku. Small. **Blocked by:** the nightly run of 2026-10-28 03:00 UTC (the 2026-10-27 run was red on 4 tests, fixed that day). Read results/TESTS.md on `main`: written after 2026-10-22 03:00 UTC on a commit that contains the fix, **Status: green**. Passing: green. Still red → read each red test's message; a test that passes in a cloud container but fails on the Lab most likely reads something of the Lab's own (an environment variable, a path such as /harvester or /work): a task in a free Opus slot naming the test and what it read. **Files:** TODO.md. **Docs:** none.

#### Check the harvester names the free limit when it hits (T-186)
Haiku. Small. Built by the Executor (T-179, 2026-10-19). **Blocked by:** the first free-limit message after the owner replaces the expired key (the harvester log shows `free limit hit (...)`). (1) `tradelab ops ask logs service=harvester lines=500 --wait`: find the line `harvester: ... hit the free limit: <message>; last lines: ...`. (2) Passing: the line exists, results/HARVESTER.md says `free limit hit (<message>): waiting until ...`, and no topic was counted as failed for it. If a real quota message is NOT matched by `QUOTA_RE` in src/tradelab/research/harvester.py (the log shows an ordinary "gave no result" with the message in its tail), write the exact text in a Sonnet task to add its pattern.

### The Execution Lab: pay less for the same signals (IDEAS.md D-03, owner-chosen 2026-10-15)

#### Let the Trader place limit-then-market entries (T-160)
Opus. Medium. **The Execution Lab, part 4: how orders reach the broker.** The owner approved D-03 with this part (2026-10-15); it is built only when a version whose limit entry wins (results/EXECUTION.md's `best`, T-159 done 2026-10-18) is switched in by the rule. **Blocked by:** a version whose limit entry wins: none does yet (T-173, read 2026-10-25: all five demo versions' jobs say `best: none beats its own entry in every period`); a new `job: execution` whose `best` names a variant reopens it. The Trader places the limit at the broker with its expiry (n bars), then the market order on expiry when `then: market`; partial fills and a restart mid-wait handled as the stop and limit entries are (I-010); the same reading as the backtester (strategy/orders.py). **Passing:** tests with the fake server (broker/ctrader/fake_server.py: a fill, an expiry then market, a restart during the wait), the full suite, then a Haiku task: after a day on the demo, each limit entry's fill or expiry in the journal matches T-155's twin. **Files:** execution/trading.py, strategy/orders.py, broker/ctrader/, tests/. **Docs:** docs/ARCHITECTURE.md, docs/BROKER.md. ⚠ **Careful:** demo only; live mode, ALLOW_LIVE and control/safety.yaml untouched.

### The evolver invents: exits and entries (T-144 part 2)

#### Let the evolver invent exits and entries (T-144 part 2)
Opus. Big. Owner-approved (IDEAS.md I-024 part 5). Part 1 (the invented filters, 2026-10-14: evolver/features.py, `climb.invent: [filters]`, `decide.climb_invented`) is on `main`. Next, stage by stage as the design says ([docs/superpowers/specs/2026-10-12-swing-score-design.md](docs/superpowers/specs/2026-10-12-swing-score-design.md) §5): **exits** (from the climb's MFE / MAE hints, the exit rules the engine already runs: break-even at k R, a trailing stop from k R, a time exit after n bars, each a new `tune` param with a range, `climb.invent: [filters, exits]`, at most 1 a chain), then **entries** (the entry AND one feature condition, or the trigger's indicator swapped for its relative, or the mirrored side through strategy/invert.py; at most 1 a chain). The same guards as part 1: 1.5 se, the null chains invent too, every candidate a ledger trial, `origin: invented` marks. **Blocked by:** part 1 earning its keep: the Lab's first chains with invented filters (results/EVOLUTIONS.md rows `(invented: ...)`) show an invented filter kept on train and a version that holds on check and the noise test, or the Inventor decides to go on anyway (T-147 reports what they show). **Files:** evolver/features.py, evolver/climb.py, evolver/variants.py, control/evolution.yaml. **Docs:** docs/EVOLUTION.md §4 step 3a.

## History

2026-10-28 · Enable the families that passed the 6-month check (T-209) (Executor, Sonnet 5.5) · SMALL · DONE · research/gate.py `enable()` now enables a champion only when archive.judge says `keep` (else "not enabled"), 2 tests in test_gate.py; it is not run: the demo section's placebo and 10Y-interval checks stay the Executor's switch-on
2026-10-28 · Run the event functions' real-bar test on the Lab (T-213) (Keeper, Haiku 5.5) · SMALL · DONE · `ops ask pytest` on tests/unit/test_event_functions.py: 11 passed, 0 skipped (the real XAUUSD holiday test ran)
2026-10-28 · Check COSTS.md counts the Trader's delay (T-199) (Keeper, Haiku 5.5) · SMALL · DONE · results/COSTS.md has the `The Trader's delay` table (NAS100: 16 entries, median 0, interval [-0, -0]) and costs_measured.csv 36 drift rows; NAS100 market-entry median -0.1 on 29 fills, consistent with its old -0.05 on 22 plus a drift of 0
2026-10-28 · Stress-test every kept version, not only the candidates (T-211) (Executor, Sonnet 5.5) · SMALL · DONE · research/candidates.py `kept_versions` (gate.judged = keep) gets the 3x-slippage job `auto-stress-*` even when it is not a candidate (placebo and regime stay candidates' only); test in test_candidates.py
2026-10-28 · Load the VIX and its sibling indexes from Cboe (T-153) (Developer, Opus 5.5) · MEDIUM · DONE · research/vix.py reads Cboe's daily VIX (1990 →), VIX3M, VXN, GVZ, OVX once a day into results/data/vix.csv (FRED VIXCLS the backup); the `vix` indicator reads it point in time (`vol: {fn: vix}` → `vol > 25`), Lab only like `sentiment`; part (a) the six indicators was done 2026-10-22; Lab check T-215
2026-10-27 · Build the Event Lab, part 3: event studies and news-avoid jobs (Developer, Opus 5.5) · MEDIUM · DONE · `formations/eventlab.py`, run by the research worker every 10 min, writes only what is missing: an event study per covered kind (formations/event_<kind>_<window>.yaml, H1, windows fixed in advance: `pre` long 24 h into the event, `post` the release bar's direction for 4 h; a kind only when the calendar holds it in every year of the 10Y period and it has ≥ 100 events over its symbols) and a news-avoid filter job per candidate family (control/jobs/auto-news-<family>-v<N>.yaml: `avoid_<kind>` 30 min around each release, `no_holiday_day`, `no_opex_day`; rewritten only when the covered kinds change). Filed today: event_opex_pre and 10 family jobs (only the derived kinds are covered); FOMC, CPI, NFP enter by themselves with T-206. 22 new tests (tests/unit/test_eventlab.py); docs/EVENTS.md. The Lab check: T-214
2026-10-27 · Remove the PC helper containers check (T-165) (owner) · SMALL · CANCELLED · owner: no PC helper any more, so the check of the PC's containers is dropped
2026-10-27 · Remove the detectors v2 task (T-56) (owner) · MEDIUM · CANCELLED · owner: dropped; its blocker topic trend-detection-market-structure is not in research/topics.yaml
2026-10-27 · Remove the PC helper check (T-114) (owner) · MEDIUM · CANCELLED · owner: no PC helper any more, so its away-levels check is dropped
2026-10-27 · Delete the old branch claude/jolly-wright-upi2yc (owner) · SMALL · DONE · zero commits not in `main` (its last commit, d09744f, was already there); owner: take anything useful, nothing was; remote branch deleted
2026-10-27 · Build the Event Lab, part 2: the calendar in the engine (T-207) (Developer, Opus 5.5) · MEDIUM · DONE · `minutes_to(K)`, `minutes_since(K)` and `event(K)` are expression functions (strategy/expr.py) read at each bar's close from `Calendar.*_series` (events.py), the engine and validate's dated examples give every bar its close time; **unknown, never 0 or false, wherever the calendar is silent** (the bar's year, the event's year or a year between holds no event of that kind), a calendar file that doesn't load leaves every event unknown; 11 new tests (tests/unit/test_event_functions.py: the counts, the gaps, the local day, the three-valued logic, a synthetic backtest trading only or never on OPEX day), the full suite passes; STRATEGY_FORMAT.md §3.6, EVENTS.md. The real-bar test runs on the Lab: T-213
