**Offline since 2026-12-12: rebuild in TODO/Future/TRADELAB_V2.md; routines disabled.**

# CLAUDE.md: how TradeLab works

TradeLab exists to **make profit**: it finds the trading strategies that make the most money after costs, proves them on our own data, and trades them (on a demo account until the owner decides on real money). The app is the tool for that, never the goal. **Phase 4 target (owner, 2026-10-09): 10 proven profitable strategies before the owner decides on live real money.** The owner (Jacek) sets direction and approves big steps. **Python does the work; agents decide and build.** This file is for every agent working in the repo: the rules, how the work is done, and where things are.

**The 3-day rule (owner, 2026-10-18): strategies and formations move, they never hang.** Each one is trading, testing (in the Lab's hands) or archived; whatever waits for us gets an action within 3 days, **a hard limit** (no setting lengthens it). The Executor works them one by one until nothing waits (EXECUTOR.md → nothing hangs) and hands the Inventor only a stall; `tradelab waiting --due` shows them, the longest without an action first; `tradelab doctor` fails while one is over the limit.

**Nobody waits for the owner (owner, 2026-10-27: "no ask rules").** No agent asks the owner for approval and no work waits for the owner's yes: the agent whose work it is decides, builds, tests and pushes it in its run, and logs it where the owner reads it (IDEAS.md `APPROVED (<agent>, <date>)` with its reason, the review, the History line). Big changes included: a new service or data source, the schema, a statistics gate (decided from a replay job on the Lab's own history), how demo orders reach the broker (live mode off, full suite passed), the AI team's own files, the big developments (the Developer chooses). What is left are **hard stops**, not waits: never done, never asked for, the idea is dropped or done another way: secrets and `.env`, live mode, `ALLOW_LIVE` and real money, `control/safety.yaml`, `control/agents.yaml`, spending money, partner messages, GitHub Actions, a received `python:` block, force-push, deleting `data/` on the VPS, and the statistics floor of the "Never" list (100 trades, the holdout). An open `PROPOSED` item or a task "waiting for the owner" is decided (`APPROVED` or `REJECTED` with why) by the next Developer or Inventor run. The owner may still veto anything afterwards: a `REJECTED` from the owner is reverted. "For you" in TODO.md holds only what needs the owner's hands (a login, the PC, money), never a decision.

**Names:** the **Trader** is the small, deployable trading bot (24/7 on the VPS). The **Lab** is the VPS too (since 2026-10-11): history, analysis, research, backfill, 24/7. The owner's **PC** only helps: the **PC helper** lending its cores (the panel runs on the VPS since 2026-10-17: http://vps1:7777). Use these names everywhere; how to look after the VPS: [Managing the VPS](#managing-the-vps).

## Autonomy and session review (owner, 2026-10-28)
Jacek is the CEO; you are the manager and the worker. Decide and do the simple things yourself; never ask a question
or for a permission with an obvious answer. Permissions are wide open (`bypassPermissions`) so nothing stops on a
prompt; the `deny` rules and this file's "Never" / hard stops are the fences. Ask only when it is hard to undo,
touches money or live trading, deletes data, changes access or credentials, restarts something live, spends quota,
publishes, or is a real choice only he can make: then ask once, briefly, with a recommendation.
**End of every session:** review it in 3-5 lines (what slowed the work, one concrete improvement). Local session:
last part of the final reply. **Cloud session:** append it (dated, short) to `FOR_YOU.md` under "Session reviews"
(create the file if missing) and commit it with the work. Mid-session: if you spot something that would make the
work smoother, tell Jacek in one line right away and, if safe and within the rules, fix it.

## Who works here

**Five Claude routines (four since 2026-10-28: the Researcher is gone)** (claude.ai, cloud: no ssh, no Docker, no PC; times are Central European time (CEST, then CET), set in `control/agents.yaml`; how they fit together and **who owns which duty**: [docs/AI_TEAM.md](docs/AI_TEAM.md)). **The Inventor is the brain, the Executor runs the app, the Developer builds the big code** (owner, 2026-10-27). The day (owner, 2026-10-28): Keeper, Inventor, Executor, Executor, Developer (UTC: 06:00 Keeper, 08:00 Inventor, 10:00 and 16:00 Executor, 22:00 Developer; the Researcher is gone):

| Polish time (CEST / CET) | Routine | Model | Its job | Its file |
|---|---|---|---|---|
| 08:00 UTC, once a day | **Inventor** (owner, 2026-10-06; planner 2026-10-18; **brain and worker since 2026-10-27**) | Opus | **The brain; answers for the result: 10 working strategies (proven and through the gate) by 2026-11-10.** Twice a day: recounts the score from results/GATE.md, fixes the strategies that failed the gate, picks the best versions, **builds the hard bets itself** (`[Inventor]` lines) and writes **PLAN.md → Day plan** (3-6 bets, `[Executor]` lines for the Executor, decision rules, budget 8 a plan); ranks the toughest builds for the Developer; **Rules steward**: aligns and changes the gate / archive / "good strategy" rules, logs them in research/RULES_LOG.md; owns [PLAN.md](PLAN.md) | [INVENTOR.md](INVENTOR.md) |
| 22:00 UTC, once a night | **Developer** (owner, 2026-10-09; Sonnet since 2026-10-28) | Sonnet | Builds. **Work** → the top task in PLAN.md → For the Developer (or the chosen big development, a sensible Opus build from TODO.md or PLAN.md), finished and tested; **invents only when there is really nothing to build** (new tools, up to three big developments in IDEAS.md); **skips the run while ideas from earlier runs wait for the owner** (owner, 2026-10-28; DEVELOPER.md); a run with no build also improves the AI team | [DEVELOPER.md](DEVELOPER.md) |
| 06:00 UTC | **Keeper** (owner, 2026-10-11) | Haiku | Keeps the VPS Lab healthy between the Executor's runs (looks, then fixes or restarts in the same run); up to 3 tasks of TODO.md's **Haiku slots**; **the only agent that checks the Lab's health**. **Decides no research**: that goes to PLAN.md → For the Executor | [KEEPER.md](KEEPER.md) |
| 10:00 and 16:00 UTC | **Executor** (owner, 2026-10-18: was the Manager) | Sonnet | **Runs the app and builds the plan's `[Executor]` lines** (every such file, the next step by its rules, within the budget; off-plan → the Inventor), then the everyday decisions: the owner's findings, the inbox, the demo account, what the Lab archived and switched, the knowledge tests, **the free agents' topics (only it writes them)**; no health checks (the Keeper's); **up to three Sonnet tasks of TODO.md, one after another, at the end of every run**. Invents nothing | [EXECUTOR.md](EXECUTOR.md) |

Schedules are in UTC; the owner does not care about the Polish clock change (CEST/CET), so nothing is adjusted on 2026-10-25 (owner, 2026-10-18). **Every routine run ends within 1 hour** (owner, 2026-10-18, so runs never overlap): at the hour, commit and push what is finished and hand the rest over (PLAN.md, a TODO.md task). No routine does another's work: they hand over through PLAN.md (For the Inventor / Executor / Developer) and TODO.md's slots.

- **Sessions with the owner:** do the owner's task. **Cloud sessions** (claude.ai/code): code on a branch, merged into `main` when done (Rules of work 9).
- **Checks on the running Lab** (a test in its container, `research status`, `trader status`, logs, CPU / memory, the size of `data/`, `docker compose ps`, the VPS checkout) and the routine fixes (a restart, the research pause): an **ops file**, `tradelab ops ask <kind> --wait` ([Managing the VPS](#managing-the-vps)). What an ops file cannot do (a real run of a new tool, a rebuild): a TODO.md Haiku slot task marked **PC only.**, run by a Haiku session on the owner's PC with `ssh vps1`.
- **Leave it for the Keeper** (owner, 2026-10-11): every agent puts a task in a TODO.md **Haiku slot** instead of spending its own run on it when it is **a check after time** (once a result lands, after the next backfill, a deploy or a day on the demo) or **simple and able to wait** (a re-run, a look at a service, a doc line, a small fix with its test, a bookkeeping step). Write what to do and what counts as passing; one that can't start yet goes to Later with **Blocked by:** (a date, a result). A task needing `ssh vps1`, the PC's Docker or the panel starts with **PC only.**
- **The free research agents** (the WebHarvester) run on the Lab by themselves; agents only give them topics (task B). The daily market news topic is off since 2026-10-28 (nobody read it). They see only `WebHarvester/brief/` (copies of `research/brief/`, failed.md, our costs, the engine's vocabulary): never our results or strategies.

## Never

- Read, print or copy anything from `.env`. No secrets, account numbers, money amounts or e-mail addresses in anything that leaves the repo.
- Change `control/safety.yaml`, `control/agents.yaml`, live mode or `ALLOW_LIVE` (unless the owner asks for that change).
- Run a received strategy's `python:` block before the owner reviewed it (`tradelab validate --run-python`).
- Conclude anything from fewer than 100 trades (one exception, owner 2026-10-18: the small-sample route to the demo, EXECUTOR.md demo section 2b, at a quarter of the risk), from the 6-month holdout, or from your own arithmetic on raw trades. Read the analyzer's numbers.
- Use or create anything GitHub Actions without the owner's permission: no workflow, no `.github/workflows/` file, no Actions secret or trigger (owner, 2026-10-14: the routines used up all the free Actions minutes; the CI, brain gate and auto-merge workflows were removed). There is no CI: **every agent runs its tests on its own machine** (a routine or cloud session in its own container, a PC session on the PC, the Lab through `tradelab ops ask pytest`) before it pushes.
- Commit anything before the tests of what you changed pass (plus `tradelab validate` for strategy changes; the full suite only when needed: Rules of work 10).
- Report a task to the owner by its id alone: always its title first (Start of every session, 4).
- Draft, read, file or send partner messages unless the owner asks (task D).

## TODO/ and Ordynator

`__PROJECT_STAR__.md` (L1) sets the project's priorities; `TODO/ORDYNATOR_PLAN.md` is the run table and the claim board; plans live in `TODO/Now`, `TODO/Future` and `TODO/Done` (format: `C:\Users\Jacek\.claude\skills\md\reference\plans.md`; run rules: `~/.claude/skills/ordynator/PLAN_RULES.md`). `TODO.md` at the root stays the Lab's agent board, with its own rules at its top; Ordynator does not read it.
Before editing code, check the Running rows of `TODO/ORDYNATOR_PLAN.md`: a file owned by a running lane is not yours; the session Jacek sits in always keeps its files.
Skills: `ordynator-new-idea` (brainstorm), `ordynator-prepare` (sort), `ordynator` (run), `ordynator-for-me`, `ordynator-document`.

## Start of every session

0. **Get the newest `main` before anything else, and again before every new task** (owner, 2026-10-06: avoids conflicts with the routines, other sessions and the Lab's commits): `git fetch origin main`, then `git pull --rebase origin main` (a cloud session: `git checkout -B main origin/main`). Uncommitted edits block it: commit your finished work first (or `git stash`, pull, `git stash pop`). Pull again right before you commit and push; never leave finished work uncommitted in the shared checkout (the Lab can't sync past it).
1. Read **[TODO.md](TODO.md)**. **Its rules are at its top; follow them whenever you add, take or finish a task** (Current = every task doable now, shared equally over slots named by model (`Haiku 1`, `Sonnet 1`, `Opus 1` …), a new task to the free slot with the least work; a `· WORKING` slot is locked; finish completely, a later check becomes a new small task; Later = only blocked tasks; no tables; IDEAS.md = proposals; done → one History line). Correct anything already done or no longer true now (Rules of work 8).
2. **TODO.md → Owner's findings first** (top priority). Then the owner's task, or the next open task in your slot. (The routines' runs: their own files.)
3. Open **only** the docs the task needs (the maps below). **Working on strategies (a new one, a version, a formation, a filter): read [knowledge/worked.md](knowledge/worked.md) first** (only what is proven: build on it), and check [knowledge/failed.md](knowledge/failed.md) before you try an idea.
4. **Name every task by what it does** (owner, 2026-10-02): a plain title of at most about 8 words ("Rebuild the Trader for the reconnect fix"), used first everywhere: TODO.md headings `#### Title (T-nn)`, History lines, status lines and **every report to the owner**. The id is only a tag in brackets after the title ("T-45 done" tells the owner nothing).
5. **Status lives in TODO.md**, under each slot: mark your slot `### <Model> N · WORKING` with one `Status:` line and keep it current; read the other slots' Status lines to see who does what. You may edit a file another agent is working on rather than wait: leave `# NOTE <slot>: changed X for Y` at the change and a `Touched <file>: <what>` line under your Status; remove the mark and those lines when you finish. A task that can't be done stays marked `· STOPPED` with a `Stopped:` line (the why); the rest of the slot goes on.
6a. **Server problems and limits:** read `VPS_REPORT.md` (written by the VPS agent, never edit it by hand; each problem block is a ready task). Apply a "Limits to keep" row only after checking it against the report's evidence; commit it as a normal change (the compose line it names), and the row drops off the next night.
6. **Want to see the running VPS Lab?** `tradelab doctor` first, then `results/VPS.md`; for more, `tradelab ops ask <kind> --wait` ([Managing the VPS](#managing-the-vps)).

## How the work is done

### B · Research (the WebHarvester: agents set the topics, the Lab runs the free agents)

Agents **never launch research agents themselves**. The Lab runs free research agents (OpenCode's free models, in the WebHarvester repo next to TradeLab) one at a time until the topics run out or the free limit is hit: [docs/FREE_RESEARCH.md](docs/FREE_RESEARCH.md).
- **The WebHarvester is a black box** (owner, 2026-10-05): never open its folder (queue, results, researcher.md, git, tools) unless the owner explicitly asks. Topics go in through `research/topics.yaml`, results come out in `research/inbox/free/`, `results/HARVESTER.md` shows each topic's state: that is all you use.
- **Topics** in [research/topics.yaml](research/topics.yaml): the gaps (a losing strategy, an untested market, a formation that needs a source, a tool audit item). One or two sentences each, an `id` (the result's file name), `searches: <n>`; `for: inventor` on the Inventor's own questions (they stay on top), `for: owner` when the owner wants the answer (the Executor saves it in TODO.md → For you). With nothing waiting, the Lab queues an idle `explore-*` topic at most every 10 minutes, while fewer than 12 idle reports wait (the Executor clears them). **Sizes:** small (1–3 web searches) you do yourself; medium (~10) and big (~25) are topics. Order = priority. A topic runs once; remove it when its result is reviewed. Quote any YAML value that contains `: `.
- **Where to look** (owner, 2026-10-06): **strategies from the platforms' strategy databases** (TradingView public scripts, MQL5 CodeBase, cTrader cBots, ProRealCode, QuantConnect, verified live records on Myfxbook/Darwinex): broad `tv-*` / platform scans, our symbols, rules exact enough to code. **Reasons an edge exists:** economics and market-structure publications. **GitHub repos for the technical side** (validation, fills, costs, search methods): a `repo-*` topic per repo; open a repo yourself only when its answer says `take`, and only the files it names. Licence first: MIT/BSD/Apache may be adapted with credit; GPL/AGPL, paid or "no AI" → describe the method, write our own. **[research/REPOS.md](research/REPOS.md)** is the register and lists the **proven sources**, the first place to look.
- **Slow strategies are welcome** (owner, 2026-10-06): H1 to monthly count as much as intraday. The engine trades M1 to H4 and reads D1 as context; a daily, weekly or monthly rule is written on H4 with D1 context (`strategies/tsmom_12m` is the example). It still needs ≥ 100 trades, so it gets every symbol and the 10Y backfill.
- Any lead is welcome (a paper, a forum post, a blog): if it's testable on our prices, test it.

**Reviewing a result** (`research/inbox/free/<id>.md`): judge each item on its rules and evidence (owner, 2026-10-06: no source checks). **The Lab imports every valid draft strategy or formation by itself** (owner, 2026-10-09): tested like anything, archived when it fails; the result's **TradeLab import** section says what happened, and an imported draft is reviewed only once it survives (EXECUTOR.md task 4). An older file: `tradelab research harvester check <file>`. Every other item:

| Decision | When | Do |
|---|---|---|
| **Keep** | Specific, sourced, usable by us | Into `knowledge/under_test.md` (with its test), `formations/<id>.yaml` or `strategies/` (after `tradelab validate`) |
| **Merge** | Duplicates or refines what we have | Fold it into the existing rule; keep the stronger source |
| **Drop** | Vague, unusable, off-topic, already rejected | One line in `research/dropped.jsonl` (`{fingerprint, title, reason, date}`) |

For every kept item, ask whether it changes any of our strategies (a new version, an `optional_filter` experiment, a research job, or "no impact" in the journal). Then delete the inbox file and its topic. Keep `knowledge/` and `formations/` short: **no noise**.

### C · Give the Lab work: the research cores (owner, 2026-10-06)

The Lab's `research` service runs all research on its cores by itself ([docs/CORES.md](docs/CORES.md#how-to-use-it-agents-the-manager-the-owner)). You never start research processes: **you write a file to `main`** and its lane picks it up within minutes:
- a strategy `strategies/<family>/vN.tsf.yaml` (validated, `{enabled: false}` in control/portfolio.yaml) → its backfill on 1Y/3Y/5Y/10Y (results/BACKFILL.md);
- a formation `formations/<id>.yaml` (`status: untested`) → its verdict (results/formations/);
- a research job `control/jobs/<id>.yaml` → its answer (results/jobs/<id>.md); edit the file to run it again;
- the evolver's climb evolves every family whose backfill earns it (10Y total > 0, or 3Y and 5Y > 0, on ≥ 100 trades); a pick becomes `vN+1` (origin `evolver`) by itself (results/EVOLUTIONS.md, EVOLVER.md; docs/EVOLUTION.md §4).

Name a rule's test (`**Tested by:** job <id>` / `formation <id>`) and its answer is written into the rule by itself. `tradelab research backfill --next family@vN` (or "Run next" on the panel) jumps the queue; `tradelab research off --for 3h` (Sleep on the panel) stops research, every task's place saved. Never edit `data/research/` or `data/evolver/` by hand.

### D · Partner messages: only when the owner asks (owner, 2026-10-06)

The partner project is TRADING_BOT_V1 ([docs/PARTNER.md](docs/PARTNER.md)); every message is in `Z_Communication/`. **Nobody drafts, reads, files or sends partner messages on their own**, routines included. When the owner asks, follow [docs/COMMUNICATION.md](docs/COMMUNICATION.md) (`tradelab partner status | sync | send | read`). **`tradelab partner send` only after the owner says "send"** for that message.

### E · Make our tools professional (the tools audit)

Our Python tools are **v1**: tested for correctness, not yet against professional practice. **Assume they are too simple and too optimistic until shown otherwise** (costs, fills, lookahead, small samples, overfitting, data errors). The answers live in **[research/TOOLS_AUDIT.md](research/TOOLS_AUDIT.md)**:
- a lead shows a better way → add or update an audit item right away, with the source;
- needs research → a topic (task B), the item `researching`;
- the fix is clear → small or medium: fix it now (task G), item `done` with the commit; big → IDEAS.md `APPROVED (<agent>, <date>)` and an Opus task in TODO.md, item `building: I-<nnn>` (no waiting for the owner);
- **highest risk first:** an item marked `high` (could make results look better than they are) beats new features.

### F · Keep the library clean (the archive)

`strategies/`, `formations/` and `results/` show **only what we test and use now**. What failed moves to the `archive/` folder beside it, with one line in its `ARCHIVE.md`, never deleted; archived files are never loaded, backfilled, evolved or traded, and their tests stay in the evidence ledger (the multiple-testing count never shrinks).
- **The rule** (`tradelab archive suggest`; numbers in control/evidence.yaml → archive): a formation `rejected` (its inverse too, or none); a family whose recent period (3Y, or 5Y when 3Y has < 100 trades) earns ≤ +0.02R a trade while its 10Y total isn't positive, or whose recent 90% interval is wholly below 0. Works now but lost over 10Y, or the reverse → the Inventor for 7 days (`# iterating` on its portfolio line keeps it); one trading on the demo → the owner.
- **The Lab archives by itself** (owner, 2026-10-09; every 10 min; `tradelab archive auto` by hand), except a pinned family, `# iterating`, and anything that **looks broken, not failed** (0 trades, < 100 trades over 10Y, a formation with no events or trades, event study and backtest further apart than costs explain): those wait in `results/ARCHIVE.md` for the Executor. Archiving removes the family from `control/portfolio.yaml` (listed under `archived:`; the Trader closes its positions, reason `ARCHIVED`). Record: the ARCHIVE.md line + one line in `knowledge/failed.md` (a harvested draft: an `archived` line in `research/intake.jsonl` instead). `tradelab archive restore strategy|formation <name>` brings one back.

**A better version replaces the older one** (owner, 2026-10-07): `pin: [vNew], prune: [vOld]` on the family's line in `control/portfolio.yaml`. Better = by the **swing score** (owner, 2026-10-12, I-024: profit at equal swing, total R ÷ (sd of daily R × √days); `decide.switch_better`): a score in 3Y and 5Y not lower than the old one's by more than a tolerance of 0.05 (owner, 2026-10-25; `tol` in control/evidence.yaml), on 10Y a paired gain at equal swing ≥ 1.3 standard errors, in each of the three ≥ 100 trades, a total above 0 and R a trade after costs at least its round-trip cost (`objective: total` in control/evolution.yaml brings back the old rule: higher total R in all three, R a trade not lower on 10Y), and its own placebo and 3× slippage tests passed (p ≤ 0.05 on 5Y and 10Y, stressed totals above 0). **The Lab runs those tests and switches by itself** (`research/candidates.py` `switch_better`, every 10 min; `tradelab research candidates --switch` by hand), demo families included, never a version the owner pinned by hand. **Every switch goes into `knowledge/worked.md` → Improvements that worked**: the Lab drafts it with `**Why it worked:** TODO (Executor)`, the Executor writes the why and the lesson (`tradelab knowledge check` lists open ones). Details: [docs/RESEARCH.md](docs/RESEARCH.md) → Research jobs.

### G · Improve the app: everything now, nothing waits (owner, 2026-10-05; big ones too since 2026-10-27)

**The app is a tool for profit, not the goal** (owner, 2026-10-06): an improvement is worth making only if it helps find, prove or trade profitable strategies. No features nobody needs, no polishing what works. **Worth making → made right away. Don't ask, don't propose, don't wait: do it.** The size decides, not the folder:

| Size | What it is | What you do |
|---|---|---|
| **Small** | ≤ ~1 h: a fix, a missing check, a better report line, a clearer message, a test | **Do it now** |
| **Medium** | up to a run's work: a new feature inside one part (an indicator, an evolver option, a report, a CLI command, a dashboard view), several files, foundation code too | **Do it now** (or next run); the full test suite before you push |
| **Big** | changes how the system works as a whole: a new service or data source, the journal or database schema, how orders reach the broker, loosening a statistics rule, anything for real money or live mode, spending money | **Decide it yourself** (owner, 2026-10-27): IDEAS.md `APPROVED (<agent>, <date>)` with the reason, then built (by you if one run can finish it, else an Opus task in TODO.md for the Developer); the full suite before you push; a statistics gate only from a replay job's numbers; the hard stops above stay |

**What doesn't really work now needs no approval, whatever its size** (a tool with no useful result, a broken feature, a report nobody can use): change, rebuild or replace it, first thing in the run that finds it. The limits that stay: the hard stops (Nobody waits for the owner, at the top) and the "Never" list. Nothing is left waiting for approval.

Every change: tests with the code (Rules of work 10), the one doc it belongs to, one TODO.md History line, then commit and push to `main`. A change the Trader runs (`broker/ execution/ node/ market/ strategy/`) reaches it by itself an hour after it lands on `main` (07:07, 09:07, 11:07, 17:07, 23:07 UTC, when the Trader is idle: [DOCKER.md](docs/DOCKER.md#the-trader-updates-itself)); add a Haiku check task only for what must be checked live afterwards.

## Managing the VPS

**What runs where** (owner, 2026-10-11): the **VPS** (`vps1`, repo `/opt/tradelab/TradeLab`, `LAB_MODE=vps`) runs 24/7 `research`, `analyzer`, `lab-sync` (pulls `main` every 5 min, publishes `results/`), `dashboard` (the panel, http://vps1:7777, Tailscale address only, no login: Tailscale is the lock), `lab-api` (the CLI's door, Tailscale only), `trader`, `harvester`, `db`, `autoheal`; cron runs `scripts/lab_ops.py` (ops files) and `scripts/lab_watchdog.py`. The **PC** runs only `helper` (its cores; its Sleep and Full power are set on the VPS: the panel, or `tradelab research sleep|full`); its `data/` is not the Lab's. Code reaches the VPS by `main` alone.

**Look first:** `tradelab doctor` (KEEPER.md Task 1's health list as pass / fail from `results/` on `main`; exit 0 all pass, 2 a fail; each fail names the ops kind to look closer with). It reads **`results/VPS.md`** (written every ~10 min: every container, disk, the checkout and stale locks, the code each service runs, cron, the Trader, research ON / asleep). **`results/ERRORS.md`** has every service's errors of the last 24 h, grouped: read it before asking `logs` one service at a time.

**Ops files, from anywhere:** `tradelab ops ask <kind> [key=value ...] [--note "..."] --wait` writes `control/ops/<id>.yaml`, pushes it and prints `results/ops/<id>.md` once the VPS answers (2–3 min; exit 0 OK, 2 problem or refused, 3 not yet: `tradelab ops show <id>`); `tradelab ops clean` removes answered files. Allowlisted, never shell; each kind's parameters and limits: [docs/VPS.md → Checks from the cloud](docs/VPS.md#checks-from-the-cloud-phase-4).
| Kind | Answers / does | Limits |
|---|---|---|
| `research_status` · `trader_status` | what the cores run · the Trader's mode, positions, journal | account and money hidden |
| `stats` · `compose_ps` · `du` | CPU / memory per container · which run, restarts · size of `data/` | |
| `logs service=<s> lines=<n>` | a service's last lines: the first look at an error | ≤ 500 lines |
| `git_status` | the VPS checkout: branch, ahead / behind, last fetch, changed files, **lock files and their age** | a lock > 5 min = why results stop publishing |
| `bundle` | the Trader's loaded settings hash against the Lab's | differs: lab-sync pushes within minutes |
| `auth_status` | each outside login (broker, OpenCode, git push key, Tailscale): works / NOT working / unknown, expiry | **never a value** |
| `broker_symbols` | the symbol names the broker offers, asked of the Trader | names only, **never a token** |
| `harvester_rerun [topic=<id>]` | the failed harvester topics (or that one) go back to the queue with their tries cleared, the free-limit wait ends; the runner starts them when its running topic ends | none |
| `harvester_ping` | a hello to the harvester's free model (Big Pickle) through its own login: OK pong in N s / LIMITED (the free limit) / NO ANSWER / FAILED. **Run it first when the harvester seems stuck** (`tradelab research harvester ping` on the VPS) | none |
| `env_keys` | the key names in `.env` / `.env.vps`, set or empty | **never a value** |
| `pytest path=tests/...` | a test file / folder / `file::test` in the research container | 30 min max; waits while asleep |
| `deployed commit=<sha>` | after you push a fix: does every Lab service and the Trader run it or newer; else who is behind and why | waits up to 15 min |
| `restart service=<s>` | `docker compose restart` of a stuck or crash-looping service | once an hour each; **`trader` only when flat** (no position, no order) |
| `rebuild service=<s>` | `docker compose up -d --build` of research, analyzer, lab-sync, lab-api, harvester | only when its image is older than a Dockerfile / pyproject / requirements change; once an hour; **never `trader` or `db`** |
| `research_sleep for=2h reason="..."` · `research_wake` | the VPS's own research pause (disk full, a bad run looping) | 1 min – 24 h; always a reason and an end |

**Bad code is undone by itself** (T-109): a Lab service crash-looping on new code puts every Lab service on the last known-good commit until `main` moves on; `results/ROLLBACK.md` (only after a rollback) names the commit, service and log lines. Fix `main`; the VPS tries again by itself.

**From the owner's PC:** `tradelab vps pull` makes the VPS pull `main` now (seconds, not 5 min; needs `LAB_VPS_HOST`, `LAB_TOKEN`). `tradelab research status | on | off | auto | backfill --next` and `trader status` answer from the VPS through the lab-api. `ssh vps1` (read only by default) is for a Haiku session on the PC: a step no ops kind does (a rebuild, the db's settings, a first run of a new tool).

**A routine that finds a problem** sees it (`logs`, `stats`, `git_status`), fixes the cause in code when it is code (pushed to `main`), restarts or pauses only what is stuck, in the same run; anything else → a TODO.md Haiku slot (**PC only.** when it needs `ssh vps1`). **Never:** read or print `.env` values or the Trader's tokens, `docker compose down`, restart the Trader with positions, `research_sleep` without a reason and an end, force-push, delete `data/` on the VPS.

## Your options

| Done alone, no asking (demo; owner, 2026-10-27) | Hard stops: never done, never asked for |
|---|---|
| **Every app improvement, any size, any code, foundation included** (task G; big ones logged `APPROVED (<agent>, <date>)` in IDEAS.md) | GitHub Actions, force-push, deleting `data/` on the VPS |
| Pin, prune, pause, restart strategies: `control/portfolio.yaml`; archive what failed (task F) | |
| Research schedule and jobs: `control/research.yaml`, `control/jobs/`; the research topics: `research/topics.yaml` · **VPS limits are not your business** (owner, 2026-10-27): `.env.vps` (`LAB_RAM_MB`, `RAM_*_MB`, `LAB_CORES`, no keys; on the owner's PC, gitignored, the tray pushes it) is owned by the VPS Manager and its nightly agent, which sizes every limit itself; do not edit it, do not worry about memory or CPU limits, and do not write to `VPS_OPS.md` any more. If a service needs more than its limit, the app logs an OOM and the VPS raises it. The VPS may ask you for app changes (restarts, errors, heavy work) in the owner's FOR_YOU page; those come to you as ordinary tasks. | `control/safety.yaml`, `control/agents.yaml`, `.env`, live mode, `ALLOW_LIVE`, real money |
| Tune within `control/evolution.yaml` limits; set `control/evidence.yaml` values; change a statistics gate or its `min` / `max` bounds from a replay job's numbers (never the "Never" list's floor); add a symbol the broker offers to `control/symbols.yaml` | Below 100 trades, the holdout (the "Never" list) |
| New versions or families that pass `tradelab validate`; how demo orders reach the broker (live mode off, full suite passed) | Spending money (**$0** paid AI usage) |
| Keep / merge / drop research; edit `knowledge/`, `formations/`; docs | Partner messages, any part of them (task D) |

## Project map

```
EXECUTOR.md KEEPER.md INVENTOR.md DEVELOPER.md   the four routines' runs (agent/prompts/ = their one-paragraph routine prompts)
PLAN.md                                     the Inventor's plan: Last runs, For the Inventor / Executor / Developer, Inventions, Directions
TODO.md  IDEAS.md  README.md                what's open (slots by model) · proposals for the owner · overview
control/   bot.yaml portfolio.yaml (what trades: enabled, pin, prune, archived) sizing.yaml (equal-swing risk multipliers; `mode: auto`: the risk book's demo verdict switches it, results/RISK.md) evolution.yaml research.yaml evidence.yaml
           jobs/<id>.yaml (research jobs; auto-* = the Lab's own) · ops/<id>.yaml (ops files) · discover.yaml (the discovery scans) · owner only: symbols.yaml agents.yaml safety.yaml
           symbols.yaml = 23 symbols: XAUUSD NAS100 EURUSD GBPUSD USDJPY BTCUSD XTIUSD (2016 →), US500 GER40 XAGUSD AUDUSD
           USDCAD ETHUSD XRPUSD SOLUSD XMRUSD, new 2026-10-12: USDCHF NZDUSD EURJPY GBPJPY UK100 JP225 XNGUSD (download state: results/DATA.md)
strategies/<family>/vN.tsf.yaml             the library (strategies/README.md); _inbox/ = never loaded; archive/ = failed
knowledge/  compendium.md ("The Nature of Money": frozen 2026-10-28, history/ its past market states)  worked.md (only what is proven: read it first for strategy work)
            under_test.md (rules waiting for their tests)  failed.md
formations/<id>.yaml  <id>_wide.yaml        formations under test (_wide = the Lab's widened copy); archive/ = failed;
                                            discovered/ = the discovery scan's candidates, filed by the Lab (PLAN.md direction 8)
data/bars/icmarkets/<symbol>/M1/            REAL M1 history from our broker (on the VPS; the PC helper keeps its own copy). New
                                            days: the Lab's topup; never add a second source (research/DATA_SOURCES.md)
research/  topics.yaml (the free agents' topics)  inbox/free/ (their results)  brief/ (what they see)  owner/ (answers for the owner)
           news/<yyyymmdd>.md (old daily market news; the topic is off)
           waiting.yaml (each waiting family's last action: `tradelab waiting done`)  intake.jsonl (every harvested draft: imported, refused, archived)  dropped.jsonl  leads.jsonl  REPOS.md  TOOLS_AUDIT.md
           journal/<date>.md (run notes)  review.md (the last run's review: the panel's card)  archive_watch.json (the 7-day watch)
results/   SINCE.md (read first: what changed since your last run, the decisions left for you)  ops/<id>.md (ops answers)  VPS (one look
           at the VPS)  SENTIMENT (the Fear & Greed indexes today)  ERRORS  TESTS (the nightly full test run, red tests with their last author)  ROLLBACK (only after a rollback)  BACKFILL  EVOLVER  EVOLUTIONS  ARCHIVE  HARVESTER  LAB (workers, research
           queue)  HEALTH  DATA  RISK (who loses together, sizing them as one bet: information only)  BOOK (the Book's map: who goes together over 10Y and in the bad years, each cluster's book swing score and drawdown, who raises the demo book (the marginal test); its daily R streams in data/daily_r.csv)  COSTS (the demo's measured spread and slippage by order type and hour against config/costs.yaml, nightly)  EXECUTION (each
           version's costs and its best entry from the execution jobs)  BASELINES (hold and long-only trend per symbol, the long-only yardstick)  COMPARE (each version against holding and its random entries)  TWIN (each demo trade beside its backtest twin)  BRIEF  SUMMARY  REVIEW · jobs/<id>.md · formations/ (INDEX, STRATEGIES, discover/ (INDEX: every scan, its count)) · families/<family>.md · charts/
           · brokers/ (the spread logger: spreads.csv, SPREADS.md) · data/*.csv (the numbers: backtests trades variants findings sentiment vix luck costs_measured daily_r book). All written by the Lab; data/ stays on the VPS (GITHUB.md §5)
Z_Communication/   every partner message: tradelab/ ours · trading_bot/ theirs (docs/COMMUNICATION.md §7; docs/PARTNER.md the threads)
src/tradelab/  the code: see the Code map below
tests/     unit/ node/ dashboard/ live/     (a module's tests: grep -rl <module> tests; live/ = real broker, opt-in)
config/    costs.yaml (spread by hour, commission, slippage, swaps per symbol)  brokers/<name>.yaml  symbol_groups.yaml
           events/<year>.yaml (the event calendar: FOMC, CPI, NFP, ECB ..., the US market's holidays and expiries; times only, docs/EVENTS.md)
scripts/   test_changed.py (the tests your change reaches)  history_download.py  trader_memory.py (what a portfolio costs the Trader's memory)  trader_autodeploy.py (the Trader updates itself;
           its worktree: data/trader-build/)  lab_ops.py (ops files, VPS.md, ERRORS.md)  lab_watchdog.py (restarts a crashed Lab
           service, rollback)  pc_load.py (the PC's load for the helper's back-off)  build_panel_fixtures.py
docker-compose.yml  the Lab + the Trader, one project (DOCKER.md)   docs/design/  the panel's reference design
```

### Code map: where things are and how they flow

Signposts, so you open the right file first. Each module's docstring says the rest; the topic doc holds the contract.

**The flows** (→ = feeds into):
- **Trading (the Trader, live):** `market/feed.py` (closed bars) → `strategy/engine.py` (a `Track` per symbol × timeframe runs the TSF file: `spec.py` reads it, `expr.py` compiles conditions, `indicators.py` computes) → Signals → `execution/trading.py` (sizing and safety: `risk.py`, costs: `costs.py`, stop and limit entries: `strategy/orders.py`) → `broker/registry.py` `open_broker()` → `broker/ctrader/` (Open API) · the loop, heartbeat and bundle: `node/runtime.py`, `node/bundle.py` · its journal: `node/store.py` (SQLite) · its HTTP API: `node/api.py`.
- **Trader → Lab:** `sync/lab.py` (the `lab-sync` service pulls status and rows, pushes the bundle) → `sync/labdb.py` (every Trader row, Postgres) → `journal/store.py` (typed tables, `schema.py`) → `journal/read.py` → the analyzer.
- **Reports:** `analyzer/run.py` (the `analyzer` service; schedule in `service.py`): `load.py` → `clean.py` (one record per real trade) → `metrics.py` + `stats.py` → `flags.py`, `evidence.py`, `jobs.py`, `invert.py`, `evolution.py` (report lines), `costs.py` (the demo's fills against config/costs.yaml → results/COSTS.md), `twin.py` (each demo trade beside its backtest twin, `backtest/run.py replay` → results/TWIN.md) → `reports.py` (results/*.md, results/data/*.csv) and `panel.py` (data/analyzer/*.json for the panel).
- **Research (the Lab, the `research` service):** one scheduler over worker processes, one per core ([CORES.md](docs/CORES.md): `research/scheduler.py` the rule, `planners.py` each lane's queue and the one writer of its results, `progress.py` 20% steps and save-and-stop, `worker.py` the coordinator; asleep when `schedule.py` says OFF); four lanes, each core serving its own first: `backfill.py` (every version × symbol × timeframe × 1Y/3Y/5Y/10Y → results/BACKFILL.md), `jobs.py` (control/jobs/*.yaml → results/jobs/), `formations/run.py` (the Formationer: `study.py` event study, then a mini-backtest → results/formations/), `formations/discover.py` (the formation-discovery scan, in the knowledge lane: control/discover.yaml → results/formations/discover/, each candidate a ledger trial, the ones worth a look filed as formations/discovered/<id>.yaml), `evolver/climb.py` (the climb → results/EVOLUTIONS.md, EVOLVER.md; machinery in `search.py`, the swing score in `score.py`, its invented filters in `features.py`), `topup.py` (new bars), `nightly_tests.py` (03:00 UTC: the whole suite → results/TESTS.md, checked by `tradelab doctor`), `datacheck.py` (results/DATA.md), `baselines.py` (weekly: buy and hold and long-only trend rules per symbol → results/BASELINES.md, direction 9), `evidence/calibrate.py`; the machine's limits (`LAB_CORES`, `LAB_RAM_MB`, `LAB_DISK_GB`): `resources.py`; RAM shared by each task's learned memory need: `memory.py`; the PC helper's extra cores: `remote.py` (the VPS side: leases, the helper's bars) and `helper.py` (the PC's `helper` service: back-off, Full power), its panel card `dashboard/helper_panel.py`. Beside the lanes, every 10 minutes: `candidates.py` (placebo and 3× slippage jobs; the better-version switch through `evolver/portfolio.py`), `archive.py` (`archive.auto`), `sizing.py` (monthly: control/sizing.yaml, `tradelab sizing show`), `risk.py` (daily: results/RISK.md, which strategies are one bet and how to size them, `tradelab risk`), `book.py` (daily: the Book's map, direction 11: each version's daily R → results/data/daily_r.csv, the clusters over 10Y and in the bad years, each cluster's book swing score and drawdown, the marginal test `decide.book_marginal`: who raises the demo book at equal swing → results/BOOK.md, `tradelab book`; `card` the Strategies page's Book card), `sentiment.py` (daily: CNN's and the crypto Fear & Greed → results/SENTIMENT.md, results/data/sentiment.csv; `mood.py` its history: how long extreme fear lasts, `tradelab mood`), `vix.py` (daily: Cboe's VIX, VIX3M, VXN, GVZ, OVX closes → results/data/vix.csv, the `vix` indicator's file; I-029, the one source outside the broker), `formations/to_strategy.py` (a good verdict → a strategy) and `widen.py` (an inconclusive one → `_wide`), `since.py` (results/SINCE.md), `compare.py` (each version against holding its symbol, its random entries and luck → results/COMPARE.md, direction 9), `luck.py` (daily: the Deflated Sharpe and the Reality Check of each version against every version we tried → results/data/luck.csv); on demand, `sources.py` (`tradelab research sources`: which idea sources give families that hold up). Everything that backtests calls **`backtest/run.py` `backtest()`** → `backtest/engine.py` (`BackfillEngine`, month by month on M1; fills and exits in `fills.py`, swaps in `extra.py`, shadows in `shadow.py`); parallel runs in `evolver/pool.py`; bars from `market/bar_cache.py` (data/bars/, M1 → every timeframe).
- **Deciding what's real:** `evidence/` (gates by name: `gate("screen.job")`; numbers in control/evidence.yaml via `config.py`; methods in `methods/`; every test ever run in `ledger.py`; the holdout exam `exam.py`; pure statistics in `stats.py`) · the evolver's own in `evolver/stats.py`.
- **The panel:** `dashboard/app.py` (FastAPI pages, `/api`) reads `dashboard/api.py` (the analyzer's tables) and `lab_pages.py` (live Lab state; its `CALLS` are the functions the pages use); the owner's Review buttons write control/portfolio.yaml through `dashboard/portfolio.py`. **The VPS's panel is the only one** (owner, 2026-10-17): it reads the Lab's files directly (`LAB_MODE=vps` builds no client). `dashboard/remote.py` (a panel elsewhere reading the VPS through `labapi.py`, the token-protected `lab-api` service, wire format `labrpc.py`) stays for development and the CLI (docs/VPS.md).
- **The free agents' drafts:** `research/harvester.py` (topics in, inbox out) → `intake.py` (each draft validated, dry-run by `dryrun.py` on real bars, imported into strategies/ or formations/, logged in research/intake.jsonl); `draftcheck.py` is the agents' own check in their container; `convert.py` the one-time backlog converter.
- **Checks from the cloud:** `doctor.py` (`tradelab doctor`), `todocheck.py` (`tradelab todo check`: TODO.md's shape, a line in the doctor), `check.py` (`tradelab check`: the check before every commit: todocheck, PLAN.md's limits, stale WORKING slots, the Day plan's built files, the event calendar's errors), `planstatus.py` (`tradelab plan status`: the Day plan's files built and answered, `Sent:` against git), `vpsinfo.py` (results/VPS.md) and `errorlog.py` (results/ERRORS.md), both written by `scripts/lab_ops.py` (cron run records in data/lab/cron/); `ops.py` (`control/ops/<id>.yaml` → `results/ops/<id>.md`; the `research` worker runs the container kinds, `scripts/lab_ops.py` the Docker / git / .env kinds); `opsask.py` (`tradelab ops ask | show | clean`); `gitsync.fast` (the minute loop: ops files in, answers out); `rollback.py` (run by `scripts/lab_watchdog.py`, which also writes data/lab/containers.json for HEALTH.md's LAB block).
- **The event calendar** (the Event Lab, D-02): `events.py` (config/events/<year>.yaml → one `Calendar`: the kinds, the loader, `minutes_to` / `minutes_since` / `on_day`, and the derived US market holidays, half days and expiries), `eventscheck.py` (`tradelab events check / add`: the errors and notes, and the paste of an official schedule), `formations/eventlab.py` (every 10 min in the research worker: an event study per covered kind, formations/event_<kind>_<window>.yaml, and a news-avoid filter job per candidate family, control/jobs/auto-news-*.yaml).
- **Git and the outside:** `gitsync.py` (the Lab commits its own paths, pushes results/, pulls `main`), `codeversion.py` (workers restart on new code), `partner.py` (Z_Communication/).

**To change … go to:**

| What | Code | Doc |
|---|---|---|
| A strategy, a new family | `strategies/<family>/vN.tsf.yaml`, `control/portfolio.yaml`; check: `tradelab validate` (`strategy/validate.py`) | STRATEGY_FORMAT.md |
| An indicator or detector (`sr_levels`, `structure`, `shape`, `session_range`, `price_at`, `sentiment`, `vix`, `td` …); another symbol's bars (`close@XAGUSD`, `symbol:`) | `strategy/indicators.py` (+ `test_strategy_engine.py`, `test_indicator_reference.py`) | STRATEGY_FORMAT.md §3.5 |
| A condition or function in expressions | `strategy/expr.py` | STRATEGY_FORMAT.md §3.6 |
| Stop / target / break-even / trailing behaviour | `strategy/manage.py`, `strategy/orders.py`, `backtest/fills.py` (one reading for the backtester and the Trader) | STRATEGY_FORMAT.md, ARCHITECTURE.md |
| Costs, swaps, slippage | `config/costs.yaml`, `execution/costs.py`, `backtest/extra.py`; what the demo really pays: `analyzer/costs.py` (results/COSTS.md) | RESEARCH.md, research/TOOLS_AUDIT.md (A-02, A-24, A-25) |
| A research job kind (backtest, sweep, filter, placebo, metalabel, execution) | `research/jobs.py`; limit entries against the version's own: `research/execution.py` (results/EXECUTION.md); the inverse of a strategy: `strategy/invert.py`; the meta-label model: `research/metalabel.py` | RESEARCH.md → Research jobs |
| The backfill grid, its periods, the holdout seal | `research/backfill.py`, `backtest/run.py` | RESEARCH.md, EVIDENCE.md §2 |
| A formation, the event study, a verdict | `formations/<id>.yaml`; `formations/spec.py`, `study.py`, `run.py`, `report.py` | formations/README.md, AI_TEAM.md |
| The formation-discovery scan, its filed candidates (direction 8) | `control/discover.yaml`, `formations/discover.py`; the detector `shape` in `strategy/indicators.py` | AI_TEAM.md → Formationer |
| The evolver (the climb, its noise test, variants, invented filters, deploy, promote/retire) | `evolver/climb.py`, `noise.py`, `search.py`, `variants.py`, `features.py`, `deploy.py`, `lifecycle.py`, `portfolio.py`, `cpcv.py`, `store.py` (data/evolver/); limits in `control/evolution.yaml` (`climb:`), gates `decide.climb_*` | EVOLUTION.md |
| A statistics gate or its numbers | `evidence/gates.py`, `evidence/methods/`, `control/evidence.yaml` (min/max bounds: the owner's) | EVIDENCE.md |
| A report line or table | `analyzer/reports.py` (+ the module that computes it, above) | REPORTS.md |
| A panel page | `dashboard/app.py`, `dashboard/templates/`, `lab_pages.py` | FRONTEND.md, API.md |
| The Trader's loop, its API, the bundle | `node/runtime.py`, `node/api.py`, `node/bundle.py` (deployed by `scripts/trader_autodeploy.py`) | ARCHITECTURE.md, API.md |
| Broker connection, tokens, symbols | `broker/ctrader/` (`adapter.py`, `client.py`, `auth.py`; tests use `fake_server.py`), `config/brokers/` | BROKER.md |
| The spread logger (IC Markets against Pepperstone EU, measured) | `broker/spreads.py` (`tradelab spreads on|off|log`, results/brokers/), the Trader's switchable `node/quotes.py` (`GET /quotes`) | BROKER.md → The spread logger |
| The 3-day rule's list (every strategy and formation not trading: its state, next action, last action), the small-sample route | `research/waiting.py` (`tradelab waiting`, research/waiting.yaml; a doctor line), numbers in control/evidence.yaml → small_sample; the Trader's `size:` in `execution/trading.py` | EVIDENCE.md §10, EXECUTOR.md |
| Archiving, the knowledge check | `archive.py` (`tradelab archive …`, `archive.auto`), `knowledge.py` (`tradelab knowledge check`) | knowledge/README.md |
| Candidates' placebo and stress, the better-version switch | `research/candidates.py`, `evolver/portfolio.py` | RESEARCH.md → Research jobs, task F above |
| A formation becoming a strategy, its widened copy | `formations/to_strategy.py`, `formations/widen.py` | formations/README.md |
| Harvested drafts: import, dry run, the agents' draft check | `research/intake.py`, `dryrun.py`, `draftcheck.py`, `harvester.py` | FREE_RESEARCH.md |
| What the agents read first (results/SINCE.md) | `research/since.py` | AI_TEAM.md |
| A strategy's parameters: roles, ranges, constraints | `strategy/params.py` | STRATEGY_FORMAT.md §3.11 |
| An ops kind, VPS.md, ERRORS.md | `ops.py`, `opsask.py`, `vpsinfo.py`, `errorlog.py`, `scripts/lab_ops.py` | VPS.md → Checks from the cloud |
| A scheduled event, the calendar's kinds (FOMC, CPI, NFP, ECB, the US market's holidays, OPEX) | `config/events/<year>.yaml`, `events.py`, `eventscheck.py` (`tradelab events check / add / derive`) | EVENTS.md |
| A CLI command | `cli.py` (every `tradelab …` command starts here) | COMMANDS.md |

**Where the state lives:** the repo holds what the owner and the agents steer (`control/`, `strategies/`, `formations/`, `knowledge/`, `research/`) and what the Lab publishes (`results/`). `data/` (on the VPS only) holds the bar cache, the backfill cells, `data/research/jobs/state.json`, `data/evolver/`, `data/evidence/ledger.jsonl` and the Lab's database; a cloud session reads its summaries in `results/` (`results/data/*.csv` for numbers).

| For … | Read |
|---|---|
| The system: layers, journal, who writes where, runtime, risk | [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) |
| Strategy files, the engine, validation | [docs/STRATEGY_FORMAT.md](docs/STRATEGY_FORMAT.md) |
| Changing strategies: limits, the lifecycle | [docs/EVOLUTION.md](docs/EVOLUTION.md) |
| Statistics: the three tiers, gates, methods, self-tuning | [docs/EVIDENCE.md](docs/EVIDENCE.md) |
| Research mode, backfill, bar data, jobs | [docs/RESEARCH.md](docs/RESEARCH.md) |
| How research runs on the cores: the scheduler, each lane's queue, Sleep, the panel's Cores card | [docs/CORES.md](docs/CORES.md) |
| The AI team: the Inventor, the Developer, the Keeper, the Executor, how they hand over | [docs/AI_TEAM.md](docs/AI_TEAM.md) |
| Research: the WebHarvester's free agents, research/topics.yaml | [docs/FREE_RESEARCH.md](docs/FREE_RESEARCH.md) |
| Formations / the knowledge format (worked, under test, failed) | [formations/README.md](formations/README.md) / [knowledge/README.md](knowledge/README.md) |
| Reports | [docs/REPORTS.md](docs/REPORTS.md) |
| APIs (the Trader, the panel) | [docs/API.md](docs/API.md) |
| The web panel (the real panel is the source of truth) | [docs/FRONTEND.md](docs/FRONTEND.md) |
| Commands / Docker | [docs/COMMANDS.md](docs/COMMANDS.md) / [docs/DOCKER.md](docs/DOCKER.md) |
| The event calendar: the scheduled events we trade or avoid, how a year is entered | [docs/EVENTS.md](docs/EVENTS.md) |
| The VPS: the Lab 24/7, `LAB_MODE`, cores / RAM / disk limits, the panel on the VPS, `lab-api`, ops files, the PC helper | [docs/VPS.md](docs/VPS.md) |
| Brokers (who logs in, tokens, fixes) / GitHub | [docs/BROKER.md](docs/BROKER.md) / [docs/GITHUB.md](docs/GITHUB.md) |
| Partner / tests | [docs/PARTNER.md](docs/PARTNER.md), [docs/COMMUNICATION.md](docs/COMMUNICATION.md) / [tests/README.md](tests/README.md) |

## Commands you use most

The owner's PC is Windows: `.venv\Scripts\python`, `.venv\Scripts\tradelab`. A cloud session or routine: `.venv/bin/…` after `python3.12 -m venv .venv && .venv/bin/pip install -q -e ".[test]"`. The Lab (the VPS) runs in Docker.

```
python scripts/test_changed.py                  only the tests your change reaches, in parallel (Rules of work 10; --list, --fast, --full)
python -m pytest -q tests/unit/test_<area>.py   one test file
python scripts/test_changed.py --full           all tests in parallel, only when needed (or: docker compose exec lab-sync pytest -q -n auto)
tradelab validate [file]                        strategy files; must be clean
tradelab knowledge check · archive suggest       the knowledge rules to move · what the archive rule would take
tradelab waiting [--due] · waiting done <id> "…"   the 3-day rule: every strategy and formation waiting for us · record an action
python -m tradelab.research.draftcheck <file>   a draft strategy or formation, as the Lab will import it
tradelab trader status · research status · research backfill --next family@vN   (on the PC: the VPS's, via the lab-api)
tradelab doctor                                 the VPS's health from results/ on main, pass / fail (run it first)
tradelab ops ask <kind> [key=value] --wait      the VPS Lab from anywhere: stats, logs, git_status, restart … (Managing the VPS)
tradelab vps pull                               on the PC, after a push: the VPS pulls main now (not within 5 min)
git log --since="<time>" --name-only --format="%h %s" -- results/ strategies/ formations/ knowledge/ control/
```

## Work fast and precisely

- **Start where your role starts, read nothing else first:** the Inventor INVENTOR.md → results/SINCE.md → PLAN.md; the Developer DEVELOPER.md → its one task; the Keeper KEEPER.md → `tradelab doctor`; the Executor EXECUTOR.md → PLAN.md → Day plan → results/SINCE.md; a session TODO.md → its slot.
- **Numbers come from `results/data/*.csv`** (backtests.csv per version × symbol × period), not the markdown tables, never your own arithmetic on raw trades (Never).
- **Code:** the Code map above → the module's docstring → the topic doc for the contract; its tests with `grep -rl <module> tests`; every command in `cli.py` / COMMANDS.md. Find before you write: most helpers exist.
- **The shared checkout** (the owner's PC): several sessions work in it at once and may leave uncommitted edits; pull before you commit. Stage and commit **only your own files by name** (`git add <files>`, `git commit -m … -- <files>`), never `git add -A` or `git commit -a`. A file that also holds another agent's uncommitted lines: commit only your lines, or leave it out and say so.
- **Git locks:** a `.git/index.lock` under 5 minutes old is a git command at work (the Lab, VS Code, another session): wait a minute and retry. **Older than 5 minutes and no git command running: it is stale and blocks everything** (owner, 2026-10-10: it stopped the Lab's commits for 3.5 hours): check with `ls -l --time-style=full-iso .git/index.lock` against `date`, then `rm .git/index.lock` (same for `HEAD.lock`), go on, and say in your report that you removed it.
- **Line endings:** the working copy is CRLF on Windows; a script that rewrites a file keeps them (`open(p, newline='')`), or the whole file shows as changed.
- **Leave it findable:** a new module goes into the Code map, a new doc into the table above, a new results file into the Project map, in the same commit.

## Rules of work

1. **Sandwich rule:** Python before every AI step (collect, compress) and after it (validate, test, apply).
2. **Twice = automate:** a manual step done twice becomes a script (IDEAS.md; do it if small).
3. **Statistics** ([EVIDENCE.md](docs/EVIDENCE.md)): three tiers, loose early and strict late (screen, decide at 90%, commit)
   - ≥ 100 trades to conclude anything (30 to retire a loser)
   - count every variant ever tried; FDR
   - never touch the 6-month holdout
   - compare only within one regime
   - episodes, not bars, are the unit
4. **Rules change on evidence:** once a month the Inventor decides tighter or looser rules from a replay job on what happened (INVENTOR.md) and the Developer builds them; no owner's approval (owner, 2026-10-27), the "Never" list's floor stays.
5. **Code:** match the surrounding code. The engine is float64 with true / false / unknown conditions. Tests must pass before you say done.
6. **Docs stay lean:** details go in their topic doc; README stays an overview; finished tasks leave TODO.md (one History line each).
7. **Report honestly:** what you verified, what you couldn't, and what's still open.
8. **TODO.md is the map of the app's current state** (with IDEAS.md and README's Plan). A line already done or no longer true (a finished task still open, a "next" that happened, a changed step, branch or file): correct it right away, in the same commit as your work.
8a. **Results live in git, not in snapshots** (owner, 2026-10-19): no database or `data/` snapshots or backups. What matters (backtest and research results, the trial ledger, the evolver's registry) is stored in git: `results/` plus `results/state/`, which lab-sync fills from `data/` before each publish (`gitsync.STATE_FILES`). A new result worth keeping goes under a publish path, never only in `data/`; bulk and re-downloadable data (bars, raw job state) stays out of git.
9. **Pushing to `main`.** A cloud session (claude.ai/code) works on its own branch and, once finished and tested, merges it into `main` and pushes; the Lab pulls `main` within minutes and its workers restart on new code (`results/LAB.md` shows each worker's commit; [GITHUB.md §5](docs/GITHUB.md#5-cloud-sessions-and-the-lab)). Local tasks say "on `main`", never a cloud branch. **Any agent may push to `main` itself** (owner, 2026-10-09): its own finished work, tests passed (rule 10; `tradelab validate` for strategy files; the draft check for a new draft), as a fast-forward of the newest `main`. Never push untested code, never force-push, never commit the Lab's or another agent's uncommitted files. **Delete your branch once it is in `main`** (owner, 2026-10-14): `git push origin --delete <branch>` and the local one; no branch is left behind. The Keeper clears what others left (KEEPER.md → Task 4, step 7).
10. **Tests: only what your change can reach, in parallel; the full suite only when it's really needed** (owner, 2026-10-09: testing time is waste, quality is not):
    - **Run `python scripts/test_changed.py`** before each commit: it follows the real imports from what differs from `origin/main` (committed, uncommitted, untracked) to the tests that use it and runs only those with `-n auto`. A strategy change adds `tradelab validate`; docs, TODO.md, IDEAS.md, `results/`, `research/`, `knowledge/` need no tests. **A change that only touches docs, comments, docstrings or wording needs no tests, and never the full suite** (owner, 2026-10-18: it proves nothing); in a mixed change run only the tests of the code whose behaviour changed. `--list` shows what it picked and why; `--fast` skips `tests/slow_tests.txt` for a quick loop (never the check before a commit); `--full` runs everything (about 3½ min; `--full --fast` about 70 s); `-- <pytest args>` passes through (`-- -k name`).
    - **One test file by hand:** `python -m pytest -q tests/unit/test_<area>.py` (no `-n`). If nothing you changed reaches a test, run none. **Never serial `pytest -q` for the whole repo.**
    - **The full suite** (`--full`) only: once before merging a change to shared or foundation code (engine, backtest, execution, broker, evidence, sync, cli); when a targeted run fails in a way that may reach other parts; or when a task asks. **Nothing re-checks your push** (no CI since 2026-10-14): your own run is the only test, so never push without it.
    - **New tests: small, focused groups** (owner, 2026-10-10): one file per module (`tests/unit/test_<module>.py`, so the selector and `grep -rl` find it), one behaviour per test, the smallest data that shows it (a few bars or months, one symbol, one timeframe), expensive setup in a fixture, never `sleep` (a fake clock), `tmp_path` instead of fixed ports, temp paths or `data/` (tests run side by side). A test of 5 s or more goes into `tests/slow_tests.txt` (`path::test_name`; find them with `--durations=30`).
    - A failure in `test_schema[...]` / `test_timeframes[...]` names a strategy data file, not code: fix the file.
11. **Knowledge is testable** ([knowledge/README.md](knowledge/README.md)): every rule in `knowledge/` names the formation or strategy that tests it (or "test being built", with a PLAN.md item). `knowledge/worked.md`'s Proven holds only what our own tests proved after costs; what failed is one line in `knowledge/failed.md`. `tradelab knowledge check` shows what must move.
12. **Journal entries name their author and model.** Every entry in `research/journal/<date>.md` (and every run note or review) starts with who wrote it and the model it ran on, in brackets: `Keeper (Haiku 5.5)`, `Inventor (Opus 5.5)`, `Owner session (<model>)`. Name the model you are actually running on, not the one a routine is configured with. The `by:` line of research/review.md and the author in PLAN.md → Last runs follow the same rule. An entry without its author and model is not accepted.
13. **Subagents on Haiku 5.5 for simple work** (owner, 2026-10-09; to save tokens): a simple, well-specified step handed to a subagent (a search, a file or log read, a run and its report, a summary of numbers) goes to a Haiku 5.5 subagent (`model: haiku`). Design, judgement, code changes and anything the owner reads stay on the session's own model. Give the subagent the exact question and the form of its answer, and check the answer before you use it.
14. **RAPORT.md: every agent reports its runs** (owner, 2026-10-15): [RAPORT.md](RAPORT.md) has one section per routine (Inventor, Developer, Keeper, Researcher, Executor) and one for owner sessions. At the end of every run, before the commit, the agent adds one entry to its own section, newest first: the date and UTC time, then a summary sized to its role: the Inventor, Developer and Researcher 3–5 sentences; the Executor 1–3 short ones; the Keeper `ok` when its run is healthy and nothing needed doing, otherwise one short line. Owner sessions that changed the repo add their entry under Sessions. Only the agent of a section writes in it.
15. **Approval given means go** (owner, 2026-10-27): when the owner approves what a task or routine was waiting for (an APPROVED in IDEAS.md, "I approve", a yes to a source or a change), the agent does not ask again: it records the approval in IDEAS.md, moves the blocked task to a free TODO.md slot, whose session builds it in its run. It asks again only for what the approval did not name.
