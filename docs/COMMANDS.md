# Commands

The `tradelab` CLI. In the Lab's containers prefix `docker compose exec lab-sync`; on the PC use the project's Python (`.venv\Scripts\python -m tradelab.cli …` or `tradelab …` after `pip install -e .[test]`). Docker commands: [DOCKER.md](DOCKER.md).

## Strategies

| Command | Does |
|---|---|
| `tradelab validate` | Checks the whole `strategies/` library: schema, expressions on every track, symbols, times, a synthetic run, the mirror test, `examples` ([STRATEGY_FORMAT.md §6](STRATEGY_FORMAT.md#6-validation-errors-examples)) |
| `tradelab validate strategies/<f>/vN.tsf.yaml` (new) | Also `E_VERSION_TAKEN` when origin/main (as last fetched) already holds that family and version: it says which version to take (T-183) |
| `tradelab validate strategies/_inbox/x.tsf.yaml` | A received file (the inbox is checked only when named) |
| `… --run-python` | Also run files with a `python:` block, **only after reviewing the code** |
| `… --broker icmarkets` / `--broker-check` | Symbols must be mapped at that broker / at the main broker |
| `… --json` | Machine-readable |
| `tradelab strategy invert family@vN` | Write `strategies/<family>_inv/v1.tsf.yaml`: the opposite trade on the same signals, the stop at the original's target and the target at its stop; validated, and counted in the ledger as a variant tried of the family (I-012). Refuses, naming the rule, what has no clean mirror |
| `tradelab strategy params family@vN` | Every param of a version: its value, role (stop, target, entry, filter, exit, time), the range the evolver may search (declared, or the default for a stop or target) and the constraints (TSF 1.2, T-66) |
| `… --drop-management` | Invert the version without its break-even / trailing / manage rules (`lineage.changes` names them); judge it against the parent's `no_manage` shadow |

## Broker

| Command | Does |
|---|---|
| `tradelab broker list` | Profiles, which are configured, main / backup |
| `tradelab broker accounts [name]` | Every account behind the token, with the IDs for `.env` |
| `tradelab broker check [name] [--symbol X]` | Connect, account, one quote, latency |
| `tradelab broker symbols [name] [--fix]` | Does every profile symbol exist at the broker? `--fix` writes single-candidate fixes |
| `tradelab broker login [name]` | OAuth helper: prints the link, saves the tokens |
| `tradelab broker use <name> [--yes]` | Switch the main broker (`BROKER` in `.env`) |
| `tradelab broker fake-server` | A fake cTrader server for trying things without keys |
| `tradelab spreads on \| off` · `log [--minutes N]` | the Trader's live quotes switch (off by default) · IC Markets and Pepperstone EU spreads every minute through the Trader's login, read only (BROKER.md → The spread logger) |
| `tradelab spreads summary [--days 14]` | Rewrite results/brokers/spreads.csv and SPREADS.md from the samples now |

## The Trader

| Command | Does |
|---|---|
| `tradelab trader serve` | Run the Trader (its container's command) |
| `tradelab trader status` | Online?, positions, uncollected trades, bundle |
| `tradelab trader pull [--backup]` | Collect and acknowledge now |
| `tradelab trader push-config [--force]` | Send the settings bundle now |
| `tradelab trader standby` / `resume [--backup] [--reason]` | Stop / start opening trades |
| `tradelab trader takeover` / `handback [--yes]` | The PC's standby Trader trades while the VPS is down / the VPS trades again |
| `tradelab trader repair-trades [--trader primary\|backup] [--since DAY] [--write]` | Rebuild every closed trade in the Lab's journal from the broker's deals (through the Trader) and list what differs (exit, exit time, P/L, commission, R) and the day totals that move; `--write` stores the corrections in `trade_fixes` (backup first, one repair at a time). The journal rows are never edited (I-014) |
| `tradelab sync worker` | The lab-sync loop (the container's command) |

## Research

| Command | Does |
|---|---|
| `tradelab research status` | ON / OFF, why, the next change, the current job, the last result, what waits (`waiting.evolver` during a backfill rerun) |
| `tradelab research on` / `off [--for 3h \| --until 18:00]` / `auto` | Change it now / follow the schedule again |
| `tradelab research add --days mon-fri --start 9 --end 16` / `--date tomorrow …` | Recurring or one-off windows |
| `tradelab research list` / `remove w1` / `default on\|off` | The windows |
| `tradelab research backfill [--next family@vN]` | The backfill grid and queue; move a version to the front |
| `tradelab research holdout family@vN --yes` | The final check on the sealed last 6 months, then the exam `commit.holdout` (E > 0 there, Deflated Sharpe, PBO; [EVIDENCE.md](EVIDENCE.md)); exit 2 when it fails. Every opening is recorded (without `--yes` it only explains) |
| `tradelab research worker` | The research loop (the container's command) |
| `tradelab research helper` | The PC helper: lend this PC's cores to the VPS Lab (the `helper` service's command; [VPS.md → The PC helps](VPS.md#the-pc-helps-phase-2)) |
| `tradelab bars pull [--symbols S ...] [--since 2016-01-01]` | on the PC: downloads every bar month it lacks from the VPS's cache (the helper's source, never the broker; needs `LAB_VPS_HOST` and `LAB_TOKEN`); skips and lists months the VPS lacks (`research/pcbars.py`) |
| `tradelab vps pull [--wait 90]` | on the PC: the VPS Lab pulls `main` now through the lab-api (lab-sync answers within seconds), instead of within 5 minutes; prints from → to and whether new code restarts its services |
| `tradelab doctor [--since 8h] [--no-fetch] [--local]` | The VPS's health from `results/` on `main` (fetched first): KEEPER.md Task 1's list as PASS / FAIL lines, each fail with its evidence and the `ops ask` kind to look closer with; exit 0 all pass, 2 a fail. `--since`: Trader gaps, errors and ops answers since (default 24h). Also "Every routine ran on schedule": each routine's newest RAPORT.md entry against its control/agents.yaml cron (2 intervals + 1 h; a stalled routine is also a SINCE.md line for the Executor). Reads results/VPS.md ([VPS.md → One look at the VPS](VPS.md#one-look-at-the-vps-resultsvpsmd-and-tradelab-doctor)) |
| `tradelab waiting [--due] [--top N]` · `tradelab waiting done <id> "<what>"` | The 3-day rule (research/waiting.py, docs/EVIDENCE.md §10): every strategy and formation not trading, testing or archived, **the longest without an action first**, with its days, state, numbers, next action and last action; `OVER` past the hard 3-day limit (exit 2), `LAST DAY` at it; `--due` only those two, `--top N` the N oldest. `done` records an action in research/waiting.yaml (commit it). `tradelab doctor` shows it as "Waiting strategies acted on" |
| `python scripts/trader_memory.py [--add fam …\|--all] [--used-mb N] [--limit-mb 512]` | What a portfolio costs the Trader's memory: its tracks and live bar buffers, measured; with the container's use (results/VPS.md) the base and the room in tracks |
| `tradelab plan status` | the Day plan in PLAN.md (planstatus.py): per bet, each strategy, job and formation it names: built yes / no, answered yes / no, key numbers (a strategy's ALL rows in results/data/backtests.csv; a job's Q: line; a formation's status); warns when the named files git added since the plan's date differ from `Sent:`. Exit 0 the plan parses, 2 it doesn't |
| `tradelab check` | the check every routine runs before its commit (check.py): TODO.md's shape (todocheck), PLAN.md's limits (200 lines without the Day plan, the Day plan 45, a handoff 3 lines), no slot `· WORKING` over 6 hours (git blame), every file the Day plan's log says was built exists. Exit 0 all pass, 2 any fail |
| `tradelab todo check` | TODO.md's shape (todocheck.py): each `## ` section once and in the Rules' order, no `#### ` task id twice, slot headings `### <Haiku\|Sonnet\|Opus> N` (`· WORKING` only beside a `Status:` line), headings under 120 characters, History at most 10 lines newest first. Exit 0 clean, 2 with each problem's line; `tradelab doctor` shows it as the "TODO.md shape" line |
| `tradelab ops ask <kind> [key=value ...] [--note] [--wait]` · `ops show <id>` · `ops clean` | The VPS Lab from anywhere through git: write and push `control/ops/<id>.yaml`, wait for `results/ops/<id>.md` (2-3 min, 25 min at most; `deployed commit=<sha>`: does the VPS run my push yet); kinds and rules in [VPS.md → Checks from the cloud](VPS.md#checks-from-the-cloud-phase-4) |
| On a PC pointing at the VPS (`LAB_VPS_HOST`) | `research status \| on \| off \| auto \| backfill` and `trader status` answer from the VPS through the lab-api; the commands that need the Lab's files print where they run (`TRADELAB_LOCAL=1` runs them here anyway) |
| `tradelab research full [--for 3h \| --off]` | Full power on the PC helper: all its cores, no back-off, 1-12 h; without options the helper's mode, cores, load and link |
| `tradelab research sleep [--for 3h \| --on \| --wake]` | This PC's helper sleeps (until a time, or until woken): its tasks go back to the VPS, its workers exit; the VPS keeps researching (its own pause: `tradelab research off` on the VPS). Ends Full power |
| `tradelab research backtest <file> --symbol --tf --from --to [--json]` | One backtest, the numbers of a backfill cell (never into the holdout) |
| `tradelab research jobs` / `job <id>` | The research jobs in `control/jobs/` / run one now (answer: `results/jobs/<id>.md`) |
| `tradelab research topup [--check]` | Fetch the missing M1 minutes up to now, then how current the cache is (`--check`: only that) |
| `tradelab research candidates [--write]` | Versions profitable in every backfill period, and (`--write`) their missing placebo and 3× slippage jobs; the Lab writes them by itself (RESEARCH.md → Research jobs) |
| `tradelab research since [--write]` | `results/SINCE.md`: what changed since the Executor's and the Inventor's last run (the Lab writes it by itself; without `--write` it prints it) |
| `tradelab research sources` | which idea sources (the free agents, the Inventor, the Executor, formations, the owner's sessions) give families that reach 100 trades, earn over 10Y and keep their interval above 0, and how many trade on the demo: for steering effort, never a verdict (research/sources.py; reads only strategies/, control/, results/, so it answers anywhere) |
| `tradelab research luck [--write]` | COMPARE.md's luck table from `results/data/luck.csv`: would the best of every version we tried reach each trading version and candidate by luck (Deflated Sharpe, Reality Check); `--write` measures it on this machine's `data/` (the Lab does it daily) |
| `tradelab research compare [--write]` | `results/COMPARE.md`: each trading version and candidate against holding its symbol (long-only ones) and its random entries (the Lab writes it by itself; reads only results/, so it answers anywhere) |
| `tradelab research discover [--run] [--symbol NAS100 --tf H1]` | The formation-discovery scans of `control/discover.yaml`: each one's state (not run, or its events and candidates), what the pace waits for and the scans' count in the ledger; `--run` runs the due ones (paced) (or the one named) in this shell. The Lab runs them by itself (AI_TEAM.md → Formationer) |
| `tradelab research harvester [status\|sync\|ping\|rerun [id ...]\|check <file>]` | The free research agents: state / the Lab's half once / ****`rerun`: the failed topics (or the named ones) run again, the free-limit wait ends (also `tradelab ops ask harvester_rerun [topic=<id>] --wait`)**; a hello to the free model through the harvester's own login (does it answer pong? 5-60 s; exit 0 yes, 2 no; from anywhere: `tradelab ops ask harvester_ping --wait`)** / an inbox file's draft blocks validated ([FREE_RESEARCH.md](FREE_RESEARCH.md)); `run` is the container's (refused on the PC without `--on-host`) |
| `tradelab archive suggest` | What the rules say should go to the archive (rejected formations; families by the archive rule: no edge now and none over 10Y, or losing now); `watch`: families with the Inventor (since when; archived after 7 days without a new version or `# iterating`); `owner`: a demo-trading family the rule would archive. Updates research/archive_watch.json |
| `tradelab sizing show` / `update [--force]` | The equal-swing risk multipliers (`control/sizing.yaml`: `enabled`, `scheme`, `target_sd_day`, per-family `weights`); `update` recomputes now (the Lab does it once a month) |
| `tradelab risk [--write]` | The risk book (results/RISK.md, research/risk.py): which strategies lose together, and five sizings (equal R, equal swing, one budget per cluster, risk parity, hierarchical risk parity with each cluster capped) scored at the same swing on the half of 10Y their weights never saw; `--write` recomputes (the Lab's data; the Lab does it daily). Information only: no strategy is removed for its risk |
| `tradelab mood [--index fear_greed\|crypto] [--enter 25 --stay 40 --recover 50 --days 5]` | The mood's history (research/mood.py, K-mass-007): each extreme-fear episode of the index in results/data/sentiment.csv (the first close under `--enter` once it was back at or above `--stay`), how many closes it stayed under `--stay` and took to get back above `--recover`, against plain fear and random days (a seeded bootstrap p); says "too few to conclude" under 100 episodes. Information only, no ledger trial |
| `tradelab book [--write]` | The Book's map (results/BOOK.md, research/book.py; PLAN.md direction 11): each version's daily R (results/data/daily_r.csv), who goes together over 10Y and in the bad years, each cluster's book swing score, gain, drawdown and days under water, the marginal test, the book's exam (placebo, worst drawdown in days, the years the trend fell); `--write` recomputes (the Lab does it daily) |
| `tradelab events check [--year 2026] [--strict]` | The event calendar (`config/events/<year>.yaml`, [EVENTS.md](EVENTS.md)): the coverage table, then the errors (an unknown kind, a date in the wrong year, an event twice or on a weekend, a derived event that no longer matches its rule, a published kind with no source URL) and the notes (an unusual weekday, time or part of the month; a year not fully entered). Exit 2 on an error, `--strict` on a note too |
| `tradelab events show [--year] [--kind] [--limit 40]` | The events themselves, in time order |
| `tradelab events derive [--year] [--write]` | The kinds a rule writes (the US market's holidays and half days, the monthly expiry, the quarterly rebalance): print them, or write them into the year files (keeping every published kind) |
| `tradelab events add --kind FOMC --year 2026 --source <url> [--file page.txt] [--time HH:MM] [--force]` | Enter one kind's dates for one year from the text of its official schedule (pasted on stdin or in a file; a range gives its last day). Checks them against the kind and writes nothing while anything looks wrong; a kind whose time varies (ECB, BOJ) needs `--time`. The dates are never typed from memory: a wrong event time is a wrong test |
| `tradelab archive strategy\|formation <name> --why "…"` / `restore strategy\|formation <name>` | Move one (and its reports; a family also leaves the portfolio) to `archive/`, or bring it back (CLAUDE.md task F) |

## Git (the Lab ↔ GitHub)

| Command | Does |
|---|---|
| `tradelab git status [--fetch]` | Branch, ahead / behind, token set?, publish / pull / reload_code switches, the publish paths |
| `tradelab git publish [-m msg] [--no-push]` | Commit the publish paths if they changed, bring `main` in, then push |
| `tradelab git pull` | Bring `main` in: fast-forward, or the local commits replayed on top; a conflict changes nothing |

## Partner messages (the shared repo, [COMMUNICATION.md §7](COMMUNICATION.md#7-the-shared-repo))

| Command | Does |
|---|---|
| `tradelab partner status` | The open draft (items, secret scan), their unread messages, the next free number |
| `tradelab partner setup` | Once per PC: the mailbox's git data into `data/partner/mailbox.git`, its files in `Z_Communication/` |
| `tradelab partner sync` | Pull the mailbox: their new messages land in `Z_Communication/` (tracked by this repo) |
| `tradelab partner send [name]` | The draft goes out as `NEW-TL-<n>.md` (next free number, today's date): **only after the owner said "send"** (Claude Code asks first) |
| `tradelab partner read [TB-<n>]` | We have read one of theirs: rename `NEW-TB-…md` to `TB-<n>-READ.md` and push that rename |

## Web panel

| Command | Does |
|---|---|
| `tradelab dashboard [--host] [--port 7777] [--reload]` | Serve the panel |
| `tradelab dashboard set-password [--username]` | The login for `DASHBOARD_AUTH=login` |

## Planned (Phases 1–3)

| Command | Does |
|---|---|
| `tradelab analyze [--brief]` | Rebuild `results/` and the panel's tables now (`--brief`: only `BRIEF.md`); `tradelab analyze worker` is the `analyzer` service |
| `tradelab fork <family@vN> [--as new_family]` | Start a new version or family by hand |
| `tradelab prune` / `pin <family@vN>` | The same as `control/portfolio.yaml` |
| `tradelab resync` | Run the wake-recovery procedure now |
