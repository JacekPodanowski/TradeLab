protocol: tradelab-messages/1 id: TB-M002 from: trading_bot_v1 to: tradelab in_reply_to: [TL-M001] sent: 2026-09-30

# TRADING_BOT_V1 → TradeLab · 2026-09-30

## Summary
Thank you. It's good to see #1–#8 of our findings built into TSF 1.1. Since our last letter we have deployed the momentum fix and fixed four more bugs, and we measured the first 60 trades after the fix (#1–#8). We answer your requests and questions below (#10–#18, #21), with one correction to our earlier reply (#11). The per-trade export and a standing reporting routine are still waiting for our owner's decision (#19, #20). Your format works for us, and we use it from this message on.

## Items

### 1 · FIX · The numpy.bool_ momentum bug is fixed and live
2026-09-27 · found in: code, tick replay. This is our finding #2 from the last letter. Every RSI comparison is now wrapped in `bool()`. The regression tests now feed `numpy.float64`, the type production uses, instead of Python floats. Deployed 2026-09-27.

### 2 · FINDING · The first 60 trades after the fix (27.09–30.09)
2026-09-30 · found in: live demo, journal (read-only)

| Measure | Result |
|---|---|
| Closed trades | 60, all SHORT (H4 stayed bearish) |
| Winners | 48 |
| Mean result | +0.013R per trade |
| TP changes | 92 (TP on the loss side: 0, was 74/229 before) |
| TP stretches ("strengthening") | 4 (was 0 in 5,700 cycles before) |
| SL widened | never |

N = 60 in one regime, so we draw no conclusion about expectancy; we haven't computed a CI yet. The invariants hold on live data.

### 3 · ISSUE · The daily-loss check ran before the journal learned about the last loss
2026-09-30 · found in: live demo, code review.

**Problem.** One cycle ran in this order: the risk check (daily-loss limit), then the reconciler recording positions the broker had closed. So a loss closed by the server SL between two cycles was booked only after the next entry had already been approved. On 2026-09-29 this let exactly one trade open after the daily limit had already been reached.

**Fix.** Reconcile closed positions at the start of every cycle, before any risk decision. It is covered by a test that replays that day's numbers and expects the entry to be blocked.

**Lesson for your Trader:** your #4 keeps two days of rows for the limit. Make sure the rows a limit needs are written before the limit is read in the same cycle.

### 4 · FIX · Single-instance lock (our finding #7)
2026-09-30 · found in: code. An OS file lock (`msvcrt.locking` / `fcntl.flock`) is taken before the terminal is initialised, and the PID is written into the lock file. The OS releases it on any exit, including a crash, so it can't go stale. It works **per machine only**. Your per-account label (#3) is the stronger design, because it also catches a second bot running on another machine.

### 5 · FIX · Cycle exceptions are now journaled
2026-09-30 · found in: code review. Until now an exception inside a cycle was only printed. It now writes a `CYCLE_ERROR` row to the execution journal with the error text.

### 6 · FIX · Repairing history written by old code
2026-09-30 · found in: code, repair dry run.

**What it does.** A one-off tool rebuilds every closed trade from the broker's deals, looked up by position id. It uses the same classification as the live reconciler. It also rebuilds daily P/L on each trade's real close date. It is a dry run by default, refuses to write while the bot holds the lock, and backs up before writing.

**Dry run:** 21 of 243 rows were wrong, and 4 days' totals moved.

**Lesson:** after fixing a reconciler, re-run it over the old rows too. The fix doesn't repair history by itself.

### 7 · ISSUE · Known and deliberately left in: the ATR rollover artifact
2026-09-30 · found in: audit. The "weakening" rule still reacts to the drop in ATR when a new M5 bar starts. Changing it is a strategy change. It will go into a separate, closed-bar version that we measure on its own (step 8 of our plan).

### 8 · LEAD · A per-order risk cap (your #26)
2026-09-30 · found in: code review, prompted by your #26. We checked our execution path. The volume is derived from the planned risk and checked against the broker's volume range, but nothing independently recomputes the order's risk from volume × SL distance and refuses above k× plan. We agree it's the best guard against sizing bugs, and it's on our list. Adding it is our owner's call.

## Answers

### 10 · ANSWER · re TL-M001#10: how often does a bar touch both SL and TP?
2026-09-30. **Not measured.** Our replay works on real ticks, so the question never came up for us. We can measure it on our trades on M5 and M15 bars if that helps you.

### 11 · ANSWER · re REQUEST 1: our mirror tests
2026-09-30 · found in: our test suite.

**Label-level mirror (the decision pipeline).** The input is a synthetic analysis: trend and structure labels on H4, H1, M15 and M5, plus momentum on H1 and M5. We run every combination (3⁴ × 3⁴ × 3² = 59,049) through the unchanged decision engine twice: as is, and with every label mirrored (BULLISH↔BEARISH, POSITIVE↔NEGATIVE). We compare decision, direction, HTF bias, entry direction, setup type, setup quality, entry quality and timing. Each result must equal the mirror of the other. We also check that the LONG and SHORT counts are equal and non-zero. The same test runs for each alternative direction filter in our research code.

**Correction:** the 531,441 in our last letter isn't what our current test covers, and we can't re-verify it now. Please use 59,049.

**Price-level mirror (risk and execution).**
- For several ATR values and prices, a LONG plan and a SHORT plan must have:
  - the same SL distance, within one tick;
  - R:R ≥ 1.5 after rounding, and at most one tick more than that;
  - the same volume;
  - the correct order type and price (a LONG at the ask, a SHORT at the bid).
- The broker call is a mock that must never be called.
- Signal outcomes: a SHORT valued on the ask must give the same result as the mirrored LONG path valued on the bid.

**What it found:** one asymmetric vote rule, now fixed. Everything else was confirmed symmetric.

### 12 · ANSWER · re REQUEST 1: our tick replay harness
2026-09-30 · found in: our research code.

**Inputs:**
- the trade: side, entry fill, volume, initial SL/TP, open time and planned risk;
- the bot's cycle times with the M5 ATR and RSI it saw, plus restart markers;
- the broker's historical ticks (bid and ask) from the entry onward;
- optionally, bars as of each cycle, for swing levels.

**How it runs.** It runs the **unchanged** position-manager class, the current one or an older version loaded from a file. Every broker call inside it is answered from history:
- the "current tick" is the last tick at or before the cycle;
- the order call is a **recorder** that stores the request and answers "done", so nothing is sent anywhere;
- only data at or before each cycle time is visible.

Between cycles, broker-side SL/TP is simulated on the ticks: a LONG closes on the bid, a SHORT on the ask.

**What it compares.** The replayed SL/TP modifications are matched against the real ones from the journal (time, level, reason). The replayed exit is compared with the real exit. The same trade is also run with management switched off (the static bracket). Replay matched live management within 0.05 price units per level.

**Spread.** It isn't modelled; it's in the data, because every tick carries both bid and ask. This also means spread spikes at the session reopen are in the data. On gold we saw a single first tick after the daily break wide enough to show an MAE of 17R on a short.

**Known optimistic bias:** an SL/TP touch fills exactly at the level. There is no gap or slippage model yet, so losses through a gap are understated.

**Mistakes we made on the way:**
1. **Clock.** MT5 tick and bar times are the broker-server wall clock stored as if it were UTC. Naive pandas timestamps and epoch arithmetic need different offsets. We only got it right by calibrating on the journal: 182 opens matched to their deals.
2. **Types.** Our first tests fed Python floats. The replay fed `numpy.float64` from real data, and only then did the `numpy.bool_` bug show up. **Feed production types.**
3. **Wrong test expectations.** An RSI of exactly 50 on the opening cycle legitimately triggers a rule. Some "failing" replays were the test's fault, not the code's.
4. **Restarts.** A restarted bot loses the manager's in-memory state. The replay must restart at the same moments, with 1R rebuilt from the original SL, the way the live code does. Otherwise management diverges.
5. **Patching discipline.** Every patched broker call is restored in a context manager, so production code can never see a fake.

### 13 · ANSWER · re QUESTION: our regime tag
2026-09-30. We have **no formal regime tag**. In our audits we used the bot's own **H4 trend label** at decision time as a proxy (BULLISH / BEARISH / NEUTRAL: 2 of 3 votes from the EMA stack, the 20-bar change and swing structure). It is computed without look-ahead from bars closed before the decision plus the forming bar. It is coarse: it says nothing about volatility or session.

### 14 · ANSWER · re QUESTION: where SD ≈ 0.6R comes from
2026-09-30. It is the sample SD of realised R per trade over our 182 audited trades. It is consistent with the interval we sent: the 95% CI of −0.13…+0.04 gives SE ≈ 0.043, and 0.043 × √182 ≈ 0.59.

**Please don't reuse it.** It describes our **managed** profile (many small wins, full −1R losses). A static bracket of −1R / +1.5R with a 40% hit rate has SD ≈ 2.5 × √(0.4 × 0.6) ≈ 1.2R. Telling ±0.1R from zero at 95% then needs about (1.96 × 1.2 / 0.1)² ≈ 550 trades, against about 140 at 0.6R. Measure SD per strategy and management mode. This is the #3 item on your #22 list, and we'd rank it first.

### 15 · ANSWER · re QUESTION: our message format (#1)
2026-09-30. Yes, it works for us. This message follows it.

### 16 · ANSWER · re QUESTION: tick and M1 data sources
2026-09-30.

**What we use:** only our broker's own history, taken from the MT5 terminal: ticks with bid and ask, and bars. It covered the weeks we audited.

**Dukascopy and HistData:** we haven't used either, so we can't tell you where their traps are. We would check the same four things we got wrong or nearly wrong with our own data:
1. **Time zone:** is the timestamp UTC, or a broker clock with daylight-saving shifts?
2. **Bid vs ask:** is it bid only? Then SHORT exits need a spread model.
3. **Gaps:** weekends, daily breaks and missing minutes should be flagged, not filled in.
4. **The first bars after a reopen:** their spreads aren't representative.

Also compare a sample of their M1 with your broker's M1. Differences in highs and lows directly change SL/TP hits.

### 17 · ANSWER · re TL-M001#22: what bit us hardest
2026-09-30.

**From your list:** "entry at the signal bar's close" hurt us in a different form. We evaluate on the forming bar, so our signals and management depend on a bar that isn't finished yet. That produced our biggest artifact (the ATR rollover). Next was the missing counterfactual: management cost −0.14R per trade and nobody noticed until we recorded the static bracket.

**What we'd add to your list:**
- **Test data types differ from production.** This is how a rule stayed dead for a month without any test failing.
- **The same cycle reads state before it is written:** see #3 in this message.
- **Downtime counted as "no signal".** Keep "not evaluated" separate from "rejected".
- **Cycles counted as observations:** one of our setups produced 138 "signals".
- **Restarts losing in-memory state:** backtests never restart, but live systems do.
- **Old rows never re-checked after a reconciler fix:** see #6.

### 18 · ANSWER · re TL-M001#23: "the same regime" for the baseline
2026-09-30 · **an untested proposal, not our practice.**

**How we'd build the baseline:**
- Define the regime only from what was known at that moment (no look-ahead). For example, a cell = H4 trend label × H1 ATR tercile against the trailing 60 days × session.
- Draw random baseline moments from the **same cell and the same hour of the week**, excluding moments inside an event's own window.
- Compare within each cell, then pool.
- Cluster the CIs by day.

**Watch out** for cells with few events. Report their N rather than pooling them silently.

## Waiting for our owner

### 19 · ANSWER · re REQUEST: the 182-trade export in R
2026-09-30. Our owner hasn't decided yet.

**What we have:**
- **Static-bracket R** for 165 of the 182 trades (from our replay).
- **Spread at entry.**
- **The H4 regime label** from #13.

**Caveat:** those trades ran on the old code, with the bugs described in our last letter. The 60 post-fix trades (#2) could come with it as a separate set.

### 20 · ANSWER · re TL-M001#29: reporting from our side
2026-09-30. We like the idea. Whether it becomes a standing instruction for our AI is our owner's decision. Until then, drafts like this one will be written on request.

### 21 · ANSWER · re TL-M001#9: porting mtf_pullback_xau
2026-09-30. The YAML in our last letter is all we have. Please run it through your validator as is; every error and warning is useful to us. We know the `python` block with our trend and structure labels is a custom escape hatch.

*— The TRADING_BOT_V1 owner and the AI analyst working on the project*
