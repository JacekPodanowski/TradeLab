# The AI team

Who does what on TradeLab's thinking side, and how the AI connects to the Lab. Decided with the owner on 2026-09-29. Limits: [control/agents.yaml](../control/agents.yaml). The Manager's working instructions: [CLAUDE.md](../CLAUDE.md).

**One central AI: the Manager, the app's developer** (a routine every 6 h: [MANAGER.md](../MANAGER.md), its plan in [PLAN.md](../PLAN.md)). Web research runs on **free agents** (OpenCode's free models) that the Lab launches by itself in the WebHarvester repo: the Manager only sets their topics and reviews their results ([FREE_RESEARCH.md](FREE_RESEARCH.md); since 2026-10-03, the Researcher subagent is retired). The **Formationer is a Python tool**, not an agent.

**Core rule: Python does the work, AI makes the decisions.** Counting, testing and statistics are Python (0 tokens). The AI reads compact results, then decides, researches and writes.

## The team at a glance

| Who | Kind | Job |
|---|---|---|
| **Manager**, the CEO | **The one AI agent.** Opus, effort high | Decides everything. Reviews what research brings, keeps what's useful and **strips the rest**, applies new knowledge to our strategies, and writes the reports (partner messages only when the owner asks) |
| **Free research agents** (WebHarvester) | OpenCode free models, launched by the Lab one at a time ($0) | Research the Manager's topics (`research/topics.yaml`) on the web and write proposals; the Lab brings them to `research/inbox/free/`. Never decide |
| **Formationer** | Python tool in the Lab (not an agent) | Tests formations on 5 years of history and discovers new ones |
| Analyzer | Python (Lab) | Statistics, reports, and where our own strategies win or lose |
| Evolver | Python (Lab) | Bounded new versions under the statistics rules ([EVOLUTION.md](EVOLUTION.md)) |

```
             ┌──────────────── Manager (CEO) ─────────────────┐
             │ decides · curates · applies · reports          │
             └───▲──────────────┬─────────────────▲───────────┘
   summary +     │   research   │ accepted         │ BRIEF: results, findings,
   proposals     │   request    ▼ knowledge        │ formation results
          ┌──────┴─────┐   knowledge/  formations/  │
          │ Researcher │   strategies/ (new/vN)     │
          │ (subagent) │        │                   │
          └──────▲─────┘        ▼                   │
      reviews    │     Formationer (Python) ──► results/formations/
      results    └──────────────┘        Analyzer, Evolver (Python) ──┘
```

---

## Manager: the CEO

**Vision:** one decider with the whole picture. Research proposes; the Manager decides what enters our knowledge and what changes in trading. **We don't want to drown in noise.**

**Tasks:**

1. **Reviews and decisions.** A routine run every 6 hours (00:07, 06:07, 12:07, 18:07 UTC) following [MANAGER.md](../MANAGER.md): the owner's findings, the Lab's results, development, one new strategy a run, open TODO.md tasks. Portfolio decisions, research jobs, new versions. Details: [CLAUDE.md → Your tasks](../CLAUDE.md#your-tasks).
2. **Curates the knowledge base.** For every proposal from the Researcher (a lead, a compendium rule, a formation, a strategy idea), it decides:
   - **Keep:** it's specific, sourced, and usable by us (a filter, a strategy, a formation to test, or what not to trade).
   - **Merge:** it duplicates or refines an existing rule; fold it in and keep the stronger source.
   - **Drop:** vague, unusable, off-topic, already rejected, or unverifiable. One line in `research/dropped.jsonl` (fingerprint + reason), so it's never proposed again.

   It also prunes: rules our tests rejected are marked `rejected` (kept, one line, so they aren't re-added), stale leads are closed, and duplicates are merged. Every compendium file stays short.
3. **Applies new knowledge to what we already run.** For each accepted lead, rule or confirmed formation, it asks: **does this change how we see any of our strategies?** Can one be improved (a filter, an exit, a session, a symbol to drop, a timeframe)? The result is one of:
   - a new version request (validated, then backfilled)
   - an `optional_filter` experiment
   - a note in the strategy's `CHANGELOG.md`
   - "no impact" (logged in the daily note)
4. **Is skeptical about our own tools.** They're v1 and not yet researched. Each deep review, it challenges one or two of them (where could our results be flattering us?), keeps [research/TOOLS_AUDIT.md](../research/TOOLS_AUDIT.md) up to date, and works on the high-risk items first. Small fixes it makes right away (committed only after the tests pass); big ones go to IDEAS.md as `PROPOSED` ([CLAUDE.md → task E](../CLAUDE.md#e--make-our-tools-professional-skeptic-review-every-deep-review)).
5. **Commissions research.** It tells the Researcher what to look for, based on gaps: a losing strategy, an untested market, a formation that needs a source.
6. **Reports:** the run's review and journal note. Partner messages only when the owner asks ([COMMUNICATION.md](COMMUNICATION.md)).
7. Small, tested code fixes; bigger ones go to IDEAS.md.

**Limits:** the permissions table in [CLAUDE.md → Your options](../CLAUDE.md#your-options). It never computes statistics from raw trades.

---

## Researcher (retired 2026-10-03: the WebHarvester's free agents do this now, [FREE_RESEARCH.md](FREE_RESEARCH.md))

Kept for the history of what research is for; the agents' instructions are WebHarvester's `researcher.md`.

**Vision:** bring in real-life market knowledge we can use: **leads in general**, not only strategies. It works in its own context, so long papers never fill the Manager's. It **proposes, never decides**. **Model: Sonnet, effort high.** Reading and summarising papers doesn't need Opus, and Sonnet is lighter on the Pro limits. The Manager (**Opus, effort high**) makes the judgement calls on what the Researcher brings. Definition: `.claude/agents/researcher.md` with `model: sonnet` and `effort: high` in its frontmatter; tools: web search and fetch, reading, `tradelab validate`.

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
   - an edge = passes FDR and points the claimed way; no edge and the 90% CI's top under 0.1R (`decide.formation_no_edge`) → `rejected`; no edge and the screen's trade surely losing after costs (90% CI below 0 on ≥ 100 trades, `decide.verdict_avoid`) → `rejected` ("doesn't pay"); otherwise `needs_more_data`, and once that is inconclusive on the full period `tradelab archive suggest` lists it under `watch_formations`: it becomes a strategy or leaves (MANAGER.md task 1, step 6)
   - an edge whose mini-backtest loses after costs → `rejected`; wins with its 90% CI above 0 on ≥ 100 trades (`decide.formation_trade`) → `confirmed`
   - **the cost-aware bracket** (I-015, owner 2026-10-02): an edge whose 1-ATR trade doesn't confirm is traded once more with a stop of 5 × its round-trip costs in ATR (1.5–4 ATR; not run when narrower than 1.5), fixed in advance, one extra test; the better verdict counts. A 1-ATR stop on M5 is often smaller than the costs (USDJPY gotobi: +0.60 ATR edge, −0.50R), so the claim, not the stop size, is tested. Verdicts from before it get only this extra backtest (`needs_bracket`), never a new event study (no FDR test added).
   - **a move against the claim** (the excess below 0, and the same events traded the other way beat their own baseline: `decide.formation` passes on that inverse sample, study 4; the same events, the same FDR trial, so nothing extra is counted; study 3 negated the excess, wrong for a bracket) → the formation is `rejected` ("moves the other way") and its **inverse**, the claim reversed, goes through the mini-backtest and `decide.formation_trade` like an edge; it is written as `formations/<id>_inverse.yaml` (source type `inverted`, status from its own verdict, report `results/formations/<id>_inverse.md`), never tested on its own, rewritten whenever the original is tested and retired (`rejected`) if a re-test no longer shows the move (owner, 2026-10-01: nas100_opex_pin, −0.99 ATR, q 0.066, was labelled "no edge")
   - the last 6 months are never read (the final check stays sealed)
   - results split by regime, side, track and the two halves of the period

   Status: `untested` → `testing` → `confirmed` / `rejected` / `needs_more_data`, written with `results:` into the formation's file. Reports go to `results/formations/<id>.md` and `results/formations/INDEX.md`, and the BRIEF's `FORMS` line counts them.
2. **Discover new formations** (not built yet, [IDEAS.md → Ideas for later](../IDEAS.md#ideas-for-later)). It scans history for recurring shapes nobody described. Candidates go to `formations/discovered/` with example charts. The Researcher names them, the Manager decides whether to keep them, and they're tested under the same strict rules. Every candidate scanned counts toward the multiple-testing total.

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

  Otherwise it stops at zero tokens. **Off since 2026-10-05:** the routine runs on its schedule instead, every 6 hours at 00:07, 06:07, 12:07 and 18:07 UTC ([GITHUB.md §4](GITHUB.md)); the gate stays built but unused.
- **Engine:** a Claude Code **routine** running the Manager on **Opus, effort high**, on the Pro subscription (cloud session credits first, until 2026-11-05). No API key, **$0** paid usage, at most about 4 runs a day: a quiet day is 1 run.
- **Down:** the Manager commits its work (code included, after its tests pass) and pushes straight to `main` (owner, 2026-10-05). The Trader picks up new code an hour after each run (01:07, 07:07, 13:07, 19:07 UTC) when it is idle ([DOCKER.md](DOCKER.md#the-trader-updates-itself)).
- **Apply:** the Lab pulls `main` every 5 minutes (its own unpushed commits replayed on top; a conflict changes nothing and is an alert), validates, and sends the settings to the Trader. A bad file is refused and reported. New `src/` restarts the Lab's workers on it ([GITHUB.md §5](GITHUB.md#5-cloud-sessions-and-the-lab)).
- **Guards:** the AI never sees `.env` and never edits `control/safety.yaml`.
- **When the PC is off,** nothing is published and nothing fires. The Trader keeps trading on its last settings.

**From the phone:**
- the web panel through Tailscale
- the Claude app's **Code** tab: reply to a routine run, or start a session ("pause all gold strategies")
- **Run now** on the Manager routine
- `claude remote-control` on the PC for hands-on work

**Files that wire it up:**
- `CLAUDE.md`: the Manager's manual ✅
- WebHarvester's `researcher.md` and the `harvester` service: the free research agents ([FREE_RESEARCH.md](FREE_RESEARCH.md)) ✅

- `agent/prompts/manager.md`: the routine's prompt (read the brief, decide, curate, commit); the routine is set to Opus, effort high ✅ (T-09)
- `.github/workflows/brain-gate.yml` + `scripts/brain_gate.py`: the gate ✅ (T-09)
- `.github/workflows/auto-merge.yml` + `scripts/automerge_check.py`: merges the Manager's own changes once `ci` passes ✅ (T-09)
- `src/tradelab/formations/`: the Formationer ✅ (T-08)

Switched on by the owner's steps in [GITHUB.md §4](GITHUB.md#4-the-managers-routine-the-gate-and-auto-merge-t-09).
