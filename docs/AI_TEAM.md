# The AI team

Who does what on TradeLab's thinking side, and how the AI connects to the Lab. Decided with the owner on 2026-09-29; the team as it is since 2026-10-18 (the Manager became the **Executor**, the Inventor plans; since 2026-10-27 it is the brain and a worker, twice a day). Limits: [control/agents.yaml](../control/agents.yaml). How the project works: [CLAUDE.md](../CLAUDE.md).

**Core rule: Python does the work, AI makes the decisions.** Counting, testing and statistics are Python (0 tokens): the Lab backfills, studies formations, runs jobs, evolves, archives and switches versions by itself. The AI reads compact results (results/SINCE.md first), then decides and builds.

**2026-10-27: the day is Inventor, Executor, Executor, Inventor, Executor, Executor** (23:00, 01:00, 07:00, 11:00, 13:00, 17:00 UTC). The Inventor answers for **10 working strategies by 2026-11-10**, builds its hard bets itself (`[Inventor]` lines), writes the Executor's `[Executor]` lines, and stewards the gate and archive rules (research/RULES_LOG.md); the Executor runs the app; the Developer builds the big code. One builder per file, every run ends within an hour. **No plan over a routine (I-028):** an Executor with an empty, answered or 16-hour-old plan works by itself on the standing material (EXECUTOR.md Task A), the Developer builds from TODO.md / PLAN.md, the Keeper and the Researcher never needed a plan. The text below describes the earlier once-a-night shape; where it differs, this paragraph and INVENTOR.md win.

**Think once, build four times** (owner, 2026-10-18): the Lab answers a new test in 2-4 hours, so progress is set by how often someone reads the answers and sends the next test. The **Inventor** (Opus) thinks once a night and writes the **day plan** with its decision rules; the **Executor** (Sonnet) builds it and takes the next step four times a day. Opus tokens go to judgement, Sonnet tokens to building.

**Five Claude agents, each with one job:**
- the **Inventor** plans: reads the day, decides, writes the day plan; builds nothing ([INVENTOR.md](../INVENTOR.md), [PLAN.md](../PLAN.md));
- the **Executor** builds the day plan and makes the everyday decisions: inbox, demo, archive, knowledge; one Sonnet task every run ([EXECUTOR.md](../EXECUTOR.md));
- the **Developer** does the toughest builds, one a run, finished and tested ([DEVELOPER.md](../DEVELOPER.md));
- the **Keeper** keeps the VPS Lab healthy and does the small tasks in TODO.md's Haiku slots ([KEEPER.md](../KEEPER.md));
- the **Researcher** writes the compendium, "The Nature of Money", and manages the Book ([RESEARCHER.md](../RESEARCHER.md)).

Web research runs on **free agents** (OpenCode's free models) that the Lab launches by itself in the WebHarvester repo ([FREE_RESEARCH.md](FREE_RESEARCH.md)). The **Formationer**, the analyzer and the evolver are Python tools, not agents.

## The team at a glance

| Who | Model, Polish time (UTC in summer time) | Job |
|---|---|---|
| **Inventor** | Opus 5.5, effort medium, **23:00 and 11:00 UTC**, a short run (brain and worker, owner 2026-10-27) | Reads what came back (SINCE.md, the Day plan's log, For the Inventor), decides each bet, writes **PLAN.md → Day plan**: 3-6 bets with exact builds, decision rules written in advance and the day's test budget (15 by default); ranks the toughest builds for the Developer; evolves the rules monthly. **Builds nothing** |
| **Executor** | Sonnet 5.5, effort medium, **01:00, 07:00, 13:00, 17:00 UTC** | Builds the day plan's files, reads the Lab's answers and applies the plan's rules within the budget; hands anything off-plan back. Then the everyday decisions: the owner's findings, the inbox, the demo account, archive and switches read, the why of worked.md entries, the knowledge waiting room, formation verdicts → strategies, topics. **Exactly one Sonnet task of TODO.md at the end of every run**. Invents nothing |
| **Developer** | Opus 5.5, effort medium, **04:00 and 16:00** (02:00, 14:00 UTC), when the owner switches it on | The top item of PLAN.md → For the Developer, finished and tested; none → a sensible Opus build, or Mode B (new tools, up to three big developments in IDEAS.md); a run with no build keeps one AI-team improvement waiting or queued |
| **Keeper** | Haiku 5.5, **00:00 and 12:00** (22:00 and 10:00 UTC) | The Lab's health, looked at and fixed (ops files, a restart, a small code fix): **the only agent that checks health**; up to 3 tasks of TODO.md's Haiku slots; the bookkeeping by rule; the docs kept true; no topics. **Decides no research**: PLAN.md → For the Executor |
| **Researcher** | Sonnet 5.5, **06:00** (04:00 UTC) | Rewrites knowledge/compendium.md, "The Nature of Money" (the market now, the laws, what works and what doesn't); **proves its laws itself**: tests them, reads the answers, decides them (owner, 2026-10-18); proven laws that can trade to PLAN.md → For the Inventor; app ideas to IDEAS.md; **manages the Book** (owner, 2026-10-18: PLAN.md direction 11). Decides no other research |
| **Free research agents** (WebHarvester) | OpenCode free models, launched by the Lab one at a time ($0) | Research the topics (`research/topics.yaml`) and write proposals with draft files; the Lab imports and tests the drafts. See only `brief/`. Never decide |
| **Formationer** | Python (Lab) | Tests formations against random bars, then a mini-backtest |
| Analyzer | Python (Lab) | Statistics, reports, and where our own strategies win or lose |
| Evolver | Python (Lab) | The climb: a family's best version evolved step by step on train, checked once on the last 3 years, a pick becomes a new version ([EVOLUTION.md](EVOLUTION.md) §4, results/EVOLUTIONS.md) |

## Who owns which duty (one owner each)

| Duty | Owner | Others only … |
|---|---|---|
| What to test next: ideas, versions, jobs, formations, their decision rules, the day's budget | **Inventor** (the day plan) | the Researcher tests its own laws (at most 3 a run); the Executor's tests from the free agents' items; the Developer none |
| Writing strategy files, jobs and formations | **Executor** | the Researcher for its laws' tests, only new `law-*` names, never a version of an existing family; the Lab for imports, `_f` and `_wide` files; the Inventor never |
| Reading test answers and taking the next step | **Executor**, by the plan's rules | the Inventor at night, for the whole day and every handback |
| Code: small fixes | whoever finds the fault, in their run (CLAUDE.md task G) | |
| Code: tough builds | **Developer** (ranked by the Inventor) | an Opus session |
| The free inbox, imported drafts' coding, `for: owner` answers | **Executor** | |
| The demo account (on, off, pins), the archive's waiting list, versions worse than their parent | **Executor** | the Lab switches better versions and archives failures by itself |
| worked.md "why it worked" entries, the knowledge waiting room | **Executor** | the Keeper moves only the clear cases; the Researcher decides its own rules (`**Owner:** Researcher`) |
| The Lab's health | **Keeper** alone (owner, 2026-10-18) | nobody else checks it; an agent whose work hits a problem leaves a Haiku slot task |
| Topics for the free agents | **Executor** alone (owner, 2026-10-18) | the Inventor's `for: inventor` questions on top |
| TODO.md Haiku slots · Sonnet slots · Opus slots | **Keeper** · **Executor** (one a run) · **Developer** / a session | |
| PLAN.md (Directions, Inventions, Day plan, For the Developer) | **Inventor** | each agent its own Last runs line and handoffs; the Executor its Day plan log |
| The compendium, the Book | **Researcher** | |
| How the AI team works (proposals) | **Developer** (only in a run with no build, owner 2026-10-18) | the Inventor's "Inventor's idea" in For you; the Developer decides and builds it (owner, 2026-10-27: no asking; control/agents.yaml stays a hard stop) |
| Docs, CLAUDE.md and the prompts kept true after a change | **Keeper** (facts only) | whoever changes a thing updates its doc in the same commit |

## How they work together

**The day (Polish time):** each run starts on what the one before pushed to `main`, and **ends within 1 hour** (owner, 2026-10-18): at the hour it commits what is finished and hands the rest over, so runs never overlap.

```
00:00 Keeper     health (fix, restart), up to 3 Haiku tasks, bookkeeping; decisions → For the Executor
01:00 Inventor   reads the day, decides, writes the Day plan (bets, rules, budget), ranks For the Developer
03:00 Executor   builds the plan's first files; the Lab answers by ~06:00
04:00 Developer  (when on) the top marked build, finished and tested
06:00 Researcher the compendium, law tests, the Book
09:00 Executor   reads the answers, the plan's next steps; inbox, demo; 1 Sonnet task
12:00 Keeper     ...
14:00 Executor   ...
16:00 Developer  (when on) the next marked build
19:00 Executor   ... (the Inventor reads all of it at 01:00)
the Lab, all day: backfill, formations, jobs, evolver, imports, archive, version switches → results/ (SINCE.md)
the Trader: takes new code at 07:07, 09:07, 11:07, 15:07, 17:07, 23:07 UTC when idle
```

**Who hands what to whom** (all through files on `main`):

| From → to | Where | What |
|---|---|---|
| Inventor → Executor | PLAN.md → Day plan | the bets: exact files, decision rules, the budget |
| Executor → Inventor | PLAN.md → For the Inventor | an answer the plan didn't foresee; a tool that looks wrong; a question about a working strategy (proven, a candidate, on the demo); code an idea needs. Everything else the Executor decides (the stricter reading wins when rules conflict) |
| Inventor → Executor | PLAN.md → For the Executor | an Executor task it saw undone |
| Inventor → Developer | PLAN.md → For the Developer | the toughest builds, ranked; the Inventor keeps the thinking (what and why), the Developer does the building |
| Researcher → Inventor | PLAN.md → For the Inventor, `(Researcher)` lines | a law it proved that could trade or filter our strategies; the Inventor makes it a bet or declines it |
| Developer → Inventor | PLAN.md → For the Developer (end of list), Last runs | a tough task it met on the way; what it finished and how it was tested |
| Any agent → Keeper | TODO.md → a Haiku slot | small, well-specified tasks: a check once a result lands, a re-run, a small fix (what to do, what counts as passing); **PC only.** when it needs `ssh vps1`, for a Haiku session on the owner's PC |
| Keeper → Executor | PLAN.md → For the Executor | what it saw that needs a decision (a result, an inbox near its cap, a fault it couldn't fix) |
| Any agent → owner | TODO.md → For you, research/review.md, the phone (good news only) | decisions only the owner can make; each run's short review |
| Inventor, Executor → free agents | research/topics.yaml | the Inventor's questions (`for: inventor`) on top; the Executor keeps ≥ 5 waiting |
| Lab → everyone | results/SINCE.md | what changed since the Executor's, the Inventor's and the Researcher's last commit (the Researcher's: the answers to its own rules' tests), and the decisions left for each |

**TODO.md's slots by model:** Haiku tasks are the Keeper's (PC only ones a session's on the owner's PC); Sonnet tasks are the Executor's (exactly one every run; or a session's); Opus tasks are the Developer's (or a session's); the Inventor's own work lives in PLAN.md. A slot marked `· WORKING` is never touched by anyone else.

**What none of them does:** read `.env`, change control/safety.yaml, control/agents.yaml or live mode, loosen a statistics rule, touch partner messages unless the owner asks (CLAUDE.md, Never).

---

## Inventor: thinks and plans (INVENTOR.md)

**Vision** (owner, 2026-10-06; 2026-10-18): public strategies mostly don't work (published edges are traded away or were fitted to the past; ours from the web failed after costs, knowledge/failed.md), so the edge must come from our own data, tools and reasoning. Since 2026-10-18 the Inventor's Opus tokens go only to judgement: one short run a night, no building.

**Each run:** read the day (SINCE.md, the Day plan's log, For the Inventor); decide every bet (holds → its next step, fails → why, the archive rule's families, tools that look wrong); write the Day plan (3-6 bets, each file spelled out, decision rules two or three steps deep, the test budget); rank For the Developer; once a month judge the Lab's rules on its own history.

---

## Executor: builds the plan, decides the everyday (EXECUTOR.md)

**Vision** (owner, 2026-10-18; the Manager's duties since 2026-10-06): a dependable builder on Sonnet, a strong model. It builds exactly what the plan says and applies the plan's rules to the answers, four times a day, so the Lab never waits long for its next test; anything off-plan goes back to the Inventor, never improvised. It works by checklists and decision tables and **decides the everyday cases itself**: keep or archive, retests, drafts coded wrong (it fixes them), testable leads from the free agents, "looks broken" items whose cause it can see. When rules conflict, the stricter reading wins; it never invents a statistic.

**Each run:** the day plan (build, read, next step, within the budget); the owner's findings; the inbox; the demo account; topics (only it writes them); when something new arrived for them, the archive and switches, worked.md's why, formation verdicts, the knowledge waiting room, topics; **one Sonnet task of TODO.md at the end**; the review and the journal.

---

## Keeper: keeps the Lab healthy (KEEPER.md)

**Vision** (owner, 2026-10-11): two cheap Haiku runs a day keep the Lab healthy, so the Executor's Sonnet runs are spent on building and deciding. The Keeper works by checklist and never decides research.

**Tasks, each run:** the owner's findings that are health; the Lab's health, its alone (KEEPER.md Task 1's list, `tradelab doctor`, with results/TESTS.md, the Lab's nightly full test run: a red test is the Keeper's small fix or an Opus task), fixed in the run by CLAUDE.md → Managing the VPS; up to 3 Haiku tasks (not PC only); the bookkeeping by rule (blocked tasks moved up, the knowledge waiting room's clear cases, the Lab digest the Executor starts from, candidates' tests, Waiting for the Lab, TODO.md tidy); the docs, CLAUDE.md and the prompts kept true after every change on `main` (facts only; a rule's meaning stays the owner's); a Last runs line and a short run note.

---

## Developer: the toughest builds (DEVELOPER.md)

**Vision** (owner, 2026-10-09): the hard, long builds no longer wait run after run. A clear head on one task: it reads only what the task needs (its text, its doc, the code it touches), not the knowledge, research or results. It designs first, builds like the surrounding code, and proves the task works (tests of the new behaviour and its edge cases, the full suite after shared code). Switched on by the owner on the nights the plan's usage is free.

**Each run:** the top item of PLAN.md → For the Developer; none → a sensible build of its own choice (TODO.md's Opus tasks, Later tasks whose blocker is gone, PLAN.md's directions and next improvements, a `high` audit item), never what the Inventor is building; nothing fits its role → Mode B: it invents new tools (small ones built or put in TODO.md, big ones IDEAS.md) and keeps up to three big developments, whole new subsystems (at most one new a run, never forced), in IDEAS.md → Big developments; the owner marks one `CHOSEN` and it becomes the Developer's build, part by part. **Every run, whatever the mode** (owner, 2026-10-15), it looks at how the team works and keeps at least one AI-team improvement waiting for the owner (IDEAS.md, `(the AI team)`) or queued (a TODO.md task starting `AI team.`); team changes are never self-approved. Too big → the first part that works on its own. It never takes a `· WORKING` slot or an unapproved big change.

---

## Researcher: writes "The Nature of Money" (RESEARCHER.md)

**Vision** (owner, 2026-10-12): the compendium is no longer a list of what worked (that is knowledge/worked.md now)
but a scientific report, **"The Nature of Money"**, explaining how the markets work; the app's profit is its proof.
The Researcher (Opus, effort medium, once a day at 06:00 Polish time) rewrites it every run: the market now (its own
assessment, dated, from what changed: the crowd's mood from the Fear & Greed indexes the Lab reads at 05:00,
results/SENTIMENT.md; the day's news the free agents fetch at 05:00, research/news/; our own results), then the
general laws, how the markets behave, and what works and what doesn't (from worked.md and failed.md). Every law gets
a test: a rule in under_test.md with a formation or job the Lab runs, or a line in PLAN.md → For the Developer when
the tool is missing. It decides no research and touches no strategies.

(The earlier Researcher, a Sonnet subagent for web research, was retired on 2026-10-03: the WebHarvester's free
agents do that, [FREE_RESEARCH.md](FREE_RESEARCH.md).)

## Formationer (Python tool, formerly the Patterner)

**Vision:** find out, honestly and on our data, whether formations really behave as claimed. Formations only. It's code, not an agent; the Researcher reviews its results and the Executor decides.

It runs as jobs in the Lab's research worker (0 tokens), **alternating with backfill** (one backfill cell, then one formation test). Code: `src/tradelab/formations/` (`step(root, data, cache, stop)` tests one formation per call; the rules are at the top of `formations/run.py`).

1. **Test described formations** (`formations/*.yaml`), on the **10 years before the holdout**:
   1. **Event study.** Every occurrence in the M1-built history, per symbol × timeframe (the `detect` runs in the strategy engine, inside the formation's session; a new occurrence of the same side counts only after the last one's horizon, so windows never overlap). **Each occurrence is the claim as a trade** (study 3, owner 2026-10-06): entry at the next bar's open, a 1-ATR stop, the `move_atr` target, closed at the horizon, in **R before costs** (a bar touching both is settled on its M1 minutes, as the backtester does; a minute touching both, or no M1: the stop. Study 4, 2026-10-06: study 3 counted every such bar as the stop, which on M30-H4 made volatile events lose on both sides and faked an oil 'reversal' at q 0.000). It is compared with **the same trade on baseline bars of the same track, side, local hour and volatility regime** (a placebo of random entries; costs cancel). Before, it measured the drift to the horizon's close in the bar's ATR, whose noise grew with the horizon: 16 of 19 formations sat in `needs_more_data` because no interval could ever get narrow enough to reject them. The baseline: (the ATR's tercile among the same hour's bars of the **previous 60 trading days**, earlier bars only: low / mid / high; I-013, 2026-10-01: the calendar-year tercile before it looked ahead. A verdict from an older study (`results.study_v` below the current one) is tested again after every untested formation, as a new test in the FDR total; a test that errored before any number, e.g. on a detector the Lab's code didn't have yet, is tried again once a day, last). The excess over the baseline is pooled over all tracks, with errors clustered by day.
   2. **Mini-backtest:** the claim as a trade (1-ATR stop, target at `move_atr`, closed at the horizon) through the backtester, **after costs**. It judges an edge from step 1; for every other formation with ≥ 100 occurrences it is a **screen** (no FDR test added): every formation shows what it earns after costs, which is what turning it into a strategy needs.
   3. **Claim warnings** (`spec.claim_warnings`, in the report): a horizon of more than 50 bars of a timeframe, or a target that baseline bars reach before the stop more than 60% of the time (the bounded trade then saturates and says little).

   The rules:
   - at least 100 occurrences, else `needs_more_data`
   - FDR (Benjamini–Hochberg, q = 0.10) across every test ever run (the evidence ledger's pool `formations`, which imported `data/formations/tests.jsonl`), with every formation not yet tested counted as p = 1: the gate `decide.formation` ([EVIDENCE.md](EVIDENCE.md); BH rather than online FDR because the formations are one batch)
   - an edge = passes FDR and points the claimed way; no edge and the 90% CI's top under 0.1R (`decide.formation_no_edge`) → `rejected`; no edge and the screen's trade surely losing after costs (90% CI below 0 on ≥ 100 trades, `decide.verdict_avoid`) → `rejected` ("doesn't pay"); otherwise `needs_more_data`; inconclusive on the full period, it gets one widened copy on more symbols and timeframes (`formations/<id>_wide.yaml`, formations/README.md → More data), and with nothing to widen `tradelab archive suggest` lists it under `watch_formations`: it becomes a strategy or leaves (EXECUTOR.md task 2, step 4)
   - an edge whose mini-backtest loses after costs → `rejected`; wins with its 90% CI above 0 on ≥ 100 trades (`decide.formation_trade`) → `confirmed`
   - **the cost-aware bracket** (I-015, owner 2026-10-02): an edge whose 1-ATR trade doesn't confirm is traded once more with a stop of 5 × its round-trip costs in ATR (1.5–4 ATR; not run when narrower than 1.5), fixed in advance, one extra test; the better verdict counts. A 1-ATR stop on M5 is often smaller than the costs (USDJPY gotobi: +0.60 ATR edge, −0.50R), so the claim, not the stop size, is tested. Verdicts from before it get only this extra backtest (`needs_bracket`), never a new event study (no FDR test added).
   - **a move against the claim** (the excess below 0, and the same events traded the other way beat their own baseline: `decide.formation` passes on that inverse sample, study 4; the same events, the same FDR trial, so nothing extra is counted; study 3 negated the excess, wrong for a bracket) → the formation is `rejected` ("moves the other way") and its **inverse**, the claim reversed, goes through the mini-backtest and `decide.formation_trade` like an edge; it is written as `formations/<id>_inverse.yaml` (source type `inverted`, status from its own verdict, report `results/formations/<id>_inverse.md`), never tested on its own, rewritten whenever the original is tested and retired (`rejected`) if a re-test no longer shows the move (owner, 2026-10-01: nas100_opex_pin, −0.99 ATR, q 0.066, was labelled "no edge")
   - the last 6 months are never read (the final check stays sealed)
   - results split by regime, side, track and the two halves of the period

   Status: `untested` → `testing` → `confirmed` / `rejected` / `needs_more_data`, written with `results:` into the formation's file. Reports go to `results/formations/<id>.md` and `results/formations/INDEX.md`, and the BRIEF's `FORMS` line counts them.
2. **Discover new formations** (PLAN.md direction 8, owner-approved 2026-10-09). **Part 1, the scan, is built** (`src/tradelab/formations/discover.py`): for each scan in `control/discover.yaml` (NAS100 H1 first) the knowledge lane takes the 10 years before the holdout, the 12-close paths (in ATR against the last close) that come before a move of 2 ATR over the next 6 bars (only bars after the path decide it; episodes, not bars), and clusters the up and the down paths apart with k-means on a fixed seed; each cluster is a candidate, **counted as one trial in the ledger's pool `formations` before any test** (p = 1 until tested; the same scan run again adds nothing). Numbers in `data/formations/discover/<scan>.json`, the table in `results/formations/discover/<scan>.md`: descriptive counts, never a verdict. **Part 2, the files, is built:** after each scan, every candidate with ≥ 100 members and a shape said in plain words (a tight range, a steady rise or fall, a rise then a drop, a fall then a rebound) is filed as `formations/discovered/<candidate id>.yaml` (`status: untested`, source type `discovered`, detected by the `shape` indicator within the candidate's radius, the claim the scan's move in its direction over its horizon) with its chart in `results/charts/<id>_shape.svg`. The Formationer tests it like any formation (the inverse too), and the ledger lets the trial counted ahead give way to that test, so a candidate counts once. A filed file is never rewritten; a rejected one is archived like any formation and never filed again. **Part 4, every symbol, is built:** `control/discover.yaml` lists the 16 symbols the Formationer uses on H1 and H4 (a line `{symbols: [..], tfs: [..]}` is every pair), and the scans are **paced** (`pace: verdicts`, the default): a scan that would count new trials starts only when no filed candidate is still untested or testing, one at a time in the file's order, so each scan's verdicts are in before the next one adds its ~10-24 trials to the BH m, and a line that stops paying can come out first (`pace: none` runs every due scan). `results/formations/discover/INDEX.md` (after each scan and each verdict on a discovered formation) lists every scan ever run, listed or not, what it counted in the ledger, what it filed and the verdicts read back, and the scans' share of the pool `formations`.

Our own trades (where strategies win or lose) are the **analyzer's** job. Its findings follow a life cycle: candidate → watching (judged only on new trades) → trusted (≥ 30 new trades) → accident (kept so it's never rediscovered). The Executor acts on trusted ones.

---

## How the AI connects to the Lab

The AI never touches the Trader or the Lab's processes; everything goes **through the private GitHub repo** ([GITHUB.md](GITHUB.md)). Every decision is a commit: visible and reversible.

- **Up:** the Lab publishes what it writes: `results/` (the brief every 4 hours, the nightly reports, `LAB.md`), formation verdicts, evolver versions, partner messages ([GITHUB.md §3](GITHUB.md#3-rules)).
- **Gate:** removed 2026-10-14 (owner: the routines used up the free GitHub Actions minutes); the routines run on their schedules, and nothing runs on GitHub Actions: every agent tests on its own machine (CLAUDE.md, Never).
- **Engine:** five Claude Code **routines** on the Pro subscription (cloud session credits first, until 2026-11-05): the Inventor on **Opus, effort medium** (23:00 UTC), the Executor on **Sonnet 5.5, effort medium** (01:00, 07:00, 12:00, 17:00 UTC), the Developer on **Opus, effort medium** (02:00, 14:00 UTC, switched on by the owner when the plan's usage is free), the Keeper on **Haiku 5.5** (22:00, 10:00 UTC) and the Researcher on **Sonnet 5.5** (04:00 UTC); summer time, each an hour later in UTC from 2026-10-25. No API key, **$0** paid usage, 8 to 10 runs a day.
- **Down:** each agent commits its work (code included, after its tests pass) and pushes straight to `main` (owner, 2026-10-05, 2026-10-09). The Trader picks up new code an hour after each run (07:07, 09:07, 11:07, 15:07, 17:07, 23:07 UTC) when it is idle ([DOCKER.md](DOCKER.md#the-trader-updates-itself)).
- **Apply:** the Lab pulls `main` every 5 minutes (its own unpushed commits replayed on top; a conflict changes nothing and is an alert), validates, and sends the settings to the Trader. A bad file is refused and reported. New `src/` restarts the Lab's workers on it ([GITHUB.md §5](GITHUB.md#5-cloud-sessions-and-the-lab)).
- **Guards:** the AI never sees `.env` and never edits `control/safety.yaml`.
- **The Lab runs 24/7 on the VPS** ([VPS.md](VPS.md)), so results arrive whether the PC is on or not. If the VPS Lab stops, the Trader keeps trading on its last settings and the Keeper's health check (KEEPER.md Task 1) reports it.

**From the phone:**
- the web panel through Tailscale
- the Claude app's **Code** tab: reply to a routine run, or start a session ("pause all gold strategies")
- **Run now** on the Executor routine
- `claude remote-control` on the PC for hands-on work

**Files that wire it up:**
- `CLAUDE.md`: every agent's manual ✅
- WebHarvester's `researcher.md` and the `harvester` service: the free research agents ([FREE_RESEARCH.md](FREE_RESEARCH.md)) ✅

- `agent/prompts/executor.md`, `inventor.md`, `developer.md`, `keeper.md` and `researcher.md`: the routines' prompts ("follow EXECUTOR.md" / "INVENTOR.md" / ...); the models and efforts are set on the routines' pages ✅ (T-09; the Inventor 2026-10-06; the Developer 2026-10-09)
- `src/tradelab/formations/`: the Formationer ✅ (T-08)

Switched on by the owner's steps in [GITHUB.md §4](GITHUB.md#4-the-routines-and-github).
