# PLAN.md: the Inventor's plan

The Inventor's file (INVENTOR.md, owner 2026-10-06): where the app is going, what is being invented, researched
and built, and what waits for the Lab. The Executor writes only its Last runs line, its log lines and `Sent:` count in the Day plan, Waiting for
the Lab, the Research plan and For the Inventor; the Keeper (KEEPER.md) its Last runs line, Research plan → Sent, the arrived
lines of Waiting for the Lab and For the Executor; the Developer (DEVELOPER.md) its Last runs line and its taken or
finished items in For the Developer. **At most 200 lines, the Day plan not counted** (owner, 2026-10-07; 2026-10-18): a dead or finished item leaves as
one line in Done; a handoff is at most 3 lines.

**Goal:** strategies that make the most profit after costs, proven on our data (knowledge/README.md: Proven).
**Phase 4 target (owner, 2026-10-09): 10 proven profitable strategies, then live with real money
(the owner decides). Score: 7 of 10 (2026-10-19: xauusd_h4_donchian v8 joins, one bet with breakout_ema; 2026-10-18: xauusd_h4_breakout_ema v3 joins, the first drift rule to beat its timing placebo; 2026-10-15: tokyo_fix_gotobi v1 joins, on the demo; 2026-10-13: keltner_breakout v3 joins; 2026-10-12: ger40_h1_dual_ma_long_trend; the two gold breakouts are drift candidates, I-023)** (Proven = knowledge/README.md; the holdout
exam comes before real money):
- **index_orb@v2** (NAS100 opening-range breakout; replaced v1 2026-10-09): 10Y +0.16R ±0.09 on 1,676; placebo p
  0.001; cost-fragile: break-even ~2-3 points of slippage a fill (audit A-25); NAS100 only (6 other opens failed).
- **supertrend_ema200_trend@v4** (H1/H4 Supertrend flip, EMA 200, the H4 trend; BTCUSD, XAUUSD; a 3-ATR stop, replaced
  v2 2026-10-09): 3Y +0.21 ±0.14 on 471, 5Y +0.14 ±0.11, 10Y +0.17 ±0.09 on 1,312; placebo p 0.015/0.001; 3x slippage
  10Y +0.135. Trades on the demo.
- **ger40_h1_dual_ma_long_trend@v1** (harvested; long GER40 at the 17:00 Berlin H1 close above SMA 185 and SMA 16, 67/185-
  point bracket, held up to a day; proven 2026-10-12): 3Y +0.26 ±0.13 on 283, 5Y +0.15 ±0.10, 10Y +0.11 ±0.07 on 950;
  direction placebo p 0.001, **timing placebo p 0.012 / 0.002** (buying at 17:00 any day: +0.01R), 3x slippage 10Y +0.074.
- **keltner_breakout@v3** (harvested; long on a close above the upper Keltner band, out below its mid-line, a 1.5-ATR stop;
  BTCUSD, XAUUSD, NAS100, XTIUSD, GER40 H1/H4; proven 2026-10-13): 3Y +0.11 ±0.07 on 1,748, 5Y +0.07 ±0.05, 10Y +0.05 ±0.04
  on 5,209; direction and **timing placebo p 0.001 / 0.001**. v6 on the demo. **v9 (+ the 12-month gate, 2026-10-17) the strongest:**
  3Y +0.21 ±0.09 on 981, 5Y +0.15 ±0.08, 10Y +0.12 ±0.06 on 2,205; score 3.13 / 2.68 / 2.98 vs v6 2.43 / 2.11 / 2.20; placebo and timing
  p 0.001; 3x slippage 10Y +0.075 ±0.058 (passes). The Lab's switch decides v6 → v9.
- **tokyo_fix_gotobi@v1** (harvested; short USDJPY/EURJPY/GBPJPY at the 09:55 JST fix on gotobi days, 25 min hold, 20-pip stop; proven 2026-10-15): 3Y +0.26 ±0.09 on 162, 5Y +0.17 ±0.04 on 813, 10Y +0.08 ±0.02 on 1,629; direction placebo p 0.001 (flipped -0.29R); **thin:** 3x slippage 10Y +0.026 ±0.023; GBPJPY loses on 10Y. On the demo (worked.md K-fx-001).
- **xauusd_h4_breakout_ema@v3** (harvested MQL5 rule: long gold on an H4 close above the 20-bar high, above the EMA 200, 2R;
  v3: only in a year up > 10%; proven 2026-10-18): 3Y +0.46 ±0.23 on 106, 5Y +0.42 ±0.22 on 111, 10Y +0.27 ±0.17 on 178;
  direction placebo p 0.001, **timing placebo p 0.005 / 0.038** (v1's 0.14 / 0.29: the gate turned the drift into a timed
  entry); 3x slippage 10Y +0.256. **Thin:** 3Y 106 trades, the 10% chosen on these data (ledger), one bet with the other gold longs.
- **xauusd_h4_donchian@v8** (the sibling rule: v7's +10% gate with a 1.5R target; proven 2026-10-19): 3Y +0.51 ±0.19 on 112, 5Y +0.51 ±0.18
  on 117, 10Y +0.34 ±0.15 on 189; direction and **timing placebo p 0.001 / 0.001**, 3x slippage 10Y +0.332. On the demo. **One bet with
  breakout_ema v4: the Book's marginal test -0.33 se** (it adds nothing beside its sibling).

**Where we stand (2026-10-19):** seven proven, but the Book (results/BOOK.md) says the gold longs are one bet: the next proven strategies must not move with gold and NAS100 (tokyo +1.63 se, supertrend +2.23 se are what diversify). 2026-10-18: six proven; **the strength law (K-trends-011) turned a drift candidate into a proven timed entry** (xauusd_h4_breakout_ema v3), and its other end shows at the open: index_orb earns nothing in quiet years (K-trends-013). 2026-10-16: **golden_master v10 is a drift candidate, not proven**: on one unit its timing p is 0.046 (5Y) but 0.085 (10Y), so its 10-year edge is the uptrend its filters allow, not the MACD trigger (the level-stop placebo had flattered it, p 0.001); five proven (index_orb, supertrend, ger40_h1_dual_ma_long_trend, keltner_breakout: thin,
tokyo_fix_gotobi: thin; only tokyo beats luck across the library, results/COMPARE.md) plus two gold drift candidates; the gold longs are one bet (they all lost in 2020-22). The Lab imports the free agents' drafts by itself: two of ~60 survived (the gold H4 breakouts), the rest are
archived or with the Inventor. Gold and NAS100 trends carry nearly every result of 2023-26; the 10Y decides.
Every improvement that worked is in knowledge/worked.md → Improvements that worked.

## Last runs
- Executor (Sonnet 5.5) · 2026-10-26 14:07 UTC · Lab not checked (Keeper's) · read the day plan's answers: built keltner_breakout v14, index_orb v6 (the kama gate wins), eu_close v5 (er05); ger40/keltner_d1/golden_master and the efficient-move formation dead (failed.md); 8 of 12 · waits on the three backfills
- Developer (Opus 5.5) · 2026-10-26 14:50 UTC · the Event Lab part 1 of 4 (T-204): config/events/<year>.yaml 2016-2026, `events.py` (one `Calendar`: minutes_to / minutes_since / on_day, local times) and `eventscheck.py` (`tradelab events check / derive / add`), docs/EVENTS.md · tested: 55 new tests, the derived US holidays, half days and expiries match `exchange_calendars` XNYS one for one (105 closures, 23 early closes), the full suite passes · left: no release date is in (every official source is blocked from the cloud) → T-206 PC only; part 2 (the engine) is T-207
- Executor (Sonnet 5.5) · 2026-10-26 07:50 UTC · Lab not checked (Keeper's) · built the day plan (5 files: 3 jobs, eu_close v4 long mirror, the efficient-move formation; 5 of 12), inbox 2 files cleaned (both drafts already archived by the Lab), 0 on the 3-day list; T-174 done (tolerance 0.05 in the switch gate) · waits on the plan's answers
- Inventor (Opus 5.5) · 2026-10-25 23:20 UTC · the plan: 3 bets, budget 12 (kama.er gate on keltner and four other trends; eu_close efficiency filter and long mirror v4; the efficient-move formation on FX, oil and non-US indices) · read: supertrend v15 (er > 0.3) 4.14 / 4.09 / 4.32, placebo and 3x pass (the Lab's switch); eu_close v2/v3 and the GER40/JP225 closes dead; pgo_exact needs more data
- Executor (Sonnet 5.5) · 2026-10-25 17:10 UTC · Lab not checked (Keeper's) · read the trend-efficiency answers: supertrend +er03 wins, built supertrend v15; keltner job refused again (budget 9 of 9 spent, handed over); inbox empty, 0 on the 3-day list; no Sonnet task doable (T-174 stopped, T-200 blocked) · waits on supertrend v15's backfill
- Developer (Opus 5.5) · 2026-10-25 14:07 UTC · invent: no build was ready (For the Developer's two wait for a rule that proves out, T-160 and T-144 part 2 blocked); built the demo's swaps in COSTS.md (TOOLS_AUDIT A-02 high: the Trader records each trade's swap, COSTS.md → Swaps per unit and night against config/costs.yaml; 4 new tests, 320 reached and the full suite pass); T-203 the Keeper's first read; no new big development (D-02 waits) · AI team: I-028 still waits for the owner
- Researcher (Sonnet 5.5) · 2026-10-26 05:00 UTC · quiet edition, no new data since Friday (CNN 21, crypto 54), K-mass-007 at nine closes; no new law, no new test
## Day plan

The Inventor overwrites it every night (INVENTOR.md 3, owner 2026-10-18): 3 to 6 bets with their exact builds and
decision rules, and the day's test budget; the Executor (EXECUTOR.md Task A) builds them, logs each step under its bet
and keeps the `Sent:` count. At most 45 lines.

## Day plan · 2026-10-26 (Inventor, Opus 5.5) · budget 12 · Sent: 8 of 12
Every job copied exactly; every new formation `status: untested` and `python -m tradelab.research.draftcheck <file>` clean; versions `tradelab validate` clean. The queue is empty (LAB.md): room for 12. **supertrend v15 (kama.er > 0.3) passed its own placebo (p 0.001 / 0.001, timing 0.001) and 3x slippage (10Y +0.413)**: the Lab's switch decides v13 → v15; nothing to build for it.
### Bet 1 · The efficiency gate on the other working trends (direction 1; the kind that just worked on supertrend)
Why: a breakout or trend entry in a choppy path fails; supertrend's +er03 removed trades earning ~+0.05 and lifted every score (4.14 / 4.09 / 4.32 vs 3.70 / 3.65 / 3.94). worked.md: a proven kind of change is tried on the others first.
- build now: control/jobs/trend-efficiency-keltner2.yaml = control/jobs/trend-efficiency-keltner.yaml with only filters `er03` and `er05` (drop chop50, chop618 and the `te_c` indicator); question "Does kama's efficiency ratio remove losing breakouts from keltner_breakout v13?" (5 variants, ~150 runs: under 200).
- build now: control/jobs/trend-efficiency-others.yaml: `job: filter`, question "Does kama's efficiency ratio > 0.3 remove losing entries from the other trend rules?", strategies [ger40_h1_dual_ma_long_trend@v6, keltner_d1_trend@v1, golden_master@v10, index_orb@v5], periods [3Y, 5Y, 10Y], indicators {`te_k: {fn: kama, length: 10}`}, filters {`er03: {long: "te_k.er > 0.3", short: "te_k.er > 0.3"}`}. Refused over 200 runs → split it one strategy a job, the same filter (each counts 1 of the budget).
- when each answers (per strategy): `+` filter score above base on 3Y, 5Y and 10Y, its `-` below base, ≥ 100 trades each → that family's next version = its tested parent + the indicator `te_k: {fn: kama, length: 10}` and `and te_k.er > 0.3` (keltner: `er05` instead if it wins all three periods over er03) on each open trigger, one change, lineage parent the tested version, changes ["entry: kama.er > 0.3"]. Names: keltner_breakout v14, ger40_h1_dual_ma_long_trend v8, keltner_d1_trend v5, golden_master v11, index_orb v6 (take the next free number if one exists). Its backfill and the Lab's switch decide. None passes on a family → one line in failed.md: "trend efficiency (kama.er) doesn't sort <family>'s entries (<+er03 10Y score vs base>)".
· 09:10 built control/jobs/trend-efficiency-keltner2.yaml and trend-efficiency-others.yaml (2 sent) → the rule waits for their answers.
· 14:07 read keltner2 (+er03 3.31/3.42/4.02 vs base 3.24/3.31/3.87, -er03 below; er05 below base) and others (index_orb +er03 2.44/2.84/3.63 vs 1.50/2.19/3.21, -er03 below; ger40, keltner_d1, golden_master below base → failed.md) → built keltner_breakout v14 and index_orb v6 (2 sent; the Lab's backfill and switch decide).
### Bet 2 · The European-close sell-off: an orderly fall is the forced one (directions 1, 11)
Why: eu_close_selloff_continuation_f v1 (10Y +0.21 ±0.13 on 313, 3Y 85) shorts NAS100/US500 at 11:30 New York after a 1-2% fall; wider bands diluted it (v2, v3). If the edge is European desks working sell orders, their fall is a steady path, not a spike: kama.er on M15 should sort it. And the long side was never measured.
- build now: control/jobs/eu-close-efficiency.yaml: `job: filter`, question "Does an efficient (orderly) morning fall carry the eu_close sell-off continuation?", strategies [eu_close_selloff_continuation_f@v1], periods [3Y, 5Y, 10Y], indicators {`te_k: {fn: kama, length: 10}`}, filters {`er03: {short: "te_k.er > 0.3"}`, `er05: {short: "te_k.er > 0.5"}`} (copy `long:` too if the job needs both keys: the same condition).
- build now: strategies/eu_close_selloff_continuation_f/v4.tsf.yaml = v1 + the mirror long (the index 1-2% **above** its 09:30 open at 11:30-11:45 New York → long, the same stop, target and exit; lineage parent v1, origin lab, changes ["+ the long mirror: a 1-2% rise at the European close"]).
- when the job answers: a `+` filter with a higher 10Y and 5Y score than base and its `-` below base → v5 = v1 + that filter on the short trigger (3Y may stay < 100: say so in the log); none → failed.md: "kama.er doesn't sort the eu_close sell-off".
- when v4 answers: its longs (BACKFILL by side, or the 10Y total minus v1's) ≤ 0 → archive v4, failed.md: "the European-close rise doesn't continue: the effect is the sell-off only"; v4 score above v1 on 3Y and 5Y with ≥ 100 trades on each → the Lab's placebo and switch decide, For the Inventor.
· 09:10 built control/jobs/eu-close-efficiency.yaml and strategies/eu_close_selloff_continuation_f/v4 (the long mirror), 2 sent → the rules wait for the answers.
· 14:07 read eu-close-efficiency: er05 beats base on 5Y/10Y (1.82/2.66 vs 1.21/2.49; 3Y 1.36 vs 1.11, 62 trades <100), -er05 below → built eu_close_selloff_continuation_f v5 (1 sent). er03 not better. v4 (long mirror) 3Y/5Y score 0.71/0.85 below v1's 1.11/1.21, 10Y 2.51 vs 2.49, longs +0.07R/tr on 262 added: not ≤ 0, not above v1 → stays under test, the Lab's placebo answers.
### Bet 3 · Invention: a large order worked over hours leaves an efficient path (directions 1, 2, 11)
Why: a fund that must buy or sell a large position (a hedge, a rebalance, a liquidation) slices it over hours; the price walks one way with few retracements and keeps walking until the parent order is done. The efficiency ratio sees the slicing (net move ≈ path walked) before the order ends. Not a repeat: failed.md has no efficiency-ratio rule; the momentum rules we lost on enter on the size of a move, this enters on its shape. On FX, oil and the non-US indices: off the gold / NAS100 bet the Book wants out of. Costs: H1 ATR on the majors 10-20 pips vs a round trip under 1.5; JP225 and XTIUSD the mini-backtest decides.
- build now: formations/efficient_move_continuation.yaml: kind continuation, name "A one-way, efficient H1 path keeps going (a large order worked over hours)", source {type: lab, ref: "Inventor 2026-10-26: order slicing leaves an efficient path"}, market {symbols: [EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, USDCHF, GER40, UK100, JP225, XTIUSD], timeframes: [H1, H4]}, session {timezone: Europe/London, windows: [["07:00", "20:00"]]}, indicators {`te: {fn: kama, length: 10}`, `atr: {fn: atr, length: 14}`}, params {er_min: 0.6}, detect long: `te.er > $er_min and te.er[1] <= $er_min and close > close[10]`, short: `te.er > $er_min and te.er[1] <= $er_min and close < close[10]`, claim {horizon_bars: 12, direction: with, move_atr: 1.0}, status untested.
- when it answers: edge or a good verdict → the Lab makes the strategy by itself (log it, For the Inventor); inconclusive → the Lab's `_wide`; rejected but its inverse moved (reversal) → For the Inventor with the inverse's line; both rejected → failed.md: "an efficient H1 path doesn't continue after costs (<the verdict line>): ER sorts trends we already hold, it doesn't start one".
· 09:10 built formations/efficient_move_continuation.yaml (1 sent) → waits for its verdict.
· 14:07 verdict rejected (excess +0.01R, as a trade -0.11R after costs on 21,590; the Lab archived it, no inverse line) → dead, failed.md line written.
### Also today (no budget)
- pgo_exact (needs_more_data) and pgo_exact_f (10Y +0.07 ±0.07 on 1,077; the climb: noise): nothing from me; the archive rule decides.
- The 7-day list (btc_asia_drift_us_open, crypto_multi_lookback_trend, ftse_rebalance_auction_short, gold_treasury_regime_momentum, xagusd_h1_ema_cross …) and the inconclusive `_wide` formations: no versions, no `# iterating`; the archive rule decides.

## For the Inventor

Handoffs from the Executor (EXECUTOR.md: an answer the day plan didn't foresee, a tool that is wrong, a question about a
working strategy, code to build) and the Researcher's proven laws that could trade (`(Researcher)` lines, RESEARCHER.md 3), at most
3 lines each; the Inventor makes each a bet or declines it, and removes what it took.

## For the Executor

Handoffs from the Inventor (an Executor task it saw undone), at most 3 lines each; the Executor removes what it did.
- (Researcher 2026-10-25) The gold sizing question is decided: no switch, no strategy removed. Sizing is `mode: auto` and the risk book's verdict is hrp, which already gives xauusd_h4_donchian@v8 and breakout_ema@v4 the cluster weight; the Book exam (BOOK.md) shows hrp costs a little score (+7.44 vs +8.09) for a smaller fall (16 vs 22 sd). Nothing to apply; leave both on the demo.
- (Keeper 2026-10-21 10:50) Free research still gives no answer: `harvester_ping` NO ANSWER before and after one restart (the 10-20 and 10-18 lines about an expired key are out of date: `auth_status` 10:29 says the OpenCode login works, no login failure in the log, so the free model is slow or down). Topics time out ("gave no result (timeout)", 09:39 UTC); failed twice: book-diversifiers-fx-rates-commodity-trend-after-costs, strong-year-trend-gate-time-series-momentum-evidence, repo-strategy-search-overfitting-controls, tokyo-fix-usdjpy-daily-flow-evidence-beyond-gotobi. The choice of free model is the owner's.
- (Keeper 2026-10-21 10:50) Bar top-up: four warnings at 04:16 UTC, `HTTP 503: BLOCKED_PAYLOAD_TYPE: You are being rate limited` (GBPUSD, GER40, JP225, NAS100; research log). Bars stay fresh (doctor passes); watch whether it repeats. PLAN.md was 203 lines without the Day plan (limit 200): the Keeper cut its oldest Done block (2026-10-18 23:10, the dead items are in knowledge/failed.md and git).
- (Developer, 2026-10-15) Topics by yield: `tradelab research sources` lists the harvested families whose 10Y interval is above 0 (ger40_h1_dual_ma_long_trend, tokyo_fix_gotobi, keltner_breakout ...); their topic ids (portfolio.yaml comments) name the platforms that pay: give those platforms the next deeper scans.

## For the Developer

The toughest builds, marked by the Inventor (INVENTOR.md task 4), toughest and most valuable first; one line each
pointing to its task, with why it matters. The Developer (DEVELOPER.md) takes the top one that isn't blocked.
- (Developer) The VIX signal (T-153 part b): the broker lists no VIX-like symbol (178 searched, 2026-10-25), so it needs an outside source (the free agents' topic `vix-free-daily-history-source`).
- (Developer) The Event Lab part 2 (IDEAS.md D-02, T-207): `minutes_to("FOMC")`, `minutes_since("CPI")` and `event("US_HOLIDAY")` in the engine, unknown (not false) where the calendar is silent. Why: part 1 (the calendar, 2026-10-26) is on `main`, and nothing can read it yet; the US holidays and expiries are already in, so part 2 does not wait for the release dates (T-206, PC only).
- (Developer) The mood on the Trader: the `sentiment` indicator is unknown there (its image has no results/), so a mood rule
  that proves out can't trade; it needs the daily reading in the bundle or the Trader's own read (a new data source for the
  Trader: IDEAS.md first). Only worth it once a mood formation or filter passes.
- (Developer) Other symbols on the Trader: a rule reading `close@XAGUSD` / `symbol:` backtests now, but the Trader's tracks
  stay NOT_EVALUATED (its feed loads one symbol; trading.py drops the "XAGUSD:H1" keys). Needs the feed to load them and the
  bar closes to line up across symbols. Only worth it once such a rule proves out.

## Inventions

The Inventor's current work (INVENTOR.md, tasks 2 and 3): each idea with its hypothesis and mechanism, its test,
what would prove or kill it, then `· <date>: <what was done, what's left>`; a strategy that works in every period is
marked `works:`. A family still being worked on has `# iterating: <why>` on its control/portfolio.yaml line.

1. **works: supertrend_ema200_trend.** BTCUSD, XAUUSD; **v13 (the 12-month gate at ±10%) on the demo**, 3.70 / 3.71 / 3.94, its shorts pay
   (10Y +0.288 on 129); the Book's best diversifier (+2.23 se). **v15 (+ kama.er > 0.3) 4.14 / 4.09 / 4.32**, 10Y +0.45 ±0.16 on 440,
   placebo, timing p 0.001, 3x 10Y +0.41 (2026-10-25): the Lab's switch decides; the gate goes to the other trends (Day plan 10-26). Dead: entry filters, break-evens, other bands, calm vol, new markets, v12,
   v14 (vol gate), other stops (2-5 ATR, 10-19). **Lesson: a filter wins only when it removes ~0 or losing trades.**
2. **works: index_orb.** **v5 (skip quiet years, K-trends-013) on the demo**, 1.50 / 2.19 / 3.21; cost-fragile (break-even ~2-3 points;
   the demo's measured NAS100 slippage is far above it: direction 10). Dead: entry filters, premarket trend, v3, v4, other opens (even in
   strong years).
7. **works: the gold H4 breakouts** (harvested: xauusd_h4_breakout_ema, xauusd_h4_donchian; long gold above the EMA 200 on an H4 20-bar high).
   The year > +10% gate made the drift a timed entry (v3 proven 10-18), the 1.5R target raised both (breakout_ema v4, **donchian v8 proven
   10-19**); dead: v2-v5 filters, new markets, expanding vol, the vol gate. **One bet** (Book -0.33 se): no more gold-long versions.
9. **candidate, the drift: golden_master** (harvested; XAUUSD H1 MACD-below-zero pullback above the EMA 200, long only). v7
   (break-even 1.5R, 4R) 2.67 / 2.47 / 1.17; lost: v2, v3, v5, v6, v8, v9, other markets, M30, H4, levels, break-evens. **v10** (+ the
   D1 SMA 200 gate) 3Y +0.43 ±0.27 on 141, 5Y +0.36 ±0.23, 10Y +0.18 ±0.17 on 311, score 2.54 / 2.50 / 1.68 (no switch).
   · 2026-10-16 11:40: timing on one unit p 0.046 (5Y) / **0.085 (10Y)**: the drift, not proven; new markets lose (10Y -0.138 on 1,580).
10. **promising: crypto_donchian_trend** (harvested; BTCUSD, ETHUSD H4, the D1 20-day breakout): v2 (the paper's mid exit)
   10Y +0.54 ±0.39 on 126, < 100 trades on 3Y/5Y; v3 (10-day) worse. Two coins can't reach 100: waits for a wider idea.
   · 2026-10-17: **v4 dead** (v2 + a gated mirror short): 1.53 / 1.52 / 1.70 vs v2 1.39 / 1.80 / 2.20, its 37 shorts ~-0.35R (K-trends-010).
   New markets were answered 2026-10-11 (v1 on 6: 10Y +0.20 ±0.26): no road to 100 trades; it waits for a wider idea.
12. **works: ger40_h1_dual_ma_long_trend** (proven 2026-10-12; the trend at the cash close, Lou, Polk & Skouras 2019). GER40 H1
   only; **v6 (260-point target) on the demo**, 3.57 / 3.03 / 3.01; v2-v5 below v1; calm cuts and v7 (the 12-month gate: 3.57 / 3.35 /
   2.84, the cut trades earn +0.073) no switch. A broken 3-touch level before the close +0.375R on 131 (10Y) but 65 on 5Y: read later.
14. **works: keltner_breakout** (harvested; long on a close above the upper Keltner band, out below its mid-line). v3 proven; v6
   (2.5 band) on the demo. Lost or no help: v2, v5, v7 / v10 (mirror shorts), new markets, length, trend filters, M30, levels, break-evens,
   stops, vol regime, mood and dollar gates, other bands; oil loses (dropping it is selection: refused). **v9 (+ the 12-month gate) 3.13 /
   2.68 / 2.98**, every test passed; v11 (+25%) 3.46 / 3.41 / 3.71, v12 (+ the month up) 3.64 / 3.27 / 3.31. · 2026-10-18: **v13 (the gate in
   vol units, removed -0.109 on 491) 3.24 / 3.21 / 3.87**, above v9 on every period: its placebo and the Lab's switch decide; 0.75 vol is
   no better (trend-volk-fine: 3.31 / 3.66 on 5Y / 10Y).
16. **keltner_d1_trend** (2026-10-15, invented, direction 2): an H4 close above the daily Keltner band (20, 2 ATR), out at the daily
   mid-line, 8 markets; the trend funds' daily systems buy for days. **promising**: v1 3Y +0.29 ±0.25 (131), 5Y +0.28 ±0.20, 10Y
   +0.12 ±0.13 (377); trigger real (timing p 0.002 / 0.003). v2 (1.5 band), v3 (the gate: lower 5Y), 2.5/3.0 bands (< 100 on 3Y) no.
   · 2026-10-17: **v4 dead** (gated mirror short: its 112 shorts ~-0.17R): the evidence of 27. Its regime job (refused: name clash) runs again.
18. **works: tokyo_fix_gotobi** (proven 2026-10-15). Dead: v2, v4 (40 min), v3 mixed, long into the fix; every day pays but the 10th
   (no version: picking days). **v5 (30-pip stop) above v1 on every score (3.63 / 4.60 / 3.79 vs 3.33 / 4.41 / 3.35)**, placebo and
   3x pass, **pinned on the demo 2026-10-20** (its timing p 1.000 is "not measurable").
   · 2026-10-21: v6 (every weekday) 10Y -0.02 on 7,770 and v7 (the other weekdays) -0.04 on 6,141: **the gotobi settlement is the edge**.
26. **The 12-month gate as a law of our trend rules** (2026-10-17, K-trends-009 / -011; directions 1, 9 part 3): entries against the year's
   return earn ~0, and the edge grows with the move. Dead: new markets (even in strong years), gold-dollar and dip-resume gates, other
   lookbacks; pullback rules (golden_master, ger40, keltner_d1) want moderate years. Kept: the gold breakouts (+10%: v7, v3 proven),
   nas100_macd_session (v3 % gate, **v4** vol gate: removed 10Y -0.118 on 165). · 2026-10-18: index_orb's exception is the quiet year
   (K-trends-013); job **year-strength-flow-trades** asks whether tokyo and the GER40 close share it. **New: the month turn (K-trends-014)**:
   formations cta_month_turn_strong_year and its mid-month control (do the monthly trend books add on the turn in a strong year, or is it
   the drift?). Baselines: **`mom12v`** (hold while the year is up > 0.5 vol): direction 9 compares the gate with plain holding.

28. **The hedgers' dollar into the month-end fix** (2026-10-22, invented, directions 1, 11): on the month's last day, 14:00 → the 16:00
   London fix, the dollar falls after a month US stocks rose (and rises after one they fell): foreign equity holders re-balance their
   hedges at the fix (Melvin & Prins 2015). Formations fix_hedge_usd_quote / _base; proof: a good verdict, then the strategy's placebo.

29. **promising: eu_close_selloff_continuation_f** (2026-10-22, the Lab's strategy from a harvested formation; direction 11): short NAS100/US500 at
   11:30 New York after a 1-2% fall from the open (European de-risking into their close). 10Y +0.21 ±0.13 on 313, 3Y 85. · 2026-10-25: v2 / v3 (wider bands) and the GER40 / JP225 closes dead: a US-afternoon effect in the 1-2% band. · 10-26: an ER filter, the long mirror v4.
30. **The efficient path** (2026-10-26, invented): a large order sliced over hours leaves net move ≈ path walked (kama.er); formation efficient_move_continuation on FX, oil, non-US indices H1/H4.

## Waiting for the Lab

- (Executor 2026-10-26 14:07) sent: keltner_breakout v14, index_orb v6, eu_close_selloff_continuation_f v5 (backfills).
- (Executor 2026-10-26 07:50) sent: trend-efficiency-keltner2, trend-efficiency-others, eu-close-efficiency (jobs); eu_close_selloff_continuation_f v4 (backfill); efficient_move_continuation (formation).
- (Executor 2026-10-25 17:10) sent: supertrend_ema200_trend v15 backfill.
- (Executor 2026-10-25 12:10) sent: trend-efficiency-keltner, trend-efficiency-supertrend (the first single job was refused at 378 runs).
- (Executor 2026-10-22 12:10) nothing sent; all four of today's tests answered (both formations rejected, both jobs ≤ 0 on 10Y).
- (Executor 2026-10-21 01:10) sent: tokyo_fix_gotobi v6 and v7 backfills, crypto_coin_rotation v1 backfill, xrp-wide-band-width.

## Research plan

The Executor alone keeps the free agents' topics full (EXECUTOR.md task 5: topics chosen from this plan's bets, directions and builds); the Inventor's own questions (`for: inventor`)
go on top; the owner's (`for: owner`) are saved in TODO.md → For you.
- **Now:** the strategy databases (TradingView, MQL5, cTrader, ProRealCode, QuantConnect; ProRealCode gave the first
  proven harvest, ger40_h1_dual_ma_long_trend: scan it deeper for index rules), economics effects with a reason and a size.
- **Sent 2026-10-15 (Keeper):** method-shuffled-paths-robustness-test (direction 6: T-82), method-many-rules-false-discovery-control (direction 8: which scan lines are luck), method-correlated-drift-bets-risk-budget (direction 9 part 3), slow-trend-monthly-rebalance-after-costs (direction 2), levels-close-confirmed-break-and-flip-evidence (direction 3). The five failed topics of 2026-10-13 are still listed for the Executor.
- **Next:** a platform that yields a strategy surviving our backfill gets a deeper second scan; an economics
  effect larger than our costs out of sample becomes a formation with its knowledge rule.

## Directions (the Inventor's: pick the top one that isn't waiting)

1. **Evolve the two proven strategies** (task 2): one change per version, the kinds that worked first (the next
   timeframe up must agree), then exits, cost robustness, filters; research-job sweeps for one parameter.
2. **Slow, low-turnover designs** (owner, 2026-10-06: H1 to monthly welcome): fewer, larger moves that costs can't
   eat; skip the expensive hours (rollover, news minutes).
3. **Levels, v2: the lifecycle** (direction 1 since 2026-10-06): touches and youth (Chung & Bellotti), a
   close-confirmed break that flips or expires a level; a formation before any strategy (v1 failed everywhere).
4. **Fibonacci retracements**: **closed 2026-10-16** (61.8% bounce -0.03R excess on 16,949 events, its 70% control the same, the deep
   continuation and the reaction before it: the number carries nothing).
5. **Other session opens for index_orb's idea**: closed (every open tried failed) unless a new reason appears.
6. **Evolve the evolver**: the climb replaced the search (T-69, 2026-10-09); read its first chains in
   results/EVOLUTIONS.md; next: a "jump" variant to the level the MFE hints point to if one-step moves are too slow,
   and the shuffled-paths test (T-82).
7. **GitHub repos for the technical side** (owner, 2026-10-05): research/REPOS.md, scanned by `repo-*` topics.
8. **Formation discovery** (owner-approved 2026-10-09, I-021): parts 1-4 done 2026-10-12/13 (the scan, the `shape`
   candidates, their test: 10 rejected; the 16 Formationer symbols on H1/H4, paced; results/formations/discover/INDEX.md).
   Next: take out the lines that stop paying (each costs ~10-24 BH trials).

9. **Long-term investing: its own research section** (owner, 2026-10-12): if holding gold long is among the best
   investments of the decade, do it. Drift strategies (gold breakouts, buy-and-hold, slow long-only trend rules) get
   their own track, on one yardstick with the day-trading ones (swing score + worst drawdown, I-024). Parts: (1)
   baselines (**done 2026-10-12**: results/BASELINES.md: hold, `sma200`, `mom12` per symbol, 3Y/5Y/10Y after costs and
   swaps); (2) one comparison page (**done 2026-10-14**: results/COMPARE.md: each long-only version per track against
   holding its symbol, every version against its random entries); (3) risks: drift bets fail together, size them as one bet, test the years the trend fell (**started 2026-10-15**: Inventions 17); **the risk book** (results/RISK.md, 2026-10-15) measures who is one bet and sizes the demo by itself; (4) the verdict
   for the owner: does a long-term book beat the day-trading one per unit of swing, in what share. Not counted in the
   10 proven (I-023) until the owner says how the two books are scored.
10. **The Execution Lab** (owner-chosen 2026-10-15, IDEAS.md D-03; the Developer's): pay less for the same signals (2026-10-18: **a limit at the signal lost to the market entry on all five demo versions**: market entries stay, part 4 waits for a reason): (1) measured costs (T-157 **done 2026-10-16**: results/COSTS.md nightly; NAS100's
   demo slippage is ~10x the model, job index-orb-v2-measured-slippage), (2) limit entries in the backtester (T-158 **done 2026-10-17**: `order: {type: limit, offset_ticks, wait_bars, then}`, a trade-through fills), (3, 5) the execution job and results/EXECUTION.md (T-159 **done 2026-10-18**: `job: execution`, five jobs for the demo versions; T-173 reads them), (4) the Trader (T-160, once a best entry is switched in).
11. **The Book: strategies judged and sized as one portfolio** (owner-chosen 2026-10-18, IDEAS.md D-01; **managed by the Researcher**, built by the Developer):
   (1) daily R streams of every candidate version (results/data/daily_r.csv); (2) the map: correlation and clusters over 10Y and in
   the bad years, results/BOOK.md; (3) the marginal test: a candidate is worth trading when it raises the book's swing score at
   equal swing (paired, with its standard error), `decide.book_marginal`; (4) allocation: hierarchical risk parity or equal risk
   contribution inside the owner's caps, a cluster capped like one strategy, through control/sizing.yaml; (5) the book's own exam
   (its placebo, worst drawdown in days, the years the trend fell); (6) a panel card. State: **parts 1-2 done 2026-10-18** (research/book.py, `tradelab book`: results/data/daily_r.csv,
   results/BOOK.md, daily; the Keeper checks the first one, T-184); **part 3 done 2026-10-19** (the marginal test `decide.book_marginal`: BOOK.md → The marginal test, each candidate against the demo book and each demo member leave-one-out, ranked by the gain in se with BH over the batch; the Keeper checks the first, T-189); **part 4 done 2026-10-20** (allocation: hierarchical risk parity in the risk book, `hrp`, each one-bet cluster capped at one strategy's swing; control/sizing.yaml applies it when the demo verdict says `hrp`; today's verdict stays equal_swing: hrp's drawdown on the unseen half is larger; the Keeper checks, T-190); **part 5 done 2026-10-20** (the book's exam: BOOK.md → The book's exam, the demo and wide books at equal swing and hrp: placebo of 1,000 random-sign books, worst drawdown peak → recovery in days, the score in 2018 and 2020-22; the Keeper checks, T-191; the Researcher decides from it whether hrp replaces equal swing); **part 6 done 2026-10-21** (the panel's Book card on the Strategies page: the books and their exam, who raises the demo book, who is one bet, every member; the Keeper checks, T-193): **all six parts built**; what's next is the Researcher's (For the Developer, when a new part is needed).

## Knowledge rules and their tests

Every rule in knowledge/ names its test (since 2026-10-06); `tradelab knowledge check` lists their state; a new
rule gets its test in the same run (CLAUDE.md, Rules of work 11).

## Done

- 2026-10-25 23:20 · Dead: eu_close wider bands (v2, v3) and the close sell-off at GER40 / JP225 (failed.md). Built on: supertrend v15's efficiency gate → the other trends.
- 2026-10-24 23:30 · Answered: the gold sizing question (breakout_ema v4 and donchian v8 are one bet) is the Book's, the Researcher's (direction 11: hrp caps a cluster at one strategy's swing); no switch from me.
- 2026-10-22 12:10 · Dead: the hedgers' dollar into the month-end fix (both formations rejected), band_ibs and three_red on GER40 / UK100 / JP225 (dip-buying is a US index effect).
- 2026-10-23 14:20 · Fixed: COSTS.md priced a market entry without the Trader's delay (A-25): it now pays slippage + drift, so its proposals can't make backtests cheaper than the open really costs.

