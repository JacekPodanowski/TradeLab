# The AI team

Who does what on TradeLab's thinking side, and how the AI connects to the Lab. Decided with the owner on 2026-09-29, the team as it is since 2026-10-09. Limits: [control/agents.yaml](../control/agents.yaml). How the project works: [CLAUDE.md](../CLAUDE.md).

**Core rule: Python does the work, AI makes the decisions.** Counting, testing and statistics are Python (0 tokens): the Lab backfills, studies formations, runs jobs, evolves, archives and switches versions by itself. The AI reads compact results (results/SINCE.md first), then decides, invents and builds.

**Four Claude agents, each with one job** (owner, 2026-10-09; the Keeper since 2026-10-11):
- the **Manager** keeps the research flowing and makes the everyday decisions, once a day ([MANAGER.md](../MANAGER.md));
- the **Keeper** keeps the VPS Lab healthy between the Manager's runs and does the small tasks every agent leaves in TODO.md's Haiku slots ([KEEPER.md](../KEEPER.md));
- the **Inventor** invents strategies nobody publishes and develops the app ([INVENTOR.md](../INVENTOR.md), its plan in [PLAN.md](../PLAN.md));
- the **Developer** is the Inventor's dedicated builder: one tough build a run, finished and tested ([DEVELOPER.md](../DEVELOPER.md)).

Web research runs on **free agents** (OpenCode's free models) that the Lab launches by itself in the WebHarvester repo ([FREE_RESEARCH.md](FREE_RESEARCH.md)). The **Formationer**, the analyzer and the evolver are Python tools, not agents.

## The team at a glance

| Who | Kind | Job |
|---|---|---|
| **Keeper** | Claude Haiku 5.5, 08:00 and 16:00 UTC | The Lab's health, looked at and fixed (ops files, a restart, a small code fix); up to 3 tasks of TODO.md's Haiku slots; topics kept full; the owner's findings that are health. **Decides no research**: leaves it in PLAN.md → For the Manager |
| **Manager** | Claude Sonnet 5.5, effort medium, 23:00 UTC | The owner's findings, the Lab's health (after the Keeper's), the free agents' results turned into formations and strategies, what the Lab archived and switched, the knowledge waiting room, topics for the free agents, up to 3 Sonnet tasks of TODO.md. **Decides the everyday cases itself**; hands the Inventor only three kinds |
| **Inventor** | Claude Opus 5.5, effort medium, 00:00 and 17:00 UTC | Invents strategy families from our data and tools (4 to 10 a run), reads what they brought back, evolves the ones that work, develops what its inventions need, keeps PLAN.md, **ranks the toughest builds for the Developer** |
| **Developer** | Claude Opus 5.5, effort medium, 02:00 UTC, on the nights the owner switches it on | Takes the top build the Inventor marked (or, with none, a sensible one from TODO.md's Opus tasks and PLAN.md), finishes it and tests that it works; nothing fits → skips the run |
| **Free research agents** (WebHarvester) | OpenCode free models, launched by the Lab one at a time ($0) | Research the topics (`research/topics.yaml`) and write proposals with draft files; the Lab imports and tests the drafts. See only `brief/`. Never decide |
| **Formationer** | Python (Lab) | Tests formations against random bars, then a mini-backtest |
| Analyzer | Python (Lab) | Statistics, reports, and where our own strategies win or lose |
| Evolver | Python (Lab) | The climb: a family's best version evolved step by step on train, checked once on the last 3 years, a pick becomes a new version ([EVOLUTION.md](EVOLUTION.md) §4, results/EVOLUTIONS.md) |

## How they work together

**The day (UTC):** each run starts on what the one before pushed to `main`, so they never run at once.

```
00:00 Inventor   reads its inventions' results, invents and builds 4-10 strategies, marks tough builds ─┐
02:00 Developer  (when on) takes the top marked build, finishes and tests it                            │ PLAN.md
08:00 Keeper     health (fix, restart), up to 3 Haiku tasks, topics; decisions → For the Manager         │ TODO.md
16:00 Keeper     …                                                                                       │ main
17:00 Inventor   …                                                                                       │
23:00 Manager    the day's verdicts, the inbox, knowledge, formations → strategies, Sonnet tasks        ─┘
the Lab, all day: backfill, formations, jobs, evolver, imports, archive, version switches → results/ (SINCE.md)
the Trader: takes new code at 01:07, 07:07, 13:07, 19:07 when idle
```

**Who hands what to whom** (all through files on `main`):

| From → to | Where | What |
|---|---|---|
| Manager → Inventor | PLAN.md → For the Inventor | only three kinds: a tool that is wrong; a question about a working strategy (proven, a candidate, on the demo); code to build. Everything else the Manager decides (the stricter reading wins when rules conflict) |
| Inventor → Manager | PLAN.md → For the Manager | a Manager task it saw undone, or a handoff that was the Manager's to decide |
| Inventor → Developer | PLAN.md → For the Developer | the toughest builds, ranked; the Inventor keeps the thinking (what and why), the Developer does the building |
| Developer → Inventor | PLAN.md → For the Developer (end of list), Last runs | a tough task it met on the way; what it finished and how it was tested |
| Any agent → Keeper | TODO.md → a Haiku slot | small, well-specified tasks: a check once a result lands, a re-run, a small fix (what to do, what counts as passing); **PC only.** when it needs `ssh vps1`, for a Haiku session on the owner's PC |
| Keeper → Manager | PLAN.md → For the Manager | what it saw that needs a decision (a result, an inbox near its cap, a fault it couldn't fix) |
| Any agent → owner | TODO.md → For you, research/review.md, the phone (good news only) | decisions only the owner can make; each run's short review |
| Inventor, Manager, Keeper → free agents | research/topics.yaml | the Inventor's questions (`for: inventor`) on top; the Manager and the Keeper keep ≥ 5 waiting (the Keeper picks them from PLAN.md's directions and builds) |
| Lab → everyone | results/SINCE.md | what changed since each agent's last commit, and the decisions left for it |

**TODO.md's slots by model:** Haiku tasks are the Keeper's (PC only ones a session's on the owner's PC); Sonnet tasks are the Manager's when its run is quiet (or a session's); Opus tasks are the Developer's (or a session's); the Inventor's own work lives in PLAN.md. A slot marked `· WORKING` is never touched by anyone else.

**What none of them does:** read `.env`, change control/safety.yaml, control/agents.yaml or live mode, loosen a statistics rule, touch partner messages unless the owner asks (CLAUDE.md, Never).

---

## Manager: keeps the app healthy (MANAGER.md)

**Vision** (owner, 2026-10-06, 2026-10-09): a dependable caretaker on Sonnet, a strong model. It works by checklists and decision tables and **decides the everyday cases itself**: keep or archive, retests, drafts coded wrong (it fixes them), testable leads (it writes the formation or job), "looks broken" items whose cause it can see. When rules conflict, the stricter reading wins and the run note says why; it never invents a statistic. Only three kinds go to the Inventor (the table above).

**Tasks, each run:** the owner's findings; the Lab's health; the summary of what the Lab tested; the Lab's archive and version switches read, the why of each compendium entry written; formation verdicts into strategies; the knowledge waiting room emptied; the free inbox reviewed; at least 5 topics waiting; up to 3 Sonnet tasks when the run is quiet; the review and the journal.

---

## Keeper: keeps the Lab healthy between the Manager's runs (KEEPER.md)

**Vision** (owner, 2026-10-11): two cheap Haiku runs a day and one Sonnet Manager run beat two Sonnet runs: health is checked three times a day (08:00 catches a bad deploy after the Developer's push and the Trader's morning update), the Haiku slots get done without the owner starting sessions, and the decisions lose little by being made once a day on a full day of results. The Keeper works by checklist and never decides research.

**Tasks, each run:** the owner's findings that are health; the Lab's health (MANAGER.md Task 1's list, `tradelab doctor` once built), fixed in the run by CLAUDE.md → Managing the VPS; up to 3 Haiku tasks (not PC only); at least 5 topics waiting, chosen from PLAN.md; the bookkeeping by rule (blocked tasks moved up, the knowledge waiting room's clear cases, the Lab digest the Manager starts from, candidates' tests, Waiting for the Lab, TODO.md tidy); the docs, CLAUDE.md and the prompts kept true after every change on `main` (facts only; a rule's meaning stays the owner's); a Last runs line and a short run note. Every agent leaves it the checks after time and the simple tasks that can wait (CLAUDE.md → Who works here).

---

## Inventor: invents what nobody publishes (INVENTOR.md)

**Vision** (owner, 2026-10-06): public strategies mostly don't work (published edges are traded away or were fitted to the past; ours from the web failed after costs, knowledge/failed.md), so the edge must come from our own data, tools and reasoning. **The app is its playground**: new detectors, research jobs, many variants; the statistics rules are what make a find real, so they never bend.

**Tasks, each run:** read what its inventions brought back and decide the next step for each; evolve what works; invent (the hypothesis and mechanism first, in PLAN.md → Inventions) and build 4 to 10 new strategies a run plus formations and research jobs; develop what the inventions need now (small and medium); **delegate the toughest builds** (a direction's next part, a big tool, a `high` audit fix, an approved idea) to the Developer, ranked in PLAN.md → For the Developer. It doesn't do the Manager's tasks.

---

## Developer: the Inventor's dedicated builder (DEVELOPER.md)

**Vision** (owner, 2026-10-09): the hard, long builds no longer wait run after run. A clear head on one task: it reads only what the task needs (its text, its doc, the code it touches), not the knowledge, research or results. It designs first, builds like the surrounding code, and proves the task works (tests of the new behaviour and its edge cases, the full suite after shared code). Switched on by the owner on the nights the plan's usage is free.

**Each run:** the top item of PLAN.md → For the Developer; none → a sensible build of its own choice (TODO.md's Opus tasks, Later tasks whose blocker is gone, PLAN.md's directions and next improvements, a `high` audit item), never what the Inventor is building; nothing fits its role → the run is skipped. Too big → the first part that works on its own. It never takes a `· WORKING` slot or an unapproved big change.

---

## Researcher (retired 2026-10-03: the WebHarvester's free agents do this now, [FREE_RESEARCH.md](FREE_RESEARCH.md))

Kept for the history of what research is for; the agents' instructions are WebHarvester's `researcher.md`.

**Vision:** bring in real-life market knowledge we can use: **leads in general**, not only strategies. It works in its own context, so long papers never fill the Manager's. It **proposes, never decides**. **Model: Sonnet, effort medium.** Reading and summarising papers doesn't need Opus, and Sonnet is lighter on the Pro limits. The Manager (**Opus, effort medium**) makes the judgement calls on what the Researcher brings. Definition: `.claude/agents/researcher.md` with `model: sonnet` and `effort: high` in its frontmatter; tools: web search and fetch, reading, `tradelab validate`.

**Sources: anything useful.**
- Scientific and economic papers (SSRN, arXiv q-fin, NBER, central banks, BIS), market-structure studies, books.
- Practitioner material: forums, blogs, GitHub backtests, prop-firm notes.

Short documents are preferred; for long ones, only the relevant sections. Keep **links and summaries only**, never PDF files.

**How it hands over:** it writes its proposals, already in their final formats, to `research/inbox/<date>-<nn>.md` (≤ 150 lines), and returns a summary of at most 10 lines. The Manager decides keep / merge / drop per item without re-reading the sources, then deletes the inbox file. The Researcher writes nothing else, apart from one line per lead in `research/leads.jsonl`, and runs only `tradelab validate`. Prompt: [.claude/agents/researcher.md](../.claude/agents/researcher.md).

**What it proposes** (every item says which of our strategies it affects):
1. **Leads:** source, citation, the idea in 1–3 lines, why it may still work, and **which of our strategies it could affect, and how**.
2. **Compendium rule proposals** for `knowledge/`: rule, applies to, source, evidence, use ([knowledge/README.md](../knowledge/README.md)).
3. **Formation proposals** for `formations/`: a detectable definition and a claim ([formations/README.md](../formations/README.md)).
4. **Its review of the Formationer's results:** which formations look confirmed or rejected, what the discovered shapes are (a name and a description), and what to test next.
5. **Strategy ideas:** at most 2 a week, built only on confirmed formations, evidenced rules or trusted analyzer findings. Each comes as a validated TSF file with `meta.origin: invented`, a hypothesis and links to its evidence. It checks `strategies/_graveyard.md` first.

**Trading bots.** About 70% of trading is automated, so their footprints are part of the market. Focus:
- **Execution footprints:** VWAP/TWAP slicing, fixings and closing flows (the 16:00 London FX fix, index closes), month- and quarter-end rebalancing.
- **Stop hunts and liquidity:** round numbers, previous highs and lows, stop clusters swept and reversed, spread spikes at opens.
- **Momentum and trend-following bots:** CTA and trend algos after breakouts, volatility-targeting funds cutting risk after spikes.

News and latency algos are out of reach (speed). They're recorded only as what **not** to trade.

**When:** the Manager calls it, at most once a day, and not when more than 6 leads or formations are still untested. Per call: up to 3 items, **or** strategy work.

**Kick-off (one time, in sessions with the owner):** about **30 well-known formations** and about **10 core compendium topics**, including the three bot areas. The Manager curates the result like any other research.

---

## Formationer (Python tool, formerly the Patterner)

**Vision:** find out, honestly and on our data, whether formations really behave as claimed. Formations only. It's code, not an agent; the Researcher reviews its results and the Manager decides.

It runs as jobs in the Lab's research worker (0 tokens), **alternating with backfill** (one backfill cell, then one formation test). Code: `src/tradelab/formations/` (`step(root, data, cache, stop)` tests one formation per call; the rules are at the top of `formations/run.py`).

1. **Test described formations** (`formations/*.yaml`), on the **10 years before the holdout**:
   1. **Event study.** Every occurrence in the M1-built history, per symbol × timeframe (the `detect` runs in the strategy engine, inside the formation's session; a new occurrence of the same side counts only after the last one's horizon, so windows never overlap). **Each occurrence is the claim as a trade** (study 3, owner 2026-10-06): entry at the next bar's open, a 1-ATR stop, the `move_atr` target, closed at the horizon, in **R before costs** (a bar touching both is settled on its M1 minutes, as the backtester does; a minute touching both, or no M1: the stop. Study 4, 2026-10-06: study 3 counted every such bar as the stop, which on M30-H4 made volatile events lose on both sides and faked an oil 'reversal' at q 0.000). It is compared with **the same trade on baseline bars of the same track, side, local hour and volatility regime** (a placebo of random entries; costs cancel). Before, it measured the drift to the horizon's close in the bar's ATR, whose noise grew with the horizon: 16 of 19 formations sat in `needs_more_data` because no interval could ever get narrow enough to reject them. The baseline: (the ATR's tercile among the same hour's bars of the **previous 60 trading days**, earlier bars only: low / mid / high; I-013, 2026-10-01: the calendar-year tercile before it looked ahead. A verdict from an older study (`results.study_v` below the current one) is tested again after every untested formation, as a new test in the FDR total; a test that errored before any number, e.g. on a detector the Lab's code didn't have yet, is tried again once a day, last). The excess over the baseline is pooled over all tracks, with errors clustered by day.
   2. **Mini-backtest:** the claim as a trade (1-ATR stop, target at `move_atr`, closed at the horizon) through the backtester, **after costs**. It judges an edge from step 1; for every other formation with ≥ 100 occurrences it is a **screen** (no FDR test added): every formation shows what it earns after costs, which is what turning it into a strategy needs.
   3. **Claim warnings** (`spec.claim_warnings`, in the report): a horizon of more than 50 bars of a timeframe, or a target that baseline bars reach before the stop more than 60% of the time (the bounded trade then saturates and says little).

   The rules:
   - at least 100 occurrences, else `needs_more_data`
   - FDR (Benjamini–Hochberg, q = 0.10) across every test ever run (the evidence ledger's pool `formations`, which imported `data/formations/tests.jsonl`), with every formation not yet tested counted as p = 1: the gate `decide.formation` ([EVIDENCE.md](EVIDENCE.md); BH rather than online FDR because the formations are one batch)
   - an edge = passes FDR and points the claimed way; no edge and the 90% CI's top under 0.1R (`decide.formation_no_edge`) → `rejected`; no edge and the screen's trade surely losing after costs (90% CI below 0 on ≥ 100 trades, `decide.verdict_avoid`) → `rejected` ("doesn't pay"); otherwise `needs_more_data`; inconclusive on the full period, it gets one widened copy on more symbols and timeframes (`formations/<id>_wide.yaml`, formations/README.md → More data), and with nothing to widen `tradelab archive suggest` lists it under `watch_formations`: it becomes a strategy or leaves (MANAGER.md task 2, step 4)
   - an edge whose mini-backtest loses after costs → `rejected`; wins with its 90% CI above 0 on ≥ 100 trades (`decide.formation_trade`) → `confirmed`
   - **the cost-aware bracket** (I-015, owner 2026-10-02): an edge whose 1-ATR trade doesn't confirm is traded once more with a stop of 5 × its round-trip costs in ATR (1.5–4 ATR; not run when narrower than 1.5), fixed in advance, one extra test; the better verdict counts. A 1-ATR stop on M5 is often smaller than the costs (USDJPY gotobi: +0.60 ATR edge, −0.50R), so the claim, not the stop size, is tested. Verdicts from before it get only this extra backtest (`needs_bracket`), never a new event study (no FDR test added).
   - **a move against the claim** (the excess below 0, and the same events traded the other way beat their own baseline: `decide.formation` passes on that inverse sample, study 4; the same events, the same FDR trial, so nothing extra is counted; study 3 negated the excess, wrong for a bracket) → the formation is `rejected` ("moves the other way") and its **inverse**, the claim reversed, goes through the mini-backtest and `decide.formation_trade` like an edge; it is written as `formations/<id>_inverse.yaml` (source type `inverted`, status from its own verdict, report `results/formations/<id>_inverse.md`), never tested on its own, rewritten whenever the original is tested and retired (`rejected`) if a re-test no longer shows the move (owner, 2026-10-01: nas100_opex_pin, −0.99 ATR, q 0.066, was labelled "no edge")
   - the last 6 months are never read (the final check stays sealed)
   - results split by regime, side, track and the two halves of the period

   Status: `untested` → `testing` → `confirmed` / `rejected` / `needs_more_data`, written with `results:` into the formation's file. Reports go to `results/formations/<id>.md` and `results/formations/INDEX.md`, and the BRIEF's `FORMS` line counts them.
2. **Discover new formations** (PLAN.md direction 8, owner-approved 2026-10-09). **Part 1, the scan, is built** (`src/tradelab/formations/discover.py`): for each scan in `control/discover.yaml` (NAS100 H1 first) the knowledge lane takes the 10 years before the holdout, the 12-close paths (in ATR against the last close) that come before a move of 2 ATR over the next 6 bars (only bars after the path decide it; episodes, not bars), and clusters the up and the down paths apart with k-means on a fixed seed; each cluster is a candidate, **counted as one trial in the ledger's pool `formations` before any test** (p = 1 until tested; the same scan run again adds nothing). Numbers in `data/formations/discover/<scan>.json`, the table in `results/formations/discover/<scan>.md`: descriptive counts, never a verdict. **Part 2, the files, is built:** after each scan, every candidate with ≥ 100 members and a shape said in plain words (a tight range, a steady rise or fall, a rise then a drop, a fall then a rebound) is filed as `formations/discovered/<candidate id>.yaml` (`status: untested`, source type `discovered`, detected by the `shape` indicator within the candidate's radius, the claim the scan's move in its direction over its horizon) with its chart in `results/charts/<id>_shape.svg`. The Formationer tests it like any formation (the inverse too), and the ledger lets the trial counted ahead give way to that test, so a candidate counts once. A filed file is never rewritten; a rejected one is archived like any formation and never filed again. Still to come: the other symbols and timeframes (part 4), once the first verdicts are in.

Our own trades (where strategies win or lose) are the **analyzer's** job. Its findings follow a life cycle: candidate → watching (judged only on new trades) → trusted (≥ 30 new trades) → accident (kept so it's never rediscovered). The Manager acts on trusted ones.

---

## How the AI connects to the Lab

The AI never touches the Trader or the Lab's processes; everything goes **through the private GitHub repo** ([GITHUB.md](GITHUB.md)). Every decision is a commit: visible and reversible.

- **Up:** the Lab publishes what it writes: `results/` (the brief every 4 hours, the nightly reports, `LAB.md`), formation verdicts, evolver versions, partner messages ([GITHUB.md §3](GITHUB.md#3-rules)).
- **Gate (GitHub Actions, free):** on every push to `results/`, a check reads the brief's `NEEDS_ACTION` / wake lines. It wakes the Manager only for a real reason:
  - `NEEDS_ACTION`
  - a newly trusted finding or a confirmed formation
  - a partner reply
  - a drawdown alert
  - an empty research queue

  Otherwise it stops at zero tokens. **Off since 2026-10-05:** the routines run on their schedules instead (the Inventor at 00:00 and 17:00, the Developer at 02:00 when on, the Keeper at 08:00 and 16:00, the Manager at 23:00 UTC; [GITHUB.md §4](GITHUB.md)); the gate stays built but unused.
- **Engine:** four Claude Code **routines** on the Pro subscription (cloud session credits first, until 2026-11-05): the Inventor on **Opus, effort medium** (00:00, 17:00 UTC), the Developer on **Opus, effort medium** (02:00 UTC, switched on by the owner when the plan's usage is free) the Keeper on **Haiku 5.5** (08:00, 16:00 UTC) and the Manager on **Sonnet 5.5, effort medium** (23:00 UTC). No API key, **$0** paid usage, 5 or 6 runs a day.
- **Down:** each agent commits its work (code included, after its tests pass) and pushes straight to `main` (owner, 2026-10-05, 2026-10-09). The Trader picks up new code an hour after each run (01:07, 07:07, 13:07, 19:07 UTC) when it is idle ([DOCKER.md](DOCKER.md#the-trader-updates-itself)).
- **Apply:** the Lab pulls `main` every 5 minutes (its own unpushed commits replayed on top; a conflict changes nothing and is an alert), validates, and sends the settings to the Trader. A bad file is refused and reported. New `src/` restarts the Lab's workers on it ([GITHUB.md §5](GITHUB.md#5-cloud-sessions-and-the-lab)).
- **Guards:** the AI never sees `.env` and never edits `control/safety.yaml`.
- **The Lab runs 24/7 on the VPS** ([VPS.md](VPS.md)), so results arrive whether the PC is on or not. If the VPS Lab stops, the Trader keeps trading on its last settings and the Manager's health check (MANAGER.md Task 1) reports it.

**From the phone:**
- the web panel through Tailscale
- the Claude app's **Code** tab: reply to a routine run, or start a session ("pause all gold strategies")
- **Run now** on the Manager routine
- `claude remote-control` on the PC for hands-on work

**Files that wire it up:**
- `CLAUDE.md`: every agent's manual ✅
- WebHarvester's `researcher.md` and the `harvester` service: the free research agents ([FREE_RESEARCH.md](FREE_RESEARCH.md)) ✅

- `agent/prompts/manager.md`, `inventor.md` and `developer.md`: the routines' prompts ("follow MANAGER.md" / "INVENTOR.md" / "DEVELOPER.md"); the models and efforts are set on the routines' pages ✅ (T-09; the Inventor 2026-10-06; the Developer 2026-10-09)
- `.github/workflows/brain-gate.yml` + `scripts/brain_gate.py`: the gate ✅ (T-09)
- `.github/workflows/auto-merge.yml` + `scripts/automerge_check.py`: merges the Manager's own changes once `ci` passes ✅ (T-09)
- `src/tradelab/formations/`: the Formationer ✅ (T-08)

Switched on by the owner's steps in [GITHUB.md §4](GITHUB.md#4-the-managers-routine-the-gate-and-auto-merge-t-09).
