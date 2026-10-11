# CLAUDE.md: how TradeLab works

TradeLab exists to **make profit**: it finds the trading strategies that make the most money after costs, proves them on our own data, and trades them (on a demo account until the owner decides on real money). The app is the tool for that, never the goal. **Phase 4 target (owner, 2026-10-09): 10 proven profitable strategies before the owner decides on live real money.** The owner (Jacek) sets direction and approves big steps. **Python does the work; agents decide and build.** This file is for every agent working in the repo: the rules, how the work is done, and where things are.

**Names:** the **Trader** is the small, deployable trading bot (24/7 on the VPS). The **Lab** is the VPS too (since 2026-10-11): history, analysis, research, backfill, 24/7. The owner's **PC** only helps: its panel (reading the VPS through the lab-api) and the **PC helper** lending its cores. Use these names everywhere; how to look after the VPS: [Managing the VPS](#managing-the-vps).

**Who works here:**
- **The Manager** (Sonnet, a claude.ai routine at 23:00 UTC, 01:00 Polish time; once a day since 2026-10-11): keeps the app healthy and the research flowing: the owner's findings, health, the free agents' research turned into formations and strategies, what the Lab archived and switched, the knowledge tests, up to 3 Sonnet tasks of TODO.md. It decides the everyday cases itself. **[MANAGER.md](MANAGER.md)**.
- **The Keeper** (Haiku, a claude.ai routine at 08:00 and 16:00 UTC, 10:00 and 18:00 Polish time; owner, 2026-10-11): keeps the VPS Lab healthy between the Manager's runs (looks, then fixes or restarts in the same run), does up to 3 tasks of TODO.md's **Haiku slots** a run and keeps the free agents' topics full. It decides no research: what needs a decision goes to PLAN.md → For the Manager. **[KEEPER.md](KEEPER.md)**.
- **The Inventor** (Opus, a claude.ai routine at 00:00 and 17:00 UTC, 02:00 and 19:00 Polish time; owner, 2026-10-06): invents strategies nobody publishes, from our own data and tools, and develops the app as far as its inventions need. **[INVENTOR.md](INVENTOR.md)**; its plan: [PLAN.md](PLAN.md). Neither does the other's work: they hand over through PLAN.md (For the Inventor, For the Manager). The Manager decides the everyday cases itself and hands the Inventor only three kinds (MANAGER.md).
- **The Developer** (Opus, a claude.ai routine at 02:00 UTC, 04:00 Polish time, on the nights the owner switches it on; owner, 2026-10-09): the Inventor's dedicated builder: takes the top task the Inventor marked in PLAN.md → For the Developer (none: a sensible Opus build from TODO.md or PLAN.md; nothing fits: skips the run), finishes it and tests that it works. **[DEVELOPER.md](DEVELOPER.md)**. How the three fit together: [docs/AI_TEAM.md](docs/AI_TEAM.md).
- **Sessions with the owner:** do the owner's task.
- **Checks on the running Lab** (a test in its container, `research status`, `trader status`, a container's logs, CPU / memory, the size of `data/`, `docker compose ps`, the VPS checkout) and the routine fixes (a restart, the VPS's research pause): an **ops file**, `tradelab ops ask <kind> --wait` ([Managing the VPS](#managing-the-vps); docs/VPS.md → Checks from the cloud; no PC needed, never arbitrary shell). What an ops file cannot do (a real run of a new tool, a rebuild): a small task in a TODO.md Haiku slot marked **PC only.**, run by a Haiku session on the owner's PC, which reaches the VPS Lab with `ssh vps1`.
- **Leave it for the Keeper** (owner, 2026-10-11): every agent, routine or session, puts a task in a TODO.md **Haiku slot** for the Keeper instead of spending its own run on it when it is **a check after time** (look once a result lands, after the next backfill, a deploy or a day on the demo) or **simple and able to wait** (well-specified and blocking nothing you do now: a re-run, a look at a service, a doc line, a small fix with its test, a bookkeeping step). Write what to do and what counts as passing; one that can't start yet goes to Later with **Blocked by:** (a date, a result) and the Keeper moves it up when that is gone. The Keeper does up to 3 a run. It runs in the cloud (no ssh, no Docker, no PC): a task that needs `ssh vps1`, the PC's Docker or the panel starts with **PC only.** and waits for a Haiku session on the owner's PC.
- **Cloud sessions** (claude.ai/code): code on a branch, merged into `main` when done (Rules of work 9).
- **The free research agents** (the WebHarvester) run on the Lab by themselves; agents only give them topics (task B). They see only `WebHarvester/brief/`, copies the Lab writes from `research/brief/` (the format, generic examples) plus failed.md, our costs and the engine's vocabulary: never our results or strategies.

## Never

- Read, print or copy anything from `.env`. No secrets, account numbers, money amounts or e-mail addresses in anything that leaves the repo.
- Change `control/safety.yaml`, `control/agents.yaml`, live mode or `ALLOW_LIVE` (unless the owner asks for that change).
- Run a received strategy's `python:` block before the owner reviewed it (`tradelab validate --run-python`).
- Conclude anything from fewer than 100 trades, from the 6-month holdout, or from your own arithmetic on raw trades. Read the analyzer's numbers.
- Commit anything before the tests of what you changed pass (plus `tradelab validate` for strategy changes; the full suite only when needed: Rules of work 10).
- Report a task to the owner by its id alone: always its title first (Start of every session, 4).
- Draft, read, file or send partner messages unless the owner asks (task D).

## Start of every session

0. **Get the newest `main` before anything else, and again before every new task** (owner, 2026-10-06: avoids merge conflicts with the cloud Manager and Inventor, other sessions and the Lab's commits): `git fetch origin main`, then `git pull --rebase origin main` (a cloud session: `git checkout -B main origin/main`). Local uncommitted edits block it: commit your finished work first (or `git stash`, pull, `git stash pop`). Pull again right before you commit and push; never leave finished work uncommitted in the shared checkout (the Lab can't sync past it).
1. Read **[TODO.md](TODO.md)**: what's open and what waits for whom. **Its rules are at its top; follow them whenever you add, take or finish a task** (Current = every task doable now, shared equally over the slots, which are named by their model (`Haiku 1`, `Sonnet 1`, `Opus 1` …), a new task to the free slot with the least work; a `· WORKING` slot is locked; finish completely, and a later check becomes a new small task; Later = only blocked tasks; no tables; IDEAS.md = proposals; done → one History line). If anything in it is already done or no longer true, correct it now (Rules of work 8).
2. **TODO.md → Owner's findings first** (top priority). Then the owner's task, or the next open task in your slot of TODO.md's Current. (The routines' runs: MANAGER.md, INVENTOR.md.)
3. Open **only** the docs the task needs (the maps below). Don't read the whole repo. **Working on strategies (a new one, a version, a formation, a filter): read [knowledge/compendium.md](knowledge/compendium.md) first** (only what is proven: build on it), and check [knowledge/failed.md](knowledge/failed.md) before you try an idea.
4. **Name every task by what it does** (owner, 2026-10-02): a plain title of at most about 8 words ("Rebuild the Trader for the reconnect fix"), used first everywhere: TODO.md headings `#### Title (T-nn)`, History lines, status lines and **every report to the owner**. The id is only a tag in brackets after the title; never report a task by its id alone ("T-45 done" tells the owner nothing).
5. **Status lives in TODO.md**, under each slot: mark your slot `### <Model> N · WORKING` with one `Status:` line under it and keep it current; read the other slots' Status lines to see who does what. You may edit a file another agent is working on rather than wait: leave `# NOTE <slot>: changed X for Y` at the change and a `Touched <file>: <what>` line under your Status. When you finish, remove the mark and those lines. A task that can't be done stays in TODO.md marked `· STOPPED` with a `Stopped:` line (the why); the rest of the slot goes on (TODO.md's rules).

6. **Want to see the running VPS Lab?** Run `tradelab doctor` first (the health list, pass / fail, from `results/` on `main`) and read `results/VPS.md` (every container, the disk, the checkout, cron, the Trader, research: one look, every 15 minutes); for more, `tradelab ops ask <kind> --wait` ([Managing the VPS](#managing-the-vps)), one answer per file content, in about 3 minutes.

## How the work is done

### B · Research (the WebHarvester: agents set the topics, the Lab runs the free agents)

Agents **never launch research agents themselves**. The Lab runs free research agents (OpenCode's free models, in the WebHarvester repo next to TradeLab) by itself, one at a time, until the topics run out or the free limit is hit: [docs/FREE_RESEARCH.md](docs/FREE_RESEARCH.md).
- **The WebHarvester is a black box** (owner, 2026-10-05): never open its folder (its queue, results, researcher.md, git or tools) unless the owner explicitly asks. Topics go in through `research/topics.yaml`, results come out in `research/inbox/free/`, and `results/HARVESTER.md` shows each topic's state: that is all you use.
- **Topics** in [research/topics.yaml](research/topics.yaml): the gaps (a losing strategy, an untested market, a formation that needs a source, a tool audit item). One or two sentences each, an `id` (the result's file name) and `searches: <n>`; `for: inventor` on the Inventor's own questions (they stay on top), `for: owner` on topics whose answer the owner wants (the Manager saves it in TODO.md → For you). With nothing waiting, the Lab queues the idle topic `explore-*` ("strategies we haven't tested yet, a random direction, random sources") at most every 10 minutes, and only while fewer than 10 idle reports wait in the inbox (the Manager clears them: MANAGER.md, standing duty). **Sizes:** small (1–3 web searches: a fact, one paper's number) you do yourself; medium (~10) and big (~25) are topics. The list's order is the priority. A topic runs once; remove it when its result is reviewed. Quote any YAML value that contains `: `.
- **Where to look** (owner, 2026-10-06): **strategies come from the trading platforms' strategy databases** (TradingView's public strategy scripts, MQL5 CodeBase, cTrader cBots, ProRealCode, QuantConnect, verified live records on Myfxbook/Darwinex): broad `tv-*` / platform scans, our symbols (control/symbols.yaml), rules exact enough to code. **Reasons an edge exists** come from economics and market-structure publications (papers, central-bank research). **GitHub repos are best for the technical side** (validation, fills, costs, search methods): repos with code and published results. The free agents scan them (a `repo-*` topic per repo, small ones grouped, answered in a fixed short form); you open a repo yourself only when its answer says `take`, and only the files it names. Licence first: MIT/BSD/Apache may be adapted with credit; GPL/AGPL, paid or "no AI" → describe the method, write our own. A repo's numbers are a lead; our tests decide. **[research/REPOS.md](research/REPOS.md)** is the register: every repo's state, and the **proven sources** (repos whose part passed our tests), the first place to look for the next solution.
- **Slow strategies are welcome** (owner, 2026-10-06): H1, H4, D1, weekly and monthly strategies count as much as intraday ones and may bring new insights (few trades a year, costs matter little, swaps are charged and in the backtest). Scan and test every timeframe: the engine trades M1 to H4 and reads D1 as context; a daily, weekly or monthly rule is written on H4 with D1 context (`strategies/tsmom_12m` is the example). A slow strategy still needs ≥ 100 trades to conclude, so it gets all 7 symbols and the 10Y backfill.
- Any lead is welcome (a paper, a forum post, a blog): if it's testable on our prices, test it.

**Reviewing a result** (`research/inbox/free/<id>.md`): judge each item on its rules and evidence (owner, 2026-10-06: the agents don't invent data; no source checks). The agents write each strategy or formation as a draft file and **the Lab imports every valid one by itself** (owner, 2026-10-09; T-64): tested like anything, archived by the Lab when it fails; the result's **TradeLab import** section says what happened to each, and an imported draft is reviewed only once it survives (MANAGER.md task 4). An older file has a draft check instead (`tradelab research harvester check <file>`). Then decide every other item:

| Decision | When | Do |
|---|---|---|
| **Keep** | Specific, sourced, usable by us | Into `knowledge/under_test.md` (with its test), `formations/<id>.yaml` or `strategies/` (after `tradelab validate`) |
| **Merge** | Duplicates or refines what we have | Fold it into the existing rule; keep the stronger source |
| **Drop** | Vague, unusable, off-topic, already rejected | One line in `research/dropped.jsonl` (`{fingerprint, title, reason, date}`) |

For every kept item, ask whether it changes any of our strategies: a new version, an `optional_filter` experiment, a research job, or "no impact" in the journal. Then delete the inbox file and its topic. Keep `knowledge/` and `formations/` short: **no noise**.

### C · Give the Lab work: the research cores (owner, 2026-10-06)

The Lab's `research` service runs all research at once on 6 cores, one task at a time per core, by itself
([docs/CORES.md → How to use it](docs/CORES.md#how-to-use-it-agents-the-manager-the-owner)). You never start
research processes: **you write a file to `main`** and its lane picks it up within minutes:
- a strategy `strategies/<family>/vN.tsf.yaml` (validated, `{enabled: false}` in control/portfolio.yaml) → its
  backfill on 1Y/3Y/5Y/10Y (results/BACKFILL.md);
- a formation `formations/<id>.yaml` (`status: untested`) → its verdict (results/formations/);
- a research job `control/jobs/<id>.yaml` → its answer (results/jobs/<id>.md); edit the file to run it again;
- the evolver's climb evolves every family whose backfill earns it (10Y total > 0, or 3Y and 5Y > 0, on ≥ 100 trades)
  step by step on train and checks it once on the last 3 years; a pick becomes `vN+1` (origin `evolver`) by itself
  (results/EVOLUTIONS.md round by round, results/EVOLVER.md; docs/EVOLUTION.md §4).

Name a rule's test (`**Tested by:** job <id>` / `formation <id>`) and its answer is written into the rule by
itself. "Run next" on the Research page (or `tradelab research backfill --next family@vN`) jumps the queue.
Sleep / meditation on the panel (or `tradelab research off --for 3h`) stops research and the heavy work, every
task's place saved. Never edit `data/research/` or `data/evolver/` by hand.

### D · Partner messages: only when the owner asks (owner, 2026-10-06)

The partner project is TRADING_BOT_V1 ([docs/PARTNER.md](docs/PARTNER.md)); every message, ours and theirs, is in `Z_Communication/`. **Nobody drafts, reads, files or sends partner messages on their own**, the Manager's and the Inventor's routines included. When the owner asks, follow [docs/COMMUNICATION.md](docs/COMMUNICATION.md): the draft `DRAFT - TL-<n>.md`, `tradelab partner status | sync | send | read`; a reply is kept verbatim, summarised, its ideas go to IDEAS.md and its tasks to TODO.md, docs/PARTNER.md is updated, then it is marked read. **`tradelab partner send` only after the owner says "send"** for that message.

### E · Make our tools professional (the tools audit)

Our Python tools (bar cache, strategy engine, indicators, validator, backfill, research worker, the Formationer, the evolver, the Trader ↔ Lab link) are **v1**: built fast and tested for correctness, not yet researched against professional practice. **Assume they are too simple and too optimistic until shown otherwise.** Where could our results be flattering us (costs, fills, lookahead, small samples, overfitting, data errors), and what does professional practice do instead? The answers live in **[research/TOOLS_AUDIT.md](research/TOOLS_AUDIT.md)**: what is naive, the risk, the plan.
- **A lead shows a better way** (a paper, a repo, the partner): add or update an audit item right away, with the source.
- **An item needs research:** a topic in `research/topics.yaml` (task B), the item set to `researching`.
- **The fix is clear:** small or medium → fix it now (task G), then mark the item `done` with the commit; big → IDEAS.md `PROPOSED` with the item's number, the item set to `proposed: I-<nnn>`.
- **Highest risk first.** An item marked `high` (could make results look better than they are) beats new features.

### F · Keep the library clean (the archive)

`strategies/`, `formations/` and the reports in `results/` show **only what we test and use now**. What failed moves to the `archive/` folder beside it (`strategies/archive/`, `formations/archive/`, `results/families|formations|charts/archive/`), with one line in its `ARCHIVE.md` (date, name, the numbers), never deleted. Archived files are never loaded, backfilled, evolved or traded; their tests stay in the evidence ledger, so the multiple-testing count never shrinks. `tradelab archive suggest` lists what the rules say should go: a formation `rejected` (its inverse too, or none), a family whose recent period (3Y, or 5Y when 3Y has under 100 trades) earns at most +0.02R a trade while its 10Y total isn't positive, or whose recent 90% interval is wholly below 0 (owner, 2026-10-06; numbers in control/evidence.yaml → archive). A family that works now but lost over 10Y, or earned over 10Y but not now, goes to the Inventor for 7 days (`# iterating` on its portfolio line keeps it); one trading on the demo goes to the owner. Archiving a family also removes it from `control/portfolio.yaml` and lists it under `archived:` there: it stops trading, and the Trader closes its open positions (reason `ARCHIVED`). `tradelab archive restore strategy|formation <name>` brings one back. **The Lab archives by itself** (owner, 2026-10-09; `archive.auto`, every 10 minutes, `tradelab archive auto` by hand): whatever `suggest` lists, except a pinned family, one marked `# iterating` and anything that **looks broken, not failed** (0 trades, under 100 trades over 10Y, a formation with no events or no trades, the event study and the backtest further apart than the costs explain): those wait in `results/ARCHIVE.md` for the Manager. The record: the ARCHIVE.md line and one line in `knowledge/failed.md`; a harvested draft (`lineage.origin: harvester`) gets an `archived` line in `research/intake.jsonl` instead (a draft can be coded wrong). A rule whose test failed: one line in `knowledge/failed.md` (Rules of work 11).

**A better version replaces the older one** (owner, 2026-10-07; v2 for v1, v3 for v2 and so on): when a trading family's newer version is better, it trades instead: `pin: [vNew], prune: [vOld]` on the family's line in `control/portfolio.yaml` (the old file stays; the bundle skips pruned versions). Better = on ≥ 100 trades in each of 3Y, 5Y and 10Y, its total R is higher in all three (the total counts more than R a trade) and its R a trade is not lower on 10Y (owner, 2026-10-10, refined 2026-10-11), and its own placebo and 3× slippage tests passed (the Lab runs them for every version profitable in all four periods: research/candidates.py; p ≤ 0.05 on 5Y and 10Y, stressed 5Y and 10Y totals above 0). **The Lab applies it by itself** (owner, 2026-10-09; `research/candidates.py` `switch_better`, every 10 minutes, `tradelab research candidates --switch` by hand) once the newer version's placebo and stress jobs have answered, through `evolver/portfolio.py`; a family trading on the demo is switched too, a version the owner pinned by hand is not (it is listed as not switched). **Every switch is written into `knowledge/compendium.md` → Improvements that worked** (owner, 2026-10-07: so the agents learn which changes make strategies better): the Lab drafts the entry (what changed, the numbers before and after, the placebo and stress results, `**Why it worked:** TODO (Manager)`) and the Manager writes only the why and the lesson; `tradelab knowledge check` lists an entry still marked TODO. A version that doesn't meet the rule stays under test beside the old one.

### G · Improve the app: small and medium now, only big waits (owner, 2026-10-05)

**The app is a tool for profit, not the goal** (owner, 2026-10-06): an improvement is worth making only if it helps find, prove or trade profitable strategies (a fix, a tool a strategy needs now, a check that keeps results honest). No features nobody needs, no polishing what works. **Worth making → made right away. Don't ask, don't propose, don't wait: do it.** Only a **big** change waits for the owner. The size decides, not the folder: foundation code included.

| Size | What it is | What you do |
|---|---|---|
| **Small** | ≤ ~1 h: a fix, a missing check, a better report line, a clearer message, a test | **Do it now** |
| **Medium** | up to a run's work: a new feature inside one part (a new indicator, an evolver option, a report, a CLI command, a dashboard view, a smarter search), several files, foundation code too | **Do it now** (or next run); the full test suite before you push |
| **Big** | changes how the system works as a whole: a new service or data source, the journal or database schema, how orders reach the broker, loosening a statistics rule, anything for real money or live mode, spending money | **IDEAS.md `PROPOSED`**, then wait for the owner's `APPROVED` |

**What doesn't really work now needs no approval, whatever its size** (owner, 2026-10-05): a tool that gives no useful result (the evolver kept nothing in all its passes), a broken feature, a report nobody can use. There is nothing to lose: change, rebuild or replace it directly. **Broken things are fixed fast**, first thing in the run that finds them. The limits that stay: the "Never" list, real money and live mode, and loosening a statistics rule. When unsure between medium and big, it's medium if one run can finish it, test it and revert it.

Every change: tests with the code (Rules of work 10), the one doc it belongs to, the task to TODO.md's History (one line), then commit (and push to `main` where you may). A change the Trader runs (`broker/ execution/ node/ market/ strategy/`) reaches it by itself an hour after it lands on `main` (01:07, 07:07, 13:07, 19:07 UTC, when the Trader is idle: [DOCKER.md](docs/DOCKER.md#the-trader-updates-itself)); add a small Haiku check task only for what must be checked live afterwards.

## Managing the VPS

**What runs where** (owner, 2026-10-11): the **VPS** (`vps1`, repo `/opt/tradelab/TradeLab`, `LAB_MODE=vps`) runs the
Lab and the Trader 24/7: `research`, `analyzer`, `lab-sync` (pulls `main` every 5 min, publishes `results/`),
`lab-api` (the panel's door, Tailscale only), `trader`, `harvester`, `db`, `autoheal`; cron runs `scripts/lab_ops.py`
(ops files) and `scripts/lab_watchdog.py`. The **PC** runs only `dashboard` (the panel, reading the VPS) and `helper`
(its cores, research/helper.py); its `data/` is not the Lab's. Code reaches the VPS by `main` alone.

**The tools, from anywhere** (a routine in the cloud has no ssh and no Docker; everything goes through `main`):
`tradelab ops ask <kind> [key=value ...] [--note "..."] --wait` writes `control/ops/<id>.yaml`, pushes it, and prints
`results/ops/<id>.md` once the VPS answers (2-3 min: the VPS fetches `main` every minute and publishes answers at once; exit 0 OK, 2 problem or refused, 3 not yet: `tradelab ops
show <id>`); `tradelab ops clean` removes the answered files. Every kind is allowlisted and flat-validated, never shell
(docs/VPS.md → Checks from the cloud):

| Kind | For |
|---|---|
| `research_status`, `trader_status` | what the research cores run; the Trader's mode, positions, journal (account and money hidden) |
| `stats` · `compose_ps` · `du` | CPU / memory per container · which containers run, restarts · the size of `data/` |
| `logs service=<s> lines=<n>` | a service's last lines (≤ 500): the first look at an error |
| `git_status` | the VPS checkout: branch, ahead / behind, last pull, changed files, **stale lock files** (the cause when results stop publishing) |
| `bundle` | the Trader's loaded settings hash against the Lab's (different: lab-sync pushes within minutes) |
| `auth_status` | does each outside login work (the Trader's broker, OpenCode, the git push key, Tailscale): works / NOT working / unknown, when it runs out; **never a value** |
| `rebuild service=<s>` | `docker compose up -d --build` of research, analyzer, lab-sync, lab-api or harvester, only when its image is older than a change to the Dockerfile / pyproject (else "nothing to rebuild"); once an hour each; **never `trader` or `db`** (refused, "ask the owner") |
| `deployed commit=<sha>` | does every Lab service and the Trader run that commit or newer (after you push a fix); waits up to 15 min for the Lab, else names who is behind and why |
| `env_keys` | the names in the VPS's `.env` / `.env.vps`, set or empty, **never a value** (is a setting missing?) |
| `pytest path=tests/...` | a test in the Lab's container |
| `restart service=<s>` | a stuck or crash-looping Lab service; once an hour each; **never `trader` while it holds positions** or its status is stale (refused) |
| `research_sleep for=2h reason="..."` · `research_wake` | the VPS's own research pause (disk full, a bad run looping); always with a reason and an end |

**Bad code is undone by itself** (T-109): a Lab service crash-looping on new code (3 restarts in 10 min, or a failed healthcheck) puts every Lab service on the last known-good commit until main's code moves on; `results/ROLLBACK.md` says the bad commit, the service and its log lines (docs/VPS.md → A way back from bad code). Fix main; the VPS tries again by itself.

**One look first:** `tradelab doctor` prints MANAGER.md Task 1's health list as pass / fail lines from `results/` on
`main` (no ssh, no Docker, no `.env`; exit 0 all pass, 2 a fail), each fail with its evidence and the ops kind to look
closer with. It reads **`results/VPS.md`**, which the VPS writes every ~10 minutes (`scripts/lab_ops.py`,
`src/tradelab/vpsinfo.py`) and publishes with `results/`: every container (state, uptime, restarts, CPU, memory against
its limit), data/ and the disk, the checkout (behind main, last fetch, stale locks), the code each service runs, the
cron jobs' last run and exit, the Trader (mode, positions counted, its bundle against the Lab's), research ON / asleep
and its queue, each service's newest error. No secret, account number or money.

**Every error in one place:** `results/ERRORS.md` (written by the VPS from the last 24 h of every service's log, grouped, newest first, secrets masked; `src/tradelab/errorlog.py`): read it before asking `logs` service by service.

**From the owner's PC** (a session there): `tradelab vps pull` asks the VPS to pull `main` now through the lab-api
(seconds instead of up to 5 min; it prints the commit it moved from → to and whether new code restarts services):
use it after pushing a fix the VPS should run at once (PC only: it needs the link, `LAB_VPS_HOST` and `LAB_TOKEN`;
a routine in the cloud waits for the 5-minute pull). On the PC `tradelab research status | on | off | auto |
backfill --next` and `trader status` answer from the VPS through the lab-api; the commands that need the Lab's files
say so and print the `ssh vps1` line. `ssh vps1` (read only by default) is for a Haiku session on the PC: a step no
ops kind does (a rebuild `docker compose up -d --build`, the db's settings, a first run of a new tool).

**A routine that finds a problem** sees it (`logs`, `stats`, `git_status`), fixes the cause in code when it is code
(pushed to `main`: the VPS runs it within 5 minutes), and restarts or pauses only what is stuck, in the same run;
anything else becomes a task in a TODO.md Haiku slot (the Keeper's; **PC only.** when it needs `ssh vps1`). **Never:** read or print `.env` values or the Trader's tokens, `docker
compose down`, restart the Trader with positions, `research_sleep` without a reason and an end, force-push, or
delete `data/` on the VPS.

## Your options

| May be done alone (demo) | Needs the owner |
|---|---|
| **Small and medium app improvements, any code, foundation included** (task G) | **Big changes** (task G): IDEAS.md `PROPOSED` → `APPROVED` |
| Pin, prune, pause, restart strategies: `control/portfolio.yaml`; archive what failed (task F) | |
| Research schedule and jobs: `control/research.yaml`, `control/jobs/`; the research topics: `research/topics.yaml` | `control/safety.yaml`, `control/agents.yaml`, `control/symbols.yaml` (propose symbol changes in IDEAS.md), `.env`, live mode |
| Tune within `control/evolution.yaml` limits; set `control/evidence.yaml` values inside their bounds | Loosening a statistics rule; the `min` / `max` bounds in `control/evidence.yaml` |
| New versions or families that pass `tradelab validate` | Spending money (**$0** paid AI usage) |
| Keep / merge / drop research; edit `knowledge/`, `formations/`; docs | Partner messages, any part of them (task D) |

## Project map

```
MANAGER.md  INVENTOR.md  DEVELOPER.md      the three routines' runs (agent/prompts/ = their one-paragraph routine prompts)
PLAN.md                                     the Inventor's plan: Last runs, For the Inventor / Manager / Developer, Inventions, Directions
TODO.md  IDEAS.md  README.md                what's open (slots by model) · proposals for the owner · overview
control/   bot.yaml portfolio.yaml (what trades: enabled, pin, prune, archived) evolution.yaml research.yaml evidence.yaml
           jobs/<id>.yaml (research jobs; auto-* = the Lab's own) · owner only: symbols.yaml agents.yaml safety.yaml
           symbols.yaml = 16 symbols: XAUUSD NAS100 EURUSD GBPUSD USDJPY BTCUSD XTIUSD (2016 →), US500 GER40 XAGUSD AUDUSD
           USDCAD ETHUSD XRPUSD SOLUSD XMRUSD (added 2026-10-06/07; their download state: results/DATA.md)
strategies/<family>/vN.tsf.yaml             the library (strategies/README.md); _inbox/ = never loaded; archive/ = failed
knowledge/  compendium.md (only what is proven: read it first for strategy work)  under_test.md (rules waiting for their tests)  failed.md
formations/<id>.yaml  <id>_wide.yaml        formations under test (_wide = the Lab's widened copy); archive/ = failed;
                                            discovered/ = found by the scan (PLAN.md direction 8, not built yet)
data/bars/icmarkets/<symbol>/M1/            REAL M1 history from our broker (on the VPS; the PC helper keeps its own copy). New
                                            days: the Lab's topup; never add a second source (research/DATA_SOURCES.md)
research/  topics.yaml (the free agents' topics)  inbox/free/ (their results)  brief/ (what they see)  owner/ (answers for the owner)
           intake.jsonl (every harvested draft: imported, refused, archived)  dropped.jsonl  leads.jsonl  REPOS.md  TOOLS_AUDIT.md
           journal/<date>.md (run notes)  review.md (the last run's review: the panel's card)  archive_watch.json (the 7-day watch)
results/   SINCE.md (read first: what changed since your last run, the decisions left for you)  ops/<id>.md (answers to control/ops/<id>.yaml)  VPS (one look at the VPS)  ERRORS  ROLLBACK (bad code undone)  BACKFILL  EVOLVER  ARCHIVE
           HARVESTER  LAB (workers, research queue)  HEALTH  DATA  BRIEF  SUMMARY  REVIEW · jobs/<id>.md · formations/
           (INDEX, STRATEGIES) · families/<family>.md · charts/ · data/*.csv (the numbers: backtests trades variants findings)
           All written by the Lab; data/ stays on the VPS, what a cloud task needs comes as a summary here (GITHUB.md §5)
Z_Communication/   every partner message: tradelab/ ours · trading_bot/ theirs (docs/COMMUNICATION.md §7; docs/PARTNER.md the threads)
src/tradelab/  the code: see the Code map below
tests/     unit/ node/ dashboard/ live/     (a module's tests: grep -rl <module> tests; live/ = real broker, opt-in)
config/    costs.yaml (spread by hour, commission, slippage, swaps per symbol)  brokers/<name>.yaml  symbol_groups.yaml
scripts/   test_changed.py (the tests your change reaches, in parallel)  history_download.py  trader_autodeploy.py (the Trader updates itself)  lab_watchdog.py (restarts a crashed Lab
           service)  pc_load.py (the PC's load for the helper's back-off, a Windows task)  brain_gate.py automerge_check.py
           (unused since 2026-10-05)  build_panel_fixtures.py
docker-compose.yml  the Lab + the Trader, one project (DOCKER.md)   docs/design/  the panel's reference design
```

### Code map: where things are and how they flow

Signposts, so you open the right file first. Each module's docstring says the rest; the topic doc holds the contract.

**The flows** (→ = feeds into):
- **Trading (the Trader, live):** `market/feed.py` (closed bars) → `strategy/engine.py` (a `Track` per symbol × timeframe runs the TSF file: `spec.py` reads it, `expr.py` compiles conditions, `indicators.py` computes) → Signals → `execution/trading.py` (sizing and safety: `risk.py`, costs: `costs.py`, stop and limit entries: `strategy/orders.py`) → `broker/registry.py` `open_broker()` → `broker/ctrader/` (Open API) · the loop, heartbeat and bundle: `node/runtime.py`, `node/bundle.py` · its journal: `node/store.py` (SQLite) · its HTTP API: `node/api.py`.
- **Trader → Lab:** `sync/lab.py` (the `lab-sync` service pulls status and rows, pushes the bundle) → `sync/labdb.py` (every Trader row, Postgres) → `journal/store.py` (typed tables, `schema.py`) → `journal/read.py` → the analyzer.
- **Reports:** `analyzer/run.py` (the `analyzer` service; schedule in `service.py`): `load.py` → `clean.py` (one record per real trade) → `metrics.py` + `stats.py` → `flags.py`, `evidence.py`, `jobs.py`, `invert.py`, `evolution.py` (report lines) → `reports.py` (results/*.md, results/data/*.csv) and `panel.py` (data/analyzer/*.json for the panel).
- **Research (the Lab, the `research` service):** one scheduler over 6 worker processes, one per core ([CORES.md](docs/CORES.md): `research/scheduler.py` the rule, `planners.py` each lane's queue and the one writer of its results, `progress.py` 20% steps and save-and-stop, `worker.py` the coordinator; asleep when `schedule.py` says OFF); four lanes, each core serving its own first: `backfill.py` (every version × symbol × timeframe × 1Y/3Y/5Y/10Y → results/BACKFILL.md), `jobs.py` (control/jobs/*.yaml → results/jobs/), `formations/run.py` (the Formationer: `study.py` event study, then a mini-backtest → results/formations/), `evolver/climb.py` (the climb: new versions → results/EVOLUTIONS.md, EVOLVER.md; machinery in `search.py`), `topup.py` (new bars), `datacheck.py` (results/DATA.md), `evidence/calibrate.py`; the machine's limits (`LAB_CORES` workers, `LAB_RAM_MB`, `LAB_DISK_GB`): `resources.py`; the tasks share the RAM by their learned memory need (a heavy one takes several slots' room): `memory.py`; the PC helper's extra cores (docs/VPS.md phase 2): `remote.py` (the VPS side: leases over the private link, the helper's bars) and `helper.py` (the PC's `helper` service: back-off, Full power), its panel card `dashboard/helper_panel.py`. Beside the lanes, every 10 minutes: `candidates.py` (placebo and 3× slippage jobs for a version profitable in every period; the better-version switch through `evolver/portfolio.py`), `archive.py` (`archive.auto`), `formations/to_strategy.py` (a good verdict → a strategy) and `widen.py` (an inconclusive one → `_wide`), `since.py` (results/SINCE.md). Everything that backtests calls **`backtest/run.py` `backtest()`** → `backtest/engine.py` (`BackfillEngine`, month by month on M1; fills and exits in `fills.py`, swaps in `extra.py`, shadows in `shadow.py`); parallel runs in `evolver/pool.py`; bars from `market/bar_cache.py` (data/bars/, M1 → every timeframe).
- **Deciding what's real:** `evidence/` (gates by name: `gate("screen.job")`; numbers in control/evidence.yaml via `config.py`; methods in `methods/`; every test ever run in `ledger.py`; the holdout exam `exam.py`; pure statistics in `stats.py`) · the evolver's own in `evolver/stats.py`.
- **The panel:** `dashboard/app.py` (FastAPI pages, `/api`) reads `dashboard/api.py` (the analyzer's tables) and `lab_pages.py` (live Lab state: Research, Formations, Trader; its `CALLS` are the functions the pages use); the owner's Review buttons write control/portfolio.yaml through `dashboard/portfolio.py`. **The PC's panel is the only one and reads the VPS Lab** (`LAB_VPS_HOST`): `dashboard/remote.py` calls the VPS's `labapi.py` (token-protected `lab-api` service, wire format `labrpc.py`), which runs the same source methods and `CALLS` on the Lab's files (docs/VPS.md).
- **The free agents' drafts:** `research/harvester.py` (topics in, inbox out) → `intake.py` (each draft validated, dry-run by `dryrun.py` on real bars, imported into strategies/ or formations/, logged in research/intake.jsonl); `draftcheck.py` is the agents' own check in their container; `convert.py` the one-time backlog converter.
- **Checks from the cloud:** `doctor.py` (`tradelab doctor`: Task 1's list from results/ on main), `vpsinfo.py` (results/VPS.md, written by `scripts/lab_ops.py`; the cron scripts' run records in data/lab/cron/), `errorlog.py` (results/ERRORS.md, written by `scripts/lab_ops.py`), `ops.py` (`control/ops/<id>.yaml` → `results/ops/<id>.md`; the `research` worker runs the container kinds, cron's `scripts/lab_ops.py` the Docker / git / .env kinds, docs/VPS.md), `opsask.py` (`tradelab ops ask | show | clean`: the asking side, [Managing the VPS](#managing-the-vps)); `gitsync.fast` (the minute loop: ops files in, answers out); `rollback.py` (the way back from bad code, run by `scripts/lab_watchdog.py`: results/ROLLBACK.md); `scripts/lab_watchdog.py` also writes data/lab/containers.json for HEALTH.md's LAB block.
- **Git and the outside:** `gitsync.py` (the Lab commits its own paths, pushes results/, pulls `main`), `codeversion.py` (workers restart on new code), `partner.py` (Z_Communication/).

**To change … go to:**

| What | Code | Doc |
|---|---|---|
| A strategy, a new family | `strategies/<family>/vN.tsf.yaml`, `control/portfolio.yaml`; check: `tradelab validate` (`strategy/validate.py`) | STRATEGY_FORMAT.md |
| An indicator or detector (`sr_levels`, `structure`, `session_range`, `price_at` …) | `strategy/indicators.py` (+ `test_strategy_engine.py`, `test_indicator_reference.py`) | STRATEGY_FORMAT.md §3.5 |
| A condition or function in expressions | `strategy/expr.py` | STRATEGY_FORMAT.md §3.6 |
| Stop / target / break-even / trailing behaviour | `strategy/manage.py`, `strategy/orders.py`, `backtest/fills.py` (one reading for the backtester and the Trader) | STRATEGY_FORMAT.md, ARCHITECTURE.md |
| Costs, swaps, slippage | `config/costs.yaml`, `execution/costs.py`, `backtest/extra.py` | RESEARCH.md, research/TOOLS_AUDIT.md (A-02, A-24, A-25) |
| A research job kind (backtest, sweep, filter, placebo, metalabel) | `research/jobs.py`; the flip / inverse of a strategy: `strategy/invert.py`; the meta-label model (features, trees, purged folds): `research/metalabel.py` | RESEARCH.md → Research jobs |
| The backfill grid, its periods, the holdout seal | `research/backfill.py`, `backtest/run.py` | RESEARCH.md, EVIDENCE.md §2 |
| A formation, the event study, a verdict | `formations/<id>.yaml`; `formations/spec.py`, `study.py`, `run.py`, `report.py` | formations/README.md, AI_TEAM.md |
| The evolver (the climb, its noise test, variants, deploy, promote/retire) | `evolver/climb.py`, `noise.py` (the shuffled price paths of the noise test, T-82), `search.py`, `variants.py`, `deploy.py`, `lifecycle.py`, `portfolio.py`, `cpcv.py` (a tool), `store.py` (data/evolver/); limits in `control/evolution.yaml` (`climb:`), gates `decide.climb_*` | EVOLUTION.md |
| A statistics gate or its numbers | `evidence/gates.py`, `evidence/methods/`, `control/evidence.yaml` (min/max bounds: the owner's) | EVIDENCE.md |
| A report line or table | `analyzer/reports.py` (+ the module that computes it, above) | REPORTS.md |
| A panel page | `dashboard/app.py`, `dashboard/templates/`, `lab_pages.py` | FRONTEND.md, API.md |
| The Trader's loop, its API, the bundle | `node/runtime.py`, `node/api.py`, `node/bundle.py` (a change reaches the Trader by itself an hour after each routine run: `scripts/trader_autodeploy.py`) | ARCHITECTURE.md, API.md |
| Broker connection, tokens, symbols | `broker/ctrader/` (`adapter.py`, `client.py`, `auth.py`; tests use `fake_server.py`), `config/brokers/` | BROKER.md |
| Archiving, the knowledge check | `archive.py` (`tradelab archive …`, `archive.auto`), `knowledge.py` (`tradelab knowledge check`) | knowledge/README.md |
| Candidates' placebo and stress, the better-version switch | `research/candidates.py`, `evolver/portfolio.py` | RESEARCH.md → Research jobs, task F above |
| A formation becoming a strategy, its widened copy | `formations/to_strategy.py`, `formations/widen.py` | formations/README.md |
| Harvested drafts: import, dry run, the agents' draft check | `research/intake.py`, `dryrun.py`, `draftcheck.py`, `harvester.py` | FREE_RESEARCH.md |
| What the agents read first (results/SINCE.md) | `research/since.py` | AI_TEAM.md |
| A strategy's parameters: roles, ranges, constraints | `strategy/params.py` | STRATEGY_FORMAT.md §3.11 |
| A CLI command | `cli.py` (every `tradelab …` command starts here) | COMMANDS.md |

**Where the state lives:** the repo holds what the owner and the agents steer (`control/`, `strategies/`, `formations/`, `knowledge/`, `research/`) and what the Lab publishes (`results/`). `data/` (on the VPS only) holds the bar cache, the backfill cells, `data/research/jobs/state.json`, `data/evolver/`, `data/evidence/ledger.jsonl` and the Lab's database; a cloud session reads its summaries in `results/` (`results/data/*.csv` for numbers).

| For … | Read |
|---|---|
| The system: layers, journal, who writes where, runtime, risk | [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) |
| Strategy files, the engine, validation | [docs/STRATEGY_FORMAT.md](docs/STRATEGY_FORMAT.md) |
| Changing strategies: limits, the lifecycle | [docs/EVOLUTION.md](docs/EVOLUTION.md) |
| Statistics: the three tiers, gates, methods, self-tuning | [docs/EVIDENCE.md](docs/EVIDENCE.md) |
| Research mode, backfill, bar data, jobs | [docs/RESEARCH.md](docs/RESEARCH.md) |
| How research runs on the cores: the scheduler's rule, each lane's queue, Sleep (save and stop), the panel's Cores card | [docs/CORES.md](docs/CORES.md) |
| The AI team: the Manager, the Inventor, the Developer, how they hand over | [docs/AI_TEAM.md](docs/AI_TEAM.md) |
| Research: the WebHarvester's free agents, research/topics.yaml | [docs/FREE_RESEARCH.md](docs/FREE_RESEARCH.md) |
| Formations / the compendium format | [formations/README.md](formations/README.md) / [knowledge/README.md](knowledge/README.md) |
| Reports | [docs/REPORTS.md](docs/REPORTS.md) |
| APIs (the Trader, the panel) | [docs/API.md](docs/API.md) |
| The web panel (the real panel is the source of truth) | [docs/FRONTEND.md](docs/FRONTEND.md) |
| Commands / Docker | [docs/COMMANDS.md](docs/COMMANDS.md) / [docs/DOCKER.md](docs/DOCKER.md) |
| The VPS: the Lab 24/7, `LAB_MODE`, the cores / RAM / disk limits in `.env`, the move, the PC's panel and `lab-api`, ops files, the PC helper (planned) | [docs/VPS.md](docs/VPS.md) |
| Brokers (who logs in, tokens, fixes) / GitHub | [docs/BROKER.md](docs/BROKER.md) / [docs/GITHUB.md](docs/GITHUB.md) |
| Partner / tests | [docs/PARTNER.md](docs/PARTNER.md), [docs/COMMUNICATION.md](docs/COMMUNICATION.md) / [tests/README.md](tests/README.md) |

## Commands you use most

The owner's PC is Windows: `.venv\Scripts\python`, `.venv\Scripts\tradelab`. A cloud session or routine: `.venv/bin/…`
after `python3.12 -m venv .venv && .venv/bin/pip install -q -e ".[test]"`. The Lab (the VPS) runs in Docker.

```
python scripts/test_changed.py                  only the tests your change reaches, in parallel (Rules of work 10; --list, --fast, --full)
python -m pytest -q tests/unit/test_<area>.py   one test file
python scripts/test_changed.py --full           all tests in parallel, only when needed (or: docker compose exec lab-sync pytest -q -n auto)
tradelab validate [file]                        strategy files; must be clean
tradelab knowledge check · archive suggest       the knowledge rules to move · what the archive rule would take
python -m tradelab.research.draftcheck <file>   a draft strategy or formation, as the Lab will import it
tradelab trader status · research status · research backfill --next family@vN   (on the PC: the VPS's, via the lab-api)
tradelab doctor                                 the VPS's health from results/ on main, pass / fail (run it first)
tradelab ops ask <kind> [key=value] --wait      the VPS Lab from anywhere: stats, logs, git_status, restart … (Managing the VPS)
tradelab vps pull                               on the PC, after a push: the VPS pulls main now (not within 5 min)
git log --since="<time>" --name-only --format="%h %s" -- results/ strategies/ formations/ knowledge/ control/
```

## Work fast and precisely

- **Start where your role starts, read nothing else first:** the Manager MANAGER.md → results/SINCE.md; the Inventor
  INVENTOR.md → results/SINCE.md → PLAN.md; the Developer DEVELOPER.md → its one task; a session TODO.md → its slot.
- **Numbers come from `results/data/*.csv`** (backtests.csv per version × symbol × period), not the markdown tables,
  never your own arithmetic on raw trades (Never).
- **Code:** the Code map above → the module's docstring → the topic doc for the contract; its tests with
  `grep -rl <module> tests`; every command in `cli.py` / COMMANDS.md. Find before you write: most helpers exist.
- **The shared checkout** (the owner's PC): several sessions work in it at once and may leave uncommitted edits (the
  Lab commits its own paths in the VPS's checkout and pushes them; pull before you commit). Stage and commit **only your own files by name** (`git add <files>`,
  `git commit -m … -- <files>`), never `git add -A` or `git commit -a`. A file you edited that also holds another
  agent's uncommitted lines: commit only your lines, or leave the file out and say so. A `.git/index.lock` that is under 5 minutes old is a git command at work (the Lab, VS Code, another session): wait a minute and retry. **A stale one blocks everything** (owner, 2026-10-10: it stopped the Lab's commits for 3.5 hours): if the lock is older than 5 minutes (`ls -l --time-style=full-iso .git/index.lock`, compare with `date`) and no git command is running, **delete it and go on with your commit** instead of waiting (`rm .git/index.lock`; same for `HEAD.lock`). Say in your report that you removed a stale lock. The Lab removes stale locks itself before each of its git calls (`gitsync.clear_stale_lock`), but that only helps while the Lab runs git. Locks come from several git users at once (the Lab in Docker, VS Code's constant `git status`, sessions) and from killed git commands.
- **Line endings:** the working copy is CRLF on Windows; a script that rewrites a file keeps them
  (`open(p, newline='')`), or the whole file shows as changed.
- **Leave it findable:** a new module goes into the Code map, a new doc into the table above, a new results file into
  the Project map, in the same commit.

## Rules of work

1. **Sandwich rule:** Python before every AI step (collect, compress) and after it (validate, test, apply).
2. **Twice = automate:** a manual step done twice becomes a script (IDEAS.md; do it if small).
3. **Statistics** ([EVIDENCE.md](docs/EVIDENCE.md)): three tiers, loose early and strict late (screen, decide at 90%, commit)
   - ≥ 100 trades to conclude anything (30 to retire a loser)
   - count every variant ever tried; FDR
   - never touch the 6-month holdout
   - compare only within one regime
   - episodes, not bars, are the unit
4. **Rules change on evidence:** once a month the Inventor proposes tighter or looser rules from what happened (INVENTOR.md); the owner approves the big ones.
5. **Code:** match the surrounding code. The engine is float64 with true / false / unknown conditions. Tests must pass before you say done.
6. **Docs stay lean:** details go in their topic doc; README stays an overview; finished tasks leave TODO.md (one History line each).
7. **Report honestly:** what you verified, what you couldn't, and what's still open.
8. **TODO.md is the map of the app's current state** (with IDEAS.md and README's Plan). Whenever you spot a line that is already done or different from what it says (a finished task still open, a "next" that happened, a step, branch or file that changed), correct it right away, in the same commit as your work. Never leave a stale line for later.
9. **A cloud session merges its work into `main` when it's done.** A cloud session (claude.ai/code) works on its own branch; when the work is finished and its tests pass (rule 10), it merges the branch into `main` and pushes `main`, so the Lab runs it from there: the Lab pulls `main` within minutes and its workers restart on new code by themselves; `results/LAB.md` shows which commit each Lab worker runs ([GITHUB.md §5](docs/GITHUB.md#5-cloud-sessions-and-the-lab): how a cloud session and the Lab talk). Local tasks say "on `main`", never a cloud branch. A cloud session checks the running Lab with an ops file (Who works here), not by asking for a PC task: `results/ops/<id>.md` is its answer, HEALTH.md its view of the VPS.

**Any agent may push to `main` itself** (owner, 2026-10-09; the Manager's and the Inventor's routines always do): a session with the owner or a cloud session pushes its own finished work once it works: its tests pass (rule 10; `tradelab validate` for strategy files; the draft check for a new draft), the push is a fast-forward of the newest `main` (Start of every session, 0). Never push untested code, never force-push, and never commit the Lab's or another agent's uncommitted files. Partner messages stay under task D.
10. **Tests: only what your change can reach, in parallel; the full suite only when it's really needed** (owner, 2026-10-09: testing time is waste, quality is not). The full suite takes minutes of CPU, so:
    - **Run `python scripts/test_changed.py`** before each commit. It reads what differs from `origin/main` (committed, uncommitted, untracked), follows the real imports from each changed module to the test files that use it (itself and the modules that import it), and runs only those, with `pytest-xdist` (`-n auto`). A strategy change adds `tradelab validate`; docs, TODO.md, IDEAS.md, `results/`, `research/`, `knowledge/` need no tests. `--list` shows what it picked and why; `--fast` skips the slow tests (`tests/slow_tests.txt`) for a quick loop while you work (never the check before a commit); `--full` runs everything in parallel (about 3½ min, `--full --fast` about 70 s); `-- <pytest args>` passes through (`-- -k name`).
    - **One test file by hand:** `python -m pytest -q tests/unit/test_<area>.py` (no `-n` for one file). Group by module: an evolver change runs the evolver / climb tests, never the dashboard's; if nothing you changed reaches a test, run none.
    - **The full suite** (`python scripts/test_changed.py --full`, never serial `pytest -q`) only: once before merging a change to shared or foundation code (engine, backtest, execution, broker, evidence, sync, cli); when a targeted run fails in a way that may reach other parts; or when a task asks. The selector picks a foundation change's tests by itself, so it may say "the FULL suite" (pyproject, conftest). CI runs the full suite on every push anyway.
    - **Use the selector, or a targeted group, always; never serial `pytest -q` for a whole repo.** If `scripts/test_changed.py` can run (it nearly always can), use it. Otherwise name the test files of the module you changed. Full runs follow the rule above.
    - **Write new tests as small, focused groups, not slow blobs** (owner, 2026-10-10): one test file per module or topic (`tests/unit/test_<module>.py`, named after the module it tests so the selector and `grep -rl` find it); one behaviour per test; a test file that already mixes areas is split when you touch it. Build the smallest data that shows the behaviour (a few bars or months, not years; one symbol, one timeframe), share expensive setup through a fixture, never `sleep` (use a fake clock). Don't pile a new slow end-to-end scenario into an existing file: give it its own test, and list it in `tests/slow_tests.txt` if it takes 5 s or more. A fast, narrow test is the one that keeps getting run.
    - **A new test that takes 5 s or more** goes into `tests/slow_tests.txt` (`path::test_name`; find them with `--durations=30`). New code: add its test file; the selector finds it by its imports. Tests must not share fixed ports, temp paths or `data/` (they run side by side): use `tmp_path`.
    - Two known failures on the owner's checkout (2026-10-09: `test_schema[xauusd_fvg_h1_trend]`, `test_timeframes[xauusd_h4_breakout_ema]`) come from the data files, not from code; fix the file or say they were already failing.
11. **Knowledge is testable** ([knowledge/README.md](knowledge/README.md)): every rule in `knowledge/` names the formation or strategy that tests it (or "test being built", with a PLAN.md item). `knowledge/compendium.md`'s Proven holds only what our own tests proved after costs; what failed is one line in `knowledge/failed.md`. `tradelab knowledge check` shows what must move.
12. **Journal entries name their author and model.** Every entry in `research/journal/<date>.md` (and every run note or review) starts with who wrote it and the model it ran on, in brackets: `Keeper (Haiku 5.5)`, `Inventor (Opus 5.5)`, `Owner session (<model>)`. Name the model you are actually running on, not the one a routine is configured with (control/agents.yaml). The `by:` line of research/review.md and the author in PLAN.md → Last runs follow the same rule. An entry without its author and model is not accepted.
13. **Subagents on Haiku 5.5 for simple work** (owner, 2026-10-09; to save tokens): when a session hands work to a subagent (the Agent tool), a simple, well-specified step (a search, a file or log read, a run and its report, a summary of numbers) goes to a Haiku 5.5 subagent (`model: haiku`). Design, judgement, code changes and anything the owner reads stay on the session's own model. Give the subagent the exact question and the form of its answer, and check the answer before you use it.
