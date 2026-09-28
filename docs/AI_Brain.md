# TradeLab AI Brain: system design proposal

Status: **proposal.** T4 (git as the link) is **approved**; the rest waits for the answers in §0. Date: 2026-09-28. Platform tasks (brokers, light image, research mode) are in [TASKS.md](TASKS.md).

The brain is everything that thinks about the results: the scheduled reviews, the AI subagents, the Python workers that feed them, and the talks with the partner project.

**Core rule: Python does the work, AI makes the decisions.**

---

## 0. Open questions

| # | Question | Why it matters | Default if unanswered |
|---|---|---|---|
| Q1 | Your "$100 cloud credits": **claude.ai usage credits** or **Anthropic Console API credits**? | Routines (subscription) vs an API key | claude.ai usage credits → routines, credits as overflow |
| Q2 | Claude plan: Pro or Max? | Routines have a daily run cap per plan | Pro → at most about 4 AI runs a day |
| Q3 | How do you swap files with the partner now, and would they accept a shared private repo later? | Transport for the letters (B7) | Copy-paste `.md` now, shared repo later |
| Q4 | What may the Manager do on the demo account **without asking**? | Speed vs control | Start, pause and prune strategies, run research, reply to the partner. Code, `safety.yaml` and live mode always need you |
| Q5 | Monthly AI budget ceiling? | Caps in `control/agents.yaml` | Stay inside the subscription; max $20/month of credits |

---

## 1. System design

```
            PC or VPS (Docker)                          GitHub (private repo)                  Claude (cloud)
 ┌──────────────────────────────────┐          ┌──────────────────────────────┐        ┌───────────────────────────┐
 │ bot / research worker (Python)   │  push    │ results/  BRIEF, SUMMARY,    │ fires  │ Manager routine            │
 │  • trades, journals              │ ───────▶ │   PATTERNS, MANAGER_BRIEF    │ ─────▶ │  reads MANAGER_BRIEF       │
 │  • Patterner, stats, reports     │          │ GitHub Actions: gate checks  │        │  calls subagents:          │
 │  • builds the briefs (0 tokens)  │          │   "does this need a brain?"  │        │   Researcher, Inventor,    │
 │                                  │  pull    │                              │  PR /  │   Partner writer           │
 │  applies control/ decisions      │ ◀─────── │ control/, strategies/,       │ commit │  commits decisions,        │
 │  validates before applying       │  5 min   │ research/, partners/, IDEAS  │ ◀───── │  daily note, NEEDS_YOU     │
 └──────────────────────────────────┘          └──────────────────────────────┘        └───────────────────────────┘
          ▲ phone: dashboard (Tailscale), alerts (ntfy/Telegram)        ▲ phone: Claude app → Code tab (runs, replies, Run now)
```

The whole design runs through the repo:
- No open ports, and the AI never touches the live process.
- It survives the PC sleeping.
- Every decision is a commit, so it is visible and reversible.
- It works unchanged when the bot moves from the PC to the VPS.

---

## B1 · The link: git commits + GitHub Actions ✅ approved

**Task.** Cloud AI sessions can't run Docker and can't reach the PC. How does the AI see the app and act on it?

**Design.**

**Up (bot → AI).** After each 4-hour brief and each nightly analysis, the bot commits and pushes `results/` (the compact files only, never raw data).

**Gate (GitHub Actions, free minutes).** A workflow runs on every push that changes `results/`. It reads the `NEEDS_ACTION` / wake lines of the brief and decides whether a brain is needed. If not, it stops at zero tokens. If yes, it wakes the Manager: it fires the routine's API endpoint (routine token as a repo secret), or it runs `claude-code-action` when the API-key path is used (B3).

**Down (AI → bot).** The AI pushes a `claude/…` branch and opens a PR. An Actions workflow **auto-merges** PRs that only touch `control/` (except `safety.yaml`), `research/`, `IDEAS.md` or `partners/`, after `tradelab validate` passes. PRs touching code, `strategies/*` Python blocks, docs or Docker wait for you.

**Apply.** The bot pulls every 5 minutes, validates again and applies. A bad file is refused and reported in the next brief.

**Guards:**
- CODEOWNERS on `control/safety.yaml`, plus a CI check that fails any agent change to it.
- The AI never sees `.env`.

**Fallback.** When the PC is off, nothing is pushed, so nothing fires. The next brief catches up.

---

## B2 · The 4-hour review trigger

**Task.** A review every 4 hours, token-efficient, preferably in the cloud.

**Facts:**
- Claude Code **routines** run in the cloud on a schedule, an API call or GitHub events; the minimum interval is 1 hour.
- They use your **subscription** plus a **daily run cap**, and usage credits cover runs past the cap.
- **Cloud and local sessions share the same subscription limits.** The cloud isn't a separate budget; only credits add to it.

**Design: gate first, brain only when needed.**
- Every 4 hours, **Python builds the brief** at no cost, and the gate (B1) wakes the Manager only for a real reason: `NEEDS_ACTION`, a new trusted pattern, a partner letter, a drawdown alert, an empty research queue, or a strategy retired.
- **One scheduled deep review a day** (around 00:07; a few minutes past the hour avoids late starts).
- On a quiet day that means **1 AI run**; on a busy day at most `max_runs_per_day` (default 4).

---

## B3 · Claude Code routine vs an API key

**Task.** Can it run with an API key instead of as a Claude Code agent?

**Design: both, each where it is cheapest.**

| Job | Engine | Why |
|---|---|---|
| Open-ended: Manager, Researcher, Inventor (read the repo, search the web, write files, open PRs) | **Claude Code routine** (subscription) | Tools, git and web search built in; no per-token bill |
| Narrow, fixed shape: summarise a pattern table, classify a partner letter, fill a TSF template | **Direct API call from Python** (`anthropic` SDK, Haiku 4.5 / Sonnet 5) | A few thousand tokens. A Claude Code session costs about 20k tokens before doing anything |
| Fallback when routines are capped or off | **GitHub Actions + `claude-code-action`** with `ANTHROPIC_API_KEY` | The same prompts, paid per token |

- All AI calls go through `src/tradelab/ai/`, which logs every call to `results/ai_usage.csv` (who, why, tokens, cost).
- The API-key path is switched on only if Q1 = Console API credits.

---

## B4 · Remote control from the phone

**Task.** You want control through the Claude phone app.

| Level | How | For |
|---|---|---|
| Read | **Dashboard via Tailscale** (private network, no login needed); **alerts** from the bot via ntfy or Telegram (fills, kill-switch, "AI needs you") | Every day |
| Command | Claude app → **Code** tab: reply in any routine run, or start a cloud session on the repo ("pause all gold strategies"). The AI commits a `control/` change, and the bot applies it within 5 min | Most steering |
| Trigger now | **Run now** on the Manager routine, with optional text | An extra review |
| Hands on the machine | `claude remote-control` (or `/rc` in VS Code) on the PC, opened from the app. It has full Docker access; the PC must be on | Debugging; backup |

The research schedule can also be changed from the phone through the dashboard's Research page ([TASKS.md Task 6](TASKS.md#task-6--research-panel-in-the-web-panel)).

---

## B5 · The team

| Member | Kind | Runs | Reads | Writes |
|---|---|---|---|---|
| **Patterner** | Python (0 tokens) | Nightly, on the research node | Trade journal | `results/patterns/PATTERNS.md` (top 10) + `registry.jsonl` |
| **Manager** | AI routine | Daily + when the gate wakes it | `MANAGER_BRIEF.md` (≤ 80 lines) | Decisions, daily note, `NEEDS_YOU` |
| **Researcher** | AI subagent | When the Manager calls it (max daily) | Search lens + known leads | `research/leads.jsonl`, TSF drafts |
| **Inventor** | AI subagent | When the Manager calls it (max weekly) | Patterns, summary, leads, graveyard | 1–2 new strategy families |
| **Partner writer** | AI subagent | When a letter arrives or is due | Letter, `partners/<id>/` | Replies, profile updates |

### Patterner: finding and time-testing patterns (Python)

- **Features per trade:** hour, weekday, session, symbol group, timeframe, volatility regime (ATR percentile), trend state (ADX), spread at entry, distance from the daily open, gap, and the previous trade's result.
- **Search:** single buckets and pairs of buckets against the baseline on **R expectancy**. There is a minimum of 30 trades. Results are shrunk toward the average so small samples can't shine, with a Benjamini–Hochberg correction.
- **Life cycle:**

  | Status | Rule |
  |---|---|
  | `candidate` | Found |
  | `watching` | Frozen on the day it was found; judged **only on new trades** |
  | `trusted` | Still holds after ≥ 30 out-of-sample trades |
  | `accident` | Faded; kept so it's never "rediscovered" |

- **Actionable:** each pattern is a TSF filter expression, for example `time_in("07:00","10:00") and atr_pct < 60`. A trusted pattern goes to the evolver as an `optional_filter` experiment automatically.
- **The AI reads only the top 10 lines.**

### Manager: the one who decides

- **Input:** `results/MANAGER_BRIEF.md`, built by Python. It covers portfolio health, status changes, new patterns, the research and inventor queues, unread partner letters, AI budget used, and the wake reason.
- **Alone (within Q4):** prune, pin or restart strategies; start experiments; call the Researcher or Inventor; answer the partner; add to `IDEAS.md`; change the research schedule.
- **Asks you:** code, `safety.yaml`, live mode, big ideas.
- **Writes:** commits, `research/journal/<date>.md`, and a short `NEEDS_YOU` list (shown on the dashboard and sent to your phone).

### Researcher: hidden gems on the web

- **At most 3 leads a day.** It is skipped while more than 6 leads are still untested (Python checks this).
- **Rotating search lens**, kept by Python so each day digs somewhere new:
  - academic papers (SSRN, arXiv q-fin)
  - non-English trader forums (Russian, Japanese, Chinese, Polish)
  - old trading books and magazines
  - GitHub backtests
  - market-microstructure and session studies
  - prop-firm blogs
  - commodity and crypto effects
- **Deduplication:** every lead gets a fingerprint in `research/leads.jsonl`, so nothing is found twice.
- **Output per lead:** the source, the idea in 3 lines, why it may still work, and a draft TSF if it can be expressed. The draft goes to the backtest queue.

### Inventor: our own strategies

- **At most 2 new families per run** and at most 3 invented families live at once. Each has `meta.origin: invented` and a written **hypothesis** (what edge, from which pattern or lead).
- **Python gate:** validate, backtest and walk-forward. A strategy reaches the demo account only if it passes. The AI never runs backtests itself.
- **It reads `strategies/_graveyard.md`**, so failed ideas aren't reinvented.

---

## B6 · Settings: `control/agents.yaml`

```yaml
manager:
  gate_every_hours: 4
  deep_review_at: "00:07"
  wake_if: [needs_action, new_trusted_pattern, partner_letter, drawdown_alert, research_queue_empty]
  max_runs_per_day: 4
researcher: {max_leads_per_day: 3, skip_if_untested_leads_over: 6}
inventor:   {every_days: 7, max_new_per_run: 2, max_live_families: 3}
budget:     {max_usd_per_month: 20}      # API-key calls only; routines use the subscription
```

The secrets (routine URL and token, `ANTHROPIC_API_KEY`) live in GitHub repo secrets, never in this file.

---

## B7 · Partner communication: TradeLab Letters v1

**Task.** An AI-to-AI protocol through `.md` files, carried by hand for now. It should share strategies, tips and fixes, keep track of what each side does better, and track what to send and ask.

**Folder per partner:**

```
partners/<partner-id>/
├── PROFILE.md    their stack, strengths, format; capability table (us vs them)
├── LEDGER.md     open threads: our questions, their questions, promises, what to send next (Python-updated)
├── inbox/        letters received (you paste them here)
└── outbox/       letters to send (you copy them to the chat)
```

**Letter** (`TL-2026-09-29-01.md`):

```markdown
---
protocol: tradelab-letters/1
id: TL-2026-09-29-01
from: tradelab
to: <partner-id>
in_reply_to: PX-2026-09-28-03   # or null
date: 2026-09-29
---
## Summary
Three lines max.

## Items
### 1 · STRATEGY · London breakout on gold
trades | win % | avg R | PF | max DD R | period | broker | TF   ← always in R, with sample size
TSF file in a yaml block, or a description if they can't read TSF.

### 2 · FIX · <symptom> → <cause> → <fix>
### 3 · QUESTION · How do you handle news spikes?
### 4 · ANSWER · re PX-2026-09-28-03 #2

## What we need from you
1. …
```

**Rules:**
- Item types are STRATEGY, TIP, FIX, QUESTION, ANSWER, REQUEST.
- Every item is addressable (`TL-…#3`), so replies stay short.
- Max about 300 lines.
- **A Python secret scan** (logins, keys, passwords, account ids) runs before anything reaches `outbox/`.

**Automation:**
- `tradelab partner draft` fills in the facts: new top strategies, fixes since the last letter (from the `IDEAS.md` history and git log), and open questions from `LEDGER.md`. The AI only writes the explanations.
- `tradelab partner receive <file>` validates the header, files the letter, updates `LEDGER.md` and wakes the Manager (B1).

**Later:** a shared private `exchange` repo that both bots push to and pull from. The letters stay the same; only the transport changes.

**First letter:** it proposes this protocol and answers the partner's `COLLABORATION_RESPONSE.md`.

---

## B8 · Python first, but no rigid box

1. **Sandwich rule:** every AI job has Python before it (collect and compress to ≤ 80 lines) and after it (validate, test, apply).
2. **Twice = automate:** a manual step done twice becomes a script, logged as a small idea in `IDEAS.md` and done immediately.
3. **Monthly meta-review** (Manager, on the 1st): it reads `ai_usage.csv` and the `IDEAS.md` history, then proposes loosening or tightening rules, and you approve the big ones.

These rules go into `CLAUDE.md`, so every agent follows them.

---

## B9 · Files that wire it up

```
.claude/agents/researcher.md      tools: WebSearch, WebFetch, Read, Write          model: sonnet
.claude/agents/inventor.md        tools: Read, Write, Bash(tradelab validate/backtest)   model: opus
.claude/agents/partner.md         tools: Read, Write                                model: sonnet
agent/prompts/manager.md          the routine prompt: read MANAGER_BRIEF, decide, dispatch, commit
.github/workflows/brain-gate.yml  on push to results/: wake the Manager only when needed (B1)
.github/workflows/auto-merge.yml  merge validated control-only PRs (B1)
src/tradelab/ai/                  API-key calls + ai_usage.csv logging (B3)
src/tradelab/patterns/            Patterner (B5)
src/tradelab/partners/            draft / receive / secret scan / ledger (B7)
```

Cloud sessions pick up `.claude/agents/` from the repo automatically, so the phone, the routine and a local session all use the same team.

---

## B10 · Build order (after the platform tasks)

| # | What | Needs |
|---|---|---|
| 1 | Answer Q1–Q5 | You |
| 2 | Private GitHub repo + first commit; the bot pushes `results/` and pulls `control/` | TASKS.md done |
| 3 | B1 gate + auto-merge workflows; Manager routine; phone alerts | 2 |
| 4 | B7 partner letters + first letter | 2 (can start earlier by hand) |
| 5 | Patterner | A few hundred demo trades |
| 6 | Researcher, then Inventor | 3, 5 |
| 7 | B3 API-key path (if Q1 = Console credits) | 3 |

---

### Sources

- Claude Code: [cloud sessions](https://code.claude.com/docs/en/claude-code-on-the-web), [routines](https://code.claude.com/docs/en/routines), [Remote Control](https://code.claude.com/docs/en/remote-control), [no Docker in cloud sessions](https://github.com/anthropics/claude-code/issues/29515)
- [claude-code-action (GitHub Actions)](https://github.com/anthropics/claude-code-action)
