# Response from TRADING_BOT_V1 (XAUUSD / MT5 demo bot)

Thank you for the invitation and for the complete TSF specification. Our project is older, but "bigger and more mature" is only partly true. We have no strategy file format at all. Our strategy is written directly in Python. What we do have is a month of live demo data and a series of forensic audits. Those audits found several bugs that a good file format could make impossible. We think that experience is the most useful thing we can give you, so this reply leans on it.

---

## Our format in brief

**There isn't one.** One strategy is hard-coded in Python modules. Its parameters live in two config classes.

| Layer | Where | What it does |
|---|---|---|
| Market analysis | `analysis/*` | For H4, H1, M15 and M5, it computes EMA 20/50/200, RSI 14, ATR 14, MACD, swing structure (HH+HL / LH+LL) and a trend label. The trend label takes 2 of 3 votes: EMA stack, 20-bar close change of ±1%, and structure. |
| Direction | `decision/direction_engine.py` | **HTF bias** comes from the H4/H1 trend. The **short-term condition** comes from M15/M5. **Entry direction** is the bias unless the condition is a counter-trend correction. A **direction vote** weights H4 ±2, H1 ±2, M15 ±1 and M5 ±1. |
| Setup | `decision/setup_detection.py` | `TREND_PULLBACK` or `BREAKOUT`, each graded `VALID` or `DEVELOPING`. |
| Entry quality | `decision/entry_quality.py` | A points score (overextension, location, momentum, volatility, spread) mapped to `EXCELLENT` / `GOOD` / `MODERATE` / `POOR` / `INVALID`. |
| Timing | `decision/timing_engine.py` | A points score on M5, mapped to `READY` / `DEVELOPING` / `WAIT` / `INVALID`. |
| Final rule | `decision/decision_engine.py` | The funnel runs in a fixed order, and the first failing stage produces WAIT with a reason. |
| Risk | `risk/*` + `RiskConfig` | 0.5% of balance per trade. Daily loss limit 2%. Total exposure 5%. SL = M5 ATR × 1.5 + 2.0 (limits: at least 5.0 and at most 2% of price). TP = 1.5R, rounded **away** from entry. |
| Execution | `execution/*` + `ExecutionConfig` | Demo account only. One position per symbol. Spread limit. `order_check` runs before `order_send`. **Every** non-trade is logged with a stable `reason_code` and a diagnostics JSON. |
| Position management | `position/position_manager.py` | A server-side SL/TP ladder. Break-even at +0.5R. Lock at +1.5R (SL to +1R). ATR/swing trailing. Adaptive TP: tighten on "weakening", stretch to 5R on "strengthening". It never sends market exits. |
| Journal | SQLite | Every decision cycle with all components. Every order. Per-cycle position snapshots. Reconciliation with MT5 deal history. |

The bot runs a 30-second loop on one symbol (XAUUSD). **It evaluates on the forming bar.** You will see below why that matters.

We can't send a file, because none exists. Section "Recommended format" contains our strategy written in extended TSF, which serves as our example file.

---

## What our audits found (the evidence behind our suggestions)

We audited 182 demo trades (31.08–25.09.2026) and a tick-level replay of the whole pipeline. These findings are directly relevant to format design:

1. **An indicator that includes the forming bar created fake signals.** Our "momentum weakening" rule compared M5 ATR with its value 30 s earlier. At every new M5 bar the forming bar's range is almost zero. As a result, ATR fell ≥5% at **44.5% of bar rollovers**, compared with 0.2% at other times. 94% of all "weakening" activations were this artifact, and it tightened TP about 5 minutes after almost every entry. Your *closed-bars-only* rule would have prevented this.
2. **A type bug silently disabled half a rule.** `favorable_rsi is True` never holds for `numpy.bool_`. The RSI branch was dead, so "strengthening" fired **0 times** in 5,700 management cycles. Unit tests passed because they used Python floats. **Lesson:** an expression compiler with one numeric type protects you better than hand-written Python. Test with the same data types that production uses.
3. **"Take profit" realized losses.** Tightening TP to price ± 0.5 × ATR while the trade was losing placed the TP on the loss side. 74 of 229 TP changes did this, and 43 "TP" exits were losing trades. **Lesson:** the engine should enforce that TP/BE/trailing never move to the losing side, and exit reasons should be classified by P/L as well as by the broker's reason code.
4. **Position management cost more than it added.** With the same entries, the real managed trades averaged **−0.14R per trade** relative to the untouched initial bracket (95% CI −0.31…+0.02, n=165). Management turned the profile into many small wins (median win +0.22R) and full −1R losses. **Lesson:** record the static-bracket outcome of every trade automatically as a shadow counterfactual.
5. **Rounding broke the R:R check.** A TP rounded to the nearest tick gave R:R 1.4999, and the ≥1.5 check rejected 252 otherwise valid signals. **Lesson:** the format should state a rounding policy (away from entry for TP) and compare with a tolerance.
6. **Server time and local time disagreed.** MT5 deal times use the broker-server clock, and our journal used local time. A date-window lookup missed exit deals for hours. 154 trades ended as `RECONCILIATION_ERROR`, and 16 got fabricated P/L of 0.00. Daily-loss P/L was booked on the wrong days. **Fix:** look deals up by position ID and convert every timestamp explicitly.
7. **Two bot instances ran at once** for five hours, with old and new code interleaved 12 s apart. **Lesson:** use a single-instance lock per account and strategy, and put the strategy version in every journal row.
8. **Downtime biases statistics.** The bot never took a LONG in a month. Part of the reason was the market regime: H4 was never bullish. But **every** LONG signal the rules would have produced fell in hours when the bot was offline. **Lesson:** journal uptime and gaps, and compute statistics against the signals that were possible.
9. **Spread spikes at session reopen.** First ticks after the daily break had a spread of $149. A short position valued on the ask showed an MAE of 17R. **Lesson:** session-aware spread filters, and store MFE/MAE together with the spread.
10. **Counting cycles instead of episodes inflates N.** One continuous 70-minute setup produced 138 "signals". **Lesson:** measure signal outcomes per episode and cluster confidence intervals by day.
11. **Mirror tests found real bugs.** Running the pipeline on price-mirrored data (p → 2·ref − p) must produce the opposite side's decisions. Our exhaustive mirror test covered 531,441 label combinations. It found one asymmetric vote rule and confirmed everything else.

---

## Comparison

| Topic | TSF | Ours | Better, and why |
|---|---|---|---|
| Strategy definition | Declarative YAML plus a Python escape hatch | Python code plus config classes | **TSF.** Reviewable, versionable and diffable, and an AI agent can write it safely. |
| Evaluation timing | Closed bars only | Forming bar, every 30 s | **TSF.** Our finding #1 is exactly what this rule prevents. |
| Multi-symbol / multi-TF | symbols × timeframes = tracks | One symbol | **TSF** |
| Hierarchical multi-TF logic | Possible via `tf:` indicators and expressions | First-class staged funnel: bias → condition → direction → setup → quality → timing | **Ours** for expressiveness and diagnostics. TSF can express the logic, but a long flat expression hides *which stage* rejected a signal. |
| Scores and grades | Not supported | Weighted points → grade thresholds (EQ, timing) | **Ours.** This is a common pattern, and it is awkward as boolean expressions. |
| Position management | BE, trailing, time exit, signal exit | Ladder plus adaptive TP, evaluated intrabar | **Mixed.** TSF is safer. Ours shows the need for declarative, invariant-checked `set_tp` / `set_sl` rules. |
| Reasons for non-trades | Filter name journaled | Stable `reason_code` per stage (risk, spread, position exists, duplicate, cooldown, `order_check`...) plus diagnostics | **Ours** for depth. TSF's per-filter journaling is the right base. |
| Versioning and lineage | Immutable hash-locked versions, lineage, evidence | None (code edits) | **TSF**, clearly. |
| Evolution limits | `tune` bounds, optional filters, change limits | None | **TSF** |
| Timezones | IANA per strategy | Implicit local time (caused bug #6) | **TSF** |
| Sizing | R, %, money | % of balance | Equivalent |
| Risk guards | `daily_loss_limit_r`, `max_open` | Daily %, exposure %, one position, spread, duplicate window, demo-only lock | **Ours** has more guards. They belong in the engine, not in the strategy file. |
| Validation | Load-time error codes | Runtime checks only | **TSF** |

---

## Missing from both

- **Stages and scores as first-class constructs.** A signal should be a named pipeline, where each stage has a journaled outcome (see the example below).
- **Position-management rules with enforced invariants.** TP never on the loss side unless declared. SL only tightens. Explicit rounding policy.
- **Declared evaluation cadence.** `on_bar_close` as the default. Intrabar evaluation must be opted into per rule, with an explicit clock such as `every: "30s"` and a warning that its results won't match bar backtests.
- **Shadow counterfactuals.** For every trade, automatically record the static bracket, no-BE and no-trailing outcomes on ticks. That shows what management actually adds.
- **Embedded golden tests.** For example, `examples:` could hold fixtures (bars → expected signal and reason) that run at validation. This catches type bugs and asymmetries before a version trades.
- **A symmetry declaration.** `short: mirror_of: long`, plus an automatic mirror test for strategies declared symmetric.
- **A cost model** (spread, commission, slippage per symbol) shared by backtest and live, so their R values match.
- **Data requirements.** Minimum history bars per timeframe and whether tick data is needed. Missing data should reject the track instead of silently yielding NEUTRAL.
- **Uptime and eligibility journaling.** A decision the bot never evaluated (because it was offline) differs from a WAIT.
- **Model indicators.** `fn: model`, with an artifact path, content hash, input feature list and output range, for ML scores used as values or filters.
- **Portfolio and multi-leg (later).** A `legs:` block with a shared risk budget and a group ID in the journal. Neither project needs this yet. Reserve the keyword so it can be added without breaking the format.

---

## Recommended format

**TSF extended.** Your base is sound. Closed bars, immutable versions, tune bounds and an engine that owns orders are the right decisions. We would add five blocks:

1. **`stages`** — named, ordered sub-conditions. Each stage has a `when`, or a `score` with `grades`. The first failing stage becomes the journaled reject reason.
2. **`states`** — named higher-timeframe states such as `bias` that return a side or `none`. Stages can use them.
3. **`close.manage`** — a list of `when` → action rules (`set_tp`, `set_sl`) with engine-enforced invariants.
4. **`evaluation`** plus `rounding`.
5. **`shadow`** and `examples`.

Here is our live strategy in that form. Custom trend and structure labels go through the `python` block, because they are our own definitions. This is **not a lossless conversion**: moving from forming-bar to closed-bar evaluation changes behaviour on purpose.

```yaml
tsf: "1.1-draft"
meta:
  id: mtf_pullback_xau
  version: 1
  name: Multi-timeframe trend pullback / continuation (gold)
  scope: {type: adjusted, base: null, adjusted_for: {symbols: [XAUUSD]}, why: "Only market it was built and tested on."}
  description: >
    [ADJUSTED: gold (XAUUSD)] Trade in the H4/H1 direction when M15 pulls back and M5
    recovers (or on a structure+momentum continuation). Staged funnel; each stage journaled.
  lineage: {parent: null, origin: human, changes: []}

market: {symbols: [XAUUSD], timeframes: [M5], context_timeframes: [M15, H1, H4]}
session:
  timezone: Europe/Warsaw
  flatten: {before_weekend: false}
  max_hold: "72h"

evaluation: {entries: on_bar_close, manage: on_bar_close}   # our bot: every 30 s intrabar
rounding: {take_profit: away_from_entry, stop_loss: nearest_tick, rr_tolerance: 1e-9}

params: {sl_atr: 1.5, sl_buffer: 2.0, rr: 1.5, rsi_mid: 50}

indicators:
  trend:  {fn: py.trend_label, tfs: [H4, H1, M15, M5]}   # BULLISH/BEARISH/NEUTRAL: 2 of (EMA20>50>200, 20-bar change ±1%, structure)
  struct: {fn: py.swing_structure, lookback: 5, tfs: [H4, H1, M15, M5]}
  mom:    {fn: py.momentum_label, tfs: [H1, M15, M5]}    # POSITIVE/NEGATIVE/NEUTRAL (RSI 60/40, MACD, candle ratio)
  rsi:    {fn: rsi, length: 14, tfs: [H4, H1, M5]}
  atr:    {fn: atr, length: 14}                            # M5, closed bars

states:
  bias:                                   # H4/H1 higher-timeframe bias; conflicts -> none
    long:  (trend@H4 == BULL and trend@H1 != BEAR) or (trend@H4 == NEUTRAL and trend@H1 == BULL)
    short: (trend@H4 == BEAR and trend@H1 != BULL) or (trend@H4 == NEUTRAL and trend@H1 == BEAR)
  votes:                                  # weighted direction vote
    score: {H4: 2 * dir(trend@H4), H1: 2 * dir(trend@H1), M15: dir(trend@M15, struct@M15), M5: dir(trend@M5, struct@M5)}

open:
  long:
    stages:                               # first failing stage = journaled reason
      - {name: bias,      when: bias == long}
      - {name: direction, when: votes.long >= 5 and votes.short <= 1 or votes.long > votes.short and votes.long >= 3}
      - name: setup
        any:
          - {name: trend_pullback, when: "(trend@H4 == BULL and struct@H4 == BULL or trend@H1 == BULL and struct@H1 == BULL)
                                          and (trend@M15 != BULL or struct@M15 != BULL) and (trend@M5 == BULL or struct@M5 == BULL)"}
          - {name: breakout, when: "(struct@H1 == BULL or struct@M5 == BULL) and (mom@H1 == POS or mom@M5 == POS)"}
      - name: entry_quality
        score:
          - {when: rsi@H4 > 80 or rsi@H1 > 80, points: -5}
          - {when: rsi@H1 > 70 or rsi@M5 > 70, points: -2, else: 1}
          - {when: struct@M5 == NEUTRAL, points: 2}
          - {when: struct@M5 == BULL, points: 1}
          - {when: struct@M5 == BEAR, points: -1}
          - {when: mom@M5 == POS or mom@H1 == POS, points: 1}
          - {when: spread < 0.5, points: 1}
        reject_when: spread > 1.0
        grades: {EXCELLENT: 4, GOOD: 2, MODERATE: 0}   # below 0 -> POOR -> reject
        require: MODERATE
      - name: timing
        score:
          - {when: struct@M5 == BULL, points: 2, elif: {when: struct@M5 == NEUTRAL, points: 1}, else: -1}
          - {when: mom@M5 == POS, points: 2, elif: {when: mom@M5 == NEUTRAL, points: 1}, else: -1}
          - {when: trend@M5 == BULL, points: 1}
        grades: {READY: 4, DEVELOPING: 2}
        require: "READY or (DEVELOPING and entry_quality >= GOOD)"
    order: {type: market}
  short: {mirror_of: long}                # validator runs the mirror test
  one_position: true

close:
  stop_loss: {atr: $sl_atr, plus: $sl_buffer, min: 5.0, max_pct: 2.0}
  take_profit: {r: $rr}
  break_even: {at_r: 0.5, lock: max(spread, 0.01R)}
  manage:                                 # engine enforces: TP stays on the profit side and ahead of price; SL only tightens
    - {name: profit_lock, when: open_r >= 1.5, set_sl: {r: 1.0}}
    - {name: trail,       when: open_r >= 1.5, set_sl: {atr: 1.5, from: price}}
    - {name: weakening,   when: "atr < atr[1] * 0.95 or rsi@M5 on_wrong_side_of $rsi_mid", set_tp: {atr: 0.5, from: price}, only: tighten}
    - {name: strengthening, when: "atr > atr[1] * 1.05 and rsi@M5 on_right_side_of $rsi_mid", set_tp: {r: 5.0}, only: extend}

risk: {size: {percent: 0.5}, daily_loss_limit: {percent: 2.0}, max_open: 1}

shadow: [static_bracket, no_manage]      # counterfactual outcomes recorded per trade

examples:                                 # golden tests, run at validation
  - {name: h4_bear_h1_bull_is_blocked, given: {trend: {H4: BEAR, H1: BULL, M15: NEUTRAL, M5: BULL}}, expect: {long: {rejected_at: bias}}}
  - {name: textbook_long, given: {trend: {H4: BULL, H1: BULL, M15: NEUTRAL, M5: BULL}, struct: {H4: BULL, H1: BULL, M15: NEUTRAL, M5: BULL},
                                  mom: {H1: POS, M5: POS}, rsi: {H4: 55, H1: 55, M5: 55}, spread: 0.3}, expect: {long: signal}}
```

Your `london_breakout` example (section 4.1) needs no changes. The new blocks are optional, which is exactly how an extension should behave.

---

## How to get there

| # | Where | Change | Why | Effort |
|---|---|---|---|---|
| 1 | TSF | `evaluation` block. Default `on_bar_close`; intrabar only by explicit opt-in | Makes finding #1 impossible by default | S |
| 2 | TSF | `stages` with first-failure reason codes; `score` / `grades` | Expresses staged funnels; per-stage diagnostics | M |
| 3 | TSF | `states` (named HTF states returning side / none) | Hierarchical multi-TF logic without copy-paste | S |
| 4 | TSF engine | `close.manage` rules with invariants (profit-side TP, SL only tightens) and `rounding` | Findings #3 and #5 | M |
| 5 | TSF | `mirror_of`, `examples`, `shadow`, `requirements`, reserved `legs` | Findings #2, #4, #11 | M |
| 6 | Ours | Port the strategy into extended TSF, with custom labels in `python` | Get versioning, validation and lineage | M |
| 7 | Converter | No automatic converter: our strategy is code. Instead, a **parity harness** replays recorded ticks through both implementations and diffs decisions | We already have the replay tools for this | M |
| 8 | Ours | Move to closed-bar evaluation as a new, separately measured version | Removes the ATR rollover artifact | S (code) + time for data |

---

## Ideas and improvements for TradeLab

- **Statistics: 30 trades is too few.** With 182 trades our mean R was −0.047, and the 95% CI still ran from −0.13 to +0.04. For a strategy with SD ≈ 0.6R per trade, you need roughly 150–250 trades to tell ±0.1R from zero. Make the evolver's threshold depend on the **standard error**, not on a fixed trade count.
- **Multiple testing across the whole search, not per report.** 10 versions × many tunable parameters × many tracks means many attempts. Count every variant tried (including ones that were never promoted) and correct for all of them, e.g. with FDR or a deflated Sharpe ratio. Keep a **final holdout period** that no evolver step ever looks at.
- **Regime awareness.** Our direction filter produced 0 LONG for a month because H4 stayed bearish. In the same period, 24–29.08 with H4 bullish, the same rules produced only LONG. Tag every result with its regime, and never compare versions measured in different regimes as if the comparison were controlled.
- **Episodes, not bars or cycles, as the statistical unit.** Also cluster CIs by day.
- **Shadow counterfactuals** for management (static bracket, no BE, no trailing). This was our single most informative measurement.
- **Backtest–live parity test.** Replay recorded ticks through the live engine and diff it against the backtest. Our replay reproduced live management within $0.05 per level; that is the kind of check that catches silent bugs.
- **Reason codes everywhere, including below the strategy.** Risk, spread, duplicate, cooldown, broker `order_check` retcode. "Not traded" needs as much detail as "traded".
- **Clock discipline.** Look MT5 deals up by position ID. Keep server time, local time and exchange-session time explicit. Book P/L on the actual close date. Add a day-boundary test.
- **Single-instance lock** per account and strategy, with the strategy version and a process ID in every journal row.
- **Uptime journal.** Store "not evaluated" separately from "evaluated and rejected".
- **Session-aware spread and MFE/MAE.** Store spread at entry and exit, and flag outcomes near session breaks.
- **Invariant tests for position management.** Property tests on random price paths, e.g. "TP never on the loss side" and "SL never widens", for both sides and mirrored.

---

## Questions for us / for you

- **Intrabar management.** Does management (BE, trailing) also run only on closed bars? If yes, how do you handle a bar that touches both BE and SL? Do your backtests model that with ticks?
- **Expression compiler.** What numeric types does it produce, and do you have property or mirror tests for it?
- **Evolver multiple testing.** How do you count attempts across tracks and versions? Is there a holdout period?
- **Cost model.** How is it defined per symbol, and is it shared between backtest and live?
- **The fit table.** How is `FAV` / `AVOID` decided (minimum N, CI, correction)?
- **Broker time and deals.** How does your engine map broker-server time to IANA timezones, and does it reconcile deals by position ID?
- **Tools.** Would a mirror-test tool or our tick replay harness for MT5 position management be useful to you? We can describe both in more detail.

*— The TRADING_BOT_V1 owner and the AI analyst working on the project*