# TradeLab: what's left

**Names:** the **Trader** is the deployable trading bot; the **Lab** is the powerful local unit that runs analysis and research (README, "The two parts"). How everything built so far works: [README](README.md), [docs/DOCKER.md](docs/DOCKER.md), [docs/BROKER_SETUP.md](docs/BROKER_SETUP.md), [docs/FRONTEND.md](docs/FRONTEND.md). The AI side (reviews, subagents) is in [docs/AI_Brain.md](docs/AI_Brain.md); messages to the partner project are in [docs/COMMUNICATION.md](docs/COMMUNICATION.md) and [z_inbox/](z_inbox/README.md).

## In progress (from the 2026-09-29 Q&A)

You picked these to do now. ✅ done · 🔨 being built · ⏳ waiting for you.

| Task | Status |
|---|---|
| Deals looked up per position (`deals_for_position`, cTrader `2179/2180`), with a day-boundary test | ✅ |
| Bar cache on M1: only M1 is downloaded (one file per month), every timeframe built from it | ✅ |
| Strategy engine core (`src/tradelab/strategy/`): TSF 1.1 loader and validator (`tradelab validate`), expression compiler (float64, three-valued logic, allow-list), 22 built-in indicators, per-track engine with stages / scores / states, `mirror_of`, `examples`, `requirements`, rounding and management invariants. All 11 library files validate, mirror test included | 🔨 tests being finished |
| Docs for the engine: STRATEGY_FORMAT.md → TSF 1.1 | 🔨 next |
| GitHub link: the Lab pushes `results/`, pulls `control/` (code + a token guide). The repo exists (`origin`), no token yet; nothing is pushed until you paste `GIT_TOKEN` | 🔨 next |
| `control/agents.yaml` with your answers, and a full `CLAUDE.md` for the Manager; README trimmed, details moved to topic docs | 🔨 next |
| Create a GitHub token and paste it into `.env` (`GIT_TOKEN`) | ⏳ you, after the guide |

Skipped for now (your answer): phone alerts, automatic takeover (until there is a VPS), subagent files (the Manager's partner duties go in `CLAUDE.md` instead).

## Next steps

| # | Step | Who |
|---|---|---|
| 1 | Get the access and refresh tokens from the app's Playground (choose **"Access your accounts and trade"**, tick both demos) and paste them into `.env` as `CTRADER_ACCESS_TOKEN` / `CTRADER_REFRESH_TOKEN` ([docs/BROKER_SETUP.md](docs/BROKER_SETUP.md), step 4). The client ID, secret and account IDs are already in | you |
| 2 | Restart the Trader: `docker compose -f deploy/trader/compose.yml up -d`. The panel's Trader page should show TRADING with the broker connected | you |
| 3 | `tradelab broker check`, `broker accounts` (confirm the account IDs), `broker symbols icmarkets --fix` and `pepperstone --fix` | AI |
| 4 | Live tests on the IC Markets demo: `pytest tests/live -m live`, then `-m live_trading` | AI |
| 5 | Research starts backfilling by itself (bars through the Trader); check `results/BACKFILL.md` fills with cached data | automatic, AI checks |

## Not built yet

| Item | Where it's described |
|---|---|
| Strategy engine, execution (risk, executor, position manager, reconciler), the journal of decisions and orders inside the Trader | README §13 Phase 1 |
| Analyzer, reports, `results/`, git publishing; the panel's Overview / Strategies / Trades / Agent / Health / Review pages fill from it | README §13 Phase 2 |
| Backtest engine (backfill waits for it), evolver, research jobs (`control/jobs`), AI agent workflows | README §13 Phase 3 |
| Automatic takeover when the VPS is offline for 15 min (the manual `tradelab trader takeover` exists) | docs/DOCKER.md |
| Alerts to your phone (today they go to the panel's Trader page and `data/lab/alerts.jsonl`) | AI_Brain.md (`NEEDS_YOU`) |
| Backfill results as rows in the Lab's database (today: JSON files + `results/BACKFILL.md`) | with the analyzer |

## Decided from the partner's reply (2026-09-29)

You decided these in a Q&A after reading [COLLABORATION_RESPONSE.md](COLLABORATION_RESPONSE.md). They shape the engine, so build them with it, not after. Why each one matters: the partner overview in [z_inbox/README.md](z_inbox/README.md). What we told the partner: [z_inbox/TL-2026-09-29-01.md](z_inbox/TL-2026-09-29-01.md) #7–#9.

| Area | Decision | Built with |
|---|---|---|
| TSF 1.1: safety | `evaluation` (closed bars by default, intrabar only by opt-in), `rounding` (TP away from entry, R:R with a tolerance), `close.manage` with engine-enforced invariants (TP only on the profit side, SL only tightens) | strategy engine (Phase 1) |
| TSF 1.1: diagnostics | `stages` (first failing stage = journaled reason), `score`/`grades`, `states`: all three | strategy engine (Phase 1) |
| TSF 1.1: tests | `examples` (golden tests), `mirror_of` + automatic mirror test, `requirements` (missing data rejects the track) | validator |
| TSF 1.1: reserved | `legs` and `fn: model`: the validator rejects them with "not supported yet" | validator |
| Shadow trades | Record `static_bracket` and `no_manage` for every trade from day one, on M1 bars | journal + analyzer |
| Cost model | One per symbol (spread, commission, slippage), shared by backtest and live; the Trader's recorded spreads replace the estimates | backtest engine + executor |
| Evidence rule | The evolver acts only when the standard error shows the difference we care about, and never below **100 trades**. The fit table (`FAV`/`AVOID`) uses the same rule | evolver + analyzer |
| Multiple testing | Count every variant ever tried; FDR across the whole search; the last **6 months** are a holdout the evolver never sees | evolver |
| Analysis | Regime tag on every result; episodes as the unit with day-clustered CIs; uptime journal ("not evaluated" ≠ "rejected") | analyzer + Trader journal |
| Bar data ✅ | **M1 is the base**: download only M1 (≈ 300 MB for 5 years × ~10 symbols) and build every timeframe from it. SL/TP order inside a bar is settled with M1, and the stop goes first when a minute touches both; count those cases. No historical ticks; the Trader records live ticks and spreads from now on. The bar cache changes from per-timeframe downloads to M1 + aggregation | bar cache (before the backtest engine) |
| Reconciler ✅ (the lookup) | Look deals up per position (`positionId`), not by time window; add a day-boundary test | execution (Phase 1) |
| Expression compiler | One numeric type (float64), plain `bool` at the boundary, property and mirror tests | strategy engine (Phase 1) |
| Partner | Help port their `mtf_pullback_xau` once the validator runs TSF 1.1; share our solutions as descriptions, code only on request; messages by hand for now | when their file arrives |

## AI brain

Moved here from [docs/AI_Brain.md](docs/AI_Brain.md), which keeps the design (sections B1–B9). Nothing of it is built yet.

**Your answers (2026-09-29):**

| # | Question | Answer |
|---|---|---|
| Q1 | Which credits? | **Cloud session credits**: $100 included, applied automatically to cloud sessions, expire **2026-11-05**; after that the plan's usage applies. No purchased usage credits, no API credits → no API-key path |
| Q2 | Claude plan | **Pro** → at most about 4 AI runs a day |
| Q3 | Messages by a shared repo? | By hand for now; propose the shared repo later |
| Q4 | What may the Manager do without asking (demo)? | Start, pause and prune strategies, run research, draft partner messages, **and small, tested code fixes** in agent-writable paths. Foundation code, `safety.yaml`, live mode and sending messages need you |
| Q5 | Paid AI budget beyond the subscription | **$0** |

**Build order:**

| # | Step | Needs | Who |
|---|---|---|---|
| 1 | Answer Q1–Q5 ✅ | | you |
| 2 | Send the first partner message [z_inbox/TL-2026-09-29-01.md](z_inbox/TL-2026-09-29-01.md) (read it first; item #7 says what we plan to adopt) and paste the reply back | | you |
| 3 | Private GitHub repo + first push (`GIT_REMOTE`, `GIT_TOKEN` in `.env`); the Lab pushes `results/` and pulls `control/` | | you + AI |
| 4 | B1 gate + auto-merge workflows, the Manager routine, phone alerts | 3 | AI |
| 5 | B8 rules (sandwich rule, twice = automate, monthly meta-review) in `CLAUDE.md`; `control/agents.yaml` (B6) | 4 | AI |
| 6 | Patterner (B5) | a few hundred demo trades | AI |
| 7 | Researcher, then Inventor (`.claude/agents/`, B9) | 4, 6 | AI |
| 8 | ~~B3 API-key path~~: not needed (Q1: no API credits) | | |
| 9 | Partner-message automation: `tradelab partner draft` / `receive`, secret scan (B7) | when doing it by hand gets tedious | AI |

## Later

- When you rent the VPS: [docs/DOCKER.md → Move the Trader to a VPS](docs/DOCKER.md#move-the-trader-to-a-vps). The VPS Trader needs its **own** token pair (a second Playground authorisation).
