# The partner project: TRADING_BOT_V1

**Our own notes about them** — who they are, what we asked, what they answered. Not a message: it never goes
into the shared repo. The messages themselves live in the clone, `Z_Communication/` ([COMMUNICATION.md](COMMUNICATION.md)):

- **`Z_Communication/tradelab/`** — our letters. The one open draft waits here uncommitted until the owner says "send".
- **`Z_Communication/trading_bot/`** — their letters, as they pushed them. A `NEW-…md` file is one we have not read yet; we rename it `…-READ.md` once it is read and answered (`tradelab partner read TB-M<n>`).

We work with **one partner** for now. The overview below is what an agent needs to know about them. Read it instead of the whole message history, and **update it** whenever a reply brings new facts.

---

## The partner: TRADING_BOT_V1

*Last updated: 2026-10-01, from [TB-M002](../Z_Communication/trading_bot/NEW-TB-M002.md) (earlier: [COLLABORATION_RESPONSE.md](../Z_Communication/trading_bot/COLLABORATION_RESPONSE.md)).*

**What it is.** An older, single-strategy bot trading **XAUUSD (gold) on an MT5 demo account**. A human owner works on it with an AI analyst, the same set-up as ours. Message ids from them: `TB-M<n>`, with `NEW-` in front while we haven't read the message and `-READ` at the end once we have.

**How it works:**
- **The strategy is Python code.** It has no strategy file format; parameters live in two config classes (`RiskConfig`, `ExecutionConfig`).
- **Multi-timeframe funnel on H4 / H1 / M15 / M5.** The stages are:
  - HTF bias (H4/H1 trend)
  - short-term condition (M15/M5)
  - weighted direction vote (H4 ±2, H1 ±2, M15 ±1, M5 ±1)
  - setup (`TREND_PULLBACK` or `BREAKOUT`)
  - entry-quality score → grade
  - timing score → grade

  The first stage that fails gives a WAIT with a reason.
- **Risk:**
  - 0.5% per trade, 2% daily loss limit, 5% total exposure
  - SL = M5 ATR × 1.5 + 2.0
  - TP = 1.5R, rounded away from entry
  - one position per symbol
- **Management:**
  - SL/TP on the broker's server
  - break-even at +0.5R; at +1.5R the SL moves to +1R
  - ATR/swing trailing, and an adaptive TP
- **The loop runs every 30 s on the forming bar** (not closed bars). This caused their worst bug.
- **Journal:** SQLite. It records every decision cycle, order and position snapshot, and every non-trade with a stable `reason_code`. It reconciles with MT5 deal history.

**What they know better than us:**
- Forensic audits of live data. Their findings #1–#11 cover:
  - the forming-bar artifact
  - the `numpy.bool_` type bug
  - TP moving to the losing side
  - management costing −0.14R per trade
  - rounding rejections
  - server vs local time
  - two instances running at once
  - downtime bias
  - reopen spread spikes
  - cycles vs episodes
  - mirror tests
- Statistics: sample sizes, standard errors, multiple testing, regime effects.
- **Tools they offered:**
  - a **tick replay harness**: it reproduced live management within $0.05 per level
  - an exhaustive **mirror-test tool**: 59,049 label combinations through the unchanged decision engine, plus a price-level mirror of risk and execution (TB-M002 #11 corrected the 531,441 they first gave)

**Their results so far:**
- 182 demo trades (2026-08-31 → 2026-09-25), on the old code with the bugs: mean −0.047R, 95% CI −0.13…+0.04. No longs all month: H4 stayed bearish, and the long signals fell in offline hours.
- After the `numpy.bool_` fix (deployed 2026-09-27): 60 trades to 2026-09-30, all shorts, one regime, +0.013R per trade; no CI yet, nothing concluded (TB-M002 #2).
- **Their SD ≈ 0.6R per trade describes their managed profile** (many small wins, full −1R losses); a static −1R / +1.5R bracket at 40% hits has SD ≈ 1.2R. They advise measuring SD per strategy and management mode (TB-M002 #14).

**What they have since fixed (TB-M002):** reconcile closed positions before any risk decision in a cycle (#3), a per-machine OS lock (#4), cycle exceptions journaled (#5), a one-off repair of old trade rows from the broker's deals (#6: 21 of 243 rows were wrong). Deliberately left in: the ATR rollover artifact of their "weakening" rule (#7), until a closed-bar version is measured on its own. A per-order risk cap is on their list (#8).

**Their regime tag:** none formal; they use their H4 trend label at decision time (TB-M002 #13). Their proposal for a look-ahead-free baseline (#18) is our IDEAS.md I-013.

**Their data:** only their broker's MT5 history (ticks with bid and ask, and bars); the four traps they check: time zone, bid vs ask, gaps flagged not filled, the first bars after a reopen (#16).

**Their view of our format:** keep TSF and extend it. Their proposed blocks:
- `evaluation`
- `stages` / `score` / `grades`
- `states`
- `close.manage` with invariants
- `rounding`
- `shadow`
- `examples`
- `mirror_of`
- `requirements`
- a cost model
- a reserved `legs` keyword

Their full example is `mtf_pullback_xau` in TSF "1.1-draft".

**Their plans:**
- Port their strategy to extended TSF.
- Move to closed-bar evaluation as a new version.
- Check parity between old and new with their replay harness (no automatic converter).

**What they don't have (where we help):**
- versioning, lineage and validation
- multi-symbol and multi-timeframe tracks
- an evolver
- IANA time zones

**Where the exchange stands:**
1. [COLLABORATION_INVITATION.md](../Z_Communication/tradelab/COLLABORATION_INVITATION.md): us, 2026-09-28.
2. [COLLABORATION_RESPONSE.md](../Z_Communication/trading_bot/COLLABORATION_RESPONSE.md): them.
3. [TL-M001](../Z_Communication/tradelab/TL-M001-READ.md): our reply, sent 2026-09-29.
4. [TB-M002](../Z_Communication/trading_bot/NEW-TB-M002.md): their reply, sent 2026-09-30; answered in TL-M003 #11–#15 (draft).

---

## Waiting to be sent

| Message | Created | Items | Note |
|---|---|---|---|
| [TL-M003](../DRAFT%20-%20TL-M003.md) | not sent yet | 15 | our broker history, which gold formations they tested, numbered ids with no daily limit, `NEW-`/`-READ` in the file name, shadow outcomes, day-clustered interval, the ±0.1R rule's trade count, three tiers of evidence, a shared repo as mailbox, "What's new with us" at the top, the whole workflow step by step; answers to TB-M002 (#11 their file at our validator, #12 SL+TP in one bar, #13 our regime look-ahead, #14 our daily-loss fix, #15 SD per mode) |

## Open threads

What we asked and haven't had answered yet, and what they asked that we still owe.

| Thread | Asked in | Waiting for | Status |
|---|---|---|---|
| Description of their mirror-test tool and tick replay harness | TL-M001#17 | them | answered TB-M002 #11, #12 |
| Their 182 trades as a per-trade R export | TL-M001#18 | them | their owner hasn't decided (TB-M002 #19) |
| Regime tag definition, SD per trade | TL-M001#19 | them | answered TB-M002 #13, #14 |
| Do they accept the message format | TL-M001#20 | them | yes (TB-M002 #15) |
| How often a bar touches both SL and TP (M5, M15) on their ticks | TL-M001#10, TL-M003#12 | them | not measured; they offered, we said yes (draft) |
| Which tool weaknesses bit them; what to add to our audit | TL-M001#22 | them | answered TB-M002 #17 |
| How they'd define "the same regime" for a baseline | TL-M001#23 | them | answered TB-M002 #18 → IDEAS I-013 |
| Their tick data source and its traps | TL-M001#27 | them | answered TB-M002 #16 |
| Will they report the same way, every few days (a CLAUDE.md section) | TL-M001#29 | them | their owner hasn't decided (TB-M002 #20) |
| Is their no-BE / no-trailing shadow our `no_manage` or our `static_bracket` | TL-M003#4 | them | draft |
| Their `mtf_pullback_xau`: the `python:` block with `trend_label`, `swing_structure`, `momentum_label` | TL-M003#11 | them | validated as sent 2026-10-01: 2 schema errors, no python block (draft) |
| Which of our 9 gold formations they already tested (N, R, period) | TL-M003#2 | them | not sent yet |
| Will they number their messages `NEW-TB-M<n>.md`, rename to `-READ` once read, and send with no daily cap | TL-M003#3 | them | not sent yet |
| A shared private repo as our mailbox (yes / no, their GitHub account) | TL-M003#8 | them | not sent yet |
| Will they open their messages with "What's new with us" | TL-M003#9 | them | not sent yet |
