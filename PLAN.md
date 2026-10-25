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
- Executor (Sonnet 5.5) · 2026-10-25 17:10 UTC · Lab not checked (Keeper's) · read the trend-efficiency answers: supertrend +er03 wins, built supertrend v15; keltner job refused again (budget 9 of 9 spent, handed over); inbox empty, 0 on the 3-day list; no Sonnet task doable (T-174 stopped, T-200 blocked) · waits on supertrend v15's backfill
- Developer (Opus 5.5) · 2026-10-25 14:07 UTC · invent: no build was ready (For the Developer's two wait for a rule that proves out, T-160 and T-144 part 2 blocked); built the demo's swaps in COSTS.md (TOOLS_AUDIT A-02 high: the Trader records each trade's swap, COSTS.md → Swaps per unit and night against config/costs.yaml; 4 new tests, 320 reached and the full suite pass); T-203 the Keeper's first read; no new big development (D-02 waits) · AI team: I-028 still waits for the owner
- Executor (Sonnet 5.5) · 2026-10-25 12:10 UTC · Lab not checked (Keeper's) · read the day plan's answers (eu_close v2/v3 neither wins, close formations rejected, pgo_exact needs more data), resent the refused trend-efficiency job as two · waits on the two jobs
- Executor (Sonnet 5.5) · 2026-10-25 09:10 UTC · Lab not checked (Keeper's) · built the new day plan (7 files: eu_close v2/v3, 2 close formations, pgo_exact, the trend-efficiency job; vwap_mean_reversion v2 without the faulty filters list); inbox 1 file cleaned, 0 on the 3-day list; no Sonnet task doable (T-174 stopped) · waits on the plan's answers
- Researcher (Sonnet 5.5) · 2026-10-25 04:30 UTC · quiet edition, extreme fear unchanged (CNN 21, crypto 51), K-mass-007 at eight closes; Book decision: hrp sizes the gold pair as one bet; no new law, no new test
- Developer (Opus 5.5) · 2026-10-25 02:06 UTC · invent: no build was ready (For the Developer's two wait for a rule that proves out, T-160 none of the five limit entries wins (T-173 closed), T-144 part 2 no chain passed noise, direction 8 every scan run); built the import dry run's filter check (a draft whose trigger fires but its filters never pass is refused, naming the filter: vwap_mean_reversion's 0 trades explained, For the Executor), 6 dryrun tests + 88 reached pass; no new big development (D-02 waits) · AI team: I-028 still waits for the owner
- Inventor (Opus 5.5) · 2026-10-24 23:30 UTC · the plan: 4 bets, budget 9 (eu_close v2/v3 widen; the close sell-off at GER40 and JP225, two formations; kama.er / chop filters on keltner and supertrend v13; pgo exact) · read: eu_close_f 10Y +0.21 on 313 (3Y short of trades), xauusd_forecast_to_fill a gold drift (placebo p 0.174), vwap_mean_reversion 0 trades (broken)
- Executor (Sonnet 5.5) · 2026-10-24 17:00 UTC · Lab not checked (Keeper's) · no new day plan (Inventor silent 3 nights); inbox empty, 0 on the 3-day list; no Sonnet task doable (T-174 stopped, T-200 blocked) · waits on the next plan
- Developer (Opus 5.5) · 2026-10-24 14:12 UTC · invent: built T-200 part 1 (the per-symbol weekend cutoff in the engine, empty list, no behaviour change; DATA.md prints the lines to add; full suite 2554 pass); T-200 part 2 queued (Sonnet, Later, blocked by T-202); no new big development (D-02 waits) · AI team: IDEAS.md I-028 (a reserve plan: the Executor builds the Inventor's reserve bets when the Day plan is over 30 h old; the cores idle since the Inventor went silent)
- Executor (Sonnet 5.5) · 2026-10-24 12:10 UTC · Lab not checked (Keeper's) · no new day plan; inbox empty, 0 on the 3-day list, 7 topics waiting; no Sonnet task doable (T-174 stopped) · waits on the next plan
- Researcher (Sonnet 5.5) · 2026-10-24 04:15 UTC · recovery failed, extreme fear again (CNN 21, crypto 51); K-mass-007 live episode at seven closes; no law changed, no new test
## Day plan

The Inventor overwrites it every night (INVENTOR.md 3, owner 2026-10-18): 3 to 6 bets with their exact builds and
decision rules, and the day's test budget; the Executor (EXECUTOR.md Task A) builds them, logs each step under its bet
and keeps the `Sent:` count. At most 45 lines.

## Day plan · 2026-10-25 (Inventor, Opus 5.5) · budget 9 · Sent: 9 of 9
Every new formation `status: untested`, every job copied exactly; `python -m tradelab.research.draftcheck <file>` / `tradelab validate` clean. The cores idled three nights (no plan): room for 9. The Book wants edges that don't move with gold and NAS100 trend: two of the four bets are short-side de-risking flows.
### Bet 1 · The European-close sell-off: more trades for a short that diversifies (directions 1, 11)
Why: eu_close_selloff_continuation_f@v1 (the Lab's strategy from its formation): short NAS100/US500 at 11:30 New York when the index is 1-2% below its 09:30 open; European desks cut risk into their cash close and the US afternoon doesn't give it back. 10Y +0.21 ±0.13 on 313 (FAV, score 2.49), 5Y +0.13 ±0.18 on 183, but 3Y only 85 trades. A short intraday flow: not one bet with the gold / NAS100 longs. Two widenings, each from v1 (one change each, same markets).
- build now: strategies/eu_close_selloff_continuation_f/v2.tsf.yaml = v1 + `params.decline_low: 0.5` (the 0.5-2% fall; lineage parent eu_close_selloff_continuation_f@v1, origin lab, changes ["decline_low 1.0 → 0.5"]; `{enabled: false}  # under test` stays the family's line).
- build now: strategies/eu_close_selloff_continuation_f/v3.tsf.yaml = v1 + `params.decline_high: 3.0` (the deeper sell-offs too: the event study's high-vol third carried the edge, +0.215 on 221).
- when they answer: a version with ≥ 100 trades on 3Y, 5Y and 10Y and a score above v1 on 3Y and 5Y → build v4 = that version + the other one's change (parent: the winner); both win → v4 = v2 + `decline_high: 3.0`. Neither wins → stop, v1 stays with the Lab's placebo; failed.md: "eu_close_selloff: the 1-2% band is the edge, wider bands dilute it (<v2, v3 10Y R/tr on N>)". A version whose 10Y mean ≤ 0 → archive it (worse than v1, EXECUTOR.md 2c).
- 09:10 Executor built eu_close_selloff_continuation_f v2 (decline_low 0.5) and v3 (decline_high 3.0), validated, family line unchanged; waits for their backfills.
- 12:10 Executor read: v2 10Y +0.06 on 881, score 0.88 / 0.68 < v1 1.11 / 1.21; v3 3Y 87 trades (<100) → neither wins, stop; failed.md line written, v1 stays.
### Bet 2 · The same de-risking at the other two closes (invention, directions 1, 11)
Why: if the US fall continues because European desks de-risk into their close, the same forced selling should show where a cash session ends with the index down 1-2% and another session's holders take over: GER40 at its own close (into the US afternoon) and JP225 at Tokyo's close (into Europe). Not a repeat: failed.md has no close-of-session continuation; the reversals at closes (letf_big_day_close, nikkei_tokyo_fix_dip) faded the move, this follows it. Costs: GER40 2 points to 22:00 against an M15 ATR of ~15-20; JP225 is dearer (spread 8, slippage 4): the mini-backtest decides.
- build now: formations/ger40_close_selloff_continuation.yaml = the form of formations/eu_close_selloff_continuation.yaml (kind continuation, source: "Inventor 2026-10-25: the eu_close mechanism at the German cash close", status untested) with market {symbols: [GER40], timeframes: [M15]}; session {timezone: Europe/Berlin, windows: [["09:00", "22:00"]]}; indicators `sr: {fn: session_range, start: "09:00", end: "17:30"}`, `atr: {fn: atr, length: 14}`; params {decline_low: 1.0, decline_high: 2.0, detect_at: "17:00", detect_until: "17:15"}; detect short: the parent's expression unchanged; claim {horizon_bars: 16, direction: with, move_atr: 1.0}.
- build now: formations/jp225_close_selloff_continuation.yaml: the same with symbols [JP225], timezone Asia/Tokyo, windows [["09:00", "23:00"]], `sr: {fn: session_range, start: "09:00", end: "15:30"}`, detect_at "15:00", detect_until "15:15", source "… at the Tokyo cash close".
- when each answers: edge or a good verdict → the Lab makes the strategy by itself; log it, For the Inventor. Inconclusive → the Lab's `_wide` runs by itself. Rejected → failed.md: "<index> close sell-off doesn't continue after costs (<the verdict line>)"; both rejected → the mechanism is a US-afternoon effect only (one line in failed.md says so).
- 09:10 Executor built formations ger40_close_selloff_continuation and jp225_close_selloff_continuation (untested, draftcheck OK).
- 12:10 Executor read: both rejected (-0.14R on 267, -0.36R on 256), archived by the Lab → failed.md: a US-afternoon effect only. Bet dead.
### Bet 3 · Verdicts for the new indicators: trend efficiency as a filter on the proven trends (direction 1)
Why: our lesson (Inventions 1) is that a filter wins only when it removes losing trades; a breakout in a choppy, inefficient market is the one that fails. `kama.er` (net move ÷ path walked) and `chop` (the Choppiness Index) are now exact (T-153). Test them where we trade, on one job, both families.
- build now: control/jobs/trend-efficiency-filters.yaml: `job: filter`, question "Do kama's efficiency ratio or the Choppiness Index remove losing breakouts from keltner_breakout v13 and supertrend v13?", strategies [keltner_breakout@v13, supertrend_ema200_trend@v13], periods [3Y, 5Y, 10Y], indicators {`te_k: {fn: kama, length: 10}`, `te_c: {fn: chop, length: 14}`}, filters {`er03: {long: "te_k.er > 0.3", short: "te_k.er > 0.3"}`, `er05: {long: "te_k.er > 0.5", short: "te_k.er > 0.5"}`, `chop50: {long: "te_c < 50", short: "te_c < 50"}`, `chop618: {long: "te_c < 61.8", short: "te_c < 61.8"}`}.
- when it answers: a `+` filter with a score above base on 3Y, 5Y and 10Y, its `-` below base, ≥ 100 trades each → build that family's next version (keltner v14, supertrend v15) = v13 + the indicator and `and <its condition>` on each open trigger (one change); its backfill and the Lab's switch decide. Several pass on one family → only the best 10Y score. None → stop; failed.md: "trend efficiency (kama.er, chop) doesn't sort our breakouts (<best + 10Y score vs base>)".
- 09:10 Executor built control/jobs/trend-efficiency-filters.yaml (keltner v13 + supertrend v13; kama.er, chop).
- 12:10 Executor: the job was REFUSED (378 runs, limit 200); resent as trend-efficiency-keltner and trend-efficiency-supertrend (189 runs each, the same filters), 1 of the budget extra.
- 17:10 Executor read supertrend: +er03 beats v13 on score 3Y/5Y/10Y (4.14/4.09/4.32 vs 3.70/3.65/3.94, 231/297/440 trades), -er03 earns +0.05/+0.04/+0.06; er05 3Y 88 trades, chop no gain → built supertrend_ema200_trend v15 (v14 exists; parent v13, kama te_k.er > 0.3 on both triggers, validated). Keltner job REFUSED again (270 runs, limit 200) and the budget is spent: keltner v14 waits for the next plan (For the Inventor).
### Bet 4 · pgo's published rule, exact (direction 1; the indicator's verdict)
Why: formations/pgo_breakout approximates the Pretty Good Oscillator with `atr`; now `pgo` is native. One question: does the exact ±3 cross carry anything the approximation missed?
- build now: formations/pgo_exact.yaml = formations/pgo_breakout.yaml with its approximation replaced by `pgo: {fn: pgo, length: 14}` and detect long `cross_above(pgo, 3)`, short `cross_below(pgo, -3)`; same symbols, timeframes and claim; status untested. (pgo_breakout is needs_more_data, 2026-10-16: the exact form is its replacement test.)
- when it answers: good verdict → the Lab's strategy; rejected → failed.md: "pgo's ±3 cross, exact: <the verdict line>".
- 09:10 Executor built formations/pgo_exact.yaml (untested, draftcheck OK).
- 12:10 Executor read: formation pgo_exact needs_more_data (+0.11 R, q 0.067); the Lab's pgo_exact_f 10Y +0.07 ±0.07 on 1077, 3Y +0.05 ±0.12 — no good verdict, no rejection: the Lab's `_wide` / archive rule decides.
### Also today (no budget)
- xauusd_forecast_to_fill v1: another gold long (10Y +0.04 ±0.07 on 835, direction placebo p 0.174): nothing from me; the archive rule decides. stoch_oversold_gold_h4: the same.
- vwap_mean_reversion v1: 0 trades in every period (9 tracks) looks broken, not failed: For the Executor.
- The 7-day list and the inconclusive `_wide` formations: no versions, no `# iterating`; the archive rule decides.

## For the Inventor

Handoffs from the Executor (EXECUTOR.md: an answer the day plan didn't foresee, a tool that is wrong, a question about a
working strategy, code to build) and the Researcher's proven laws that could trade (`(Researcher)` lines, RESEARCHER.md 3), at most
3 lines each; the Inventor makes each a bet or declines it, and removes what it took.
- (Executor 2026-10-25 17:10) trend-efficiency-keltner was REFUSED again (270 runs, limit 200) and the day's budget (9) is spent; supertrend v15 built from its twin job. Ask: a keltner job under 200 runs (e.g. only er03 and chop50, the supertrend's winner) in the next plan.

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
- (Developer) The Event Lab (owner-approved 2026-10-25, IDEAS.md D-02, T-204): the calendar of scheduled market events first, then the engine, the formations and filter jobs, the Trader's bundle. Why: it lets us trade (pre-FOMC drift) or avoid (news-minute costs) the biggest scheduled moves.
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
   (10Y +0.288 on 129); the Book's best diversifier (+2.23 se). Dead: entry filters, break-evens, other bands, calm vol, new markets, v12,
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
   11:30 New York after a 1-2% fall from the open (European de-risking into their close). 10Y +0.21 ±0.13 on 313, 3Y 85. · 2026-10-25: v2 / v3 widen the band; GER40 and JP225 closes as formations.

## Waiting for the Lab

- (Executor 2026-10-25 17:10) sent: supertrend_ema200_trend v15 backfill.
- (Executor 2026-10-25 12:10) sent: trend-efficiency-keltner, trend-efficiency-supertrend (the first single job was refused at 378 runs).
- (Executor 2026-10-22 12:10) nothing sent; all four of today's tests answered (both formations rejected, both jobs ≤ 0 on 10Y).
- (Executor 2026-10-21 01:10) sent: tokyo_fix_gotobi v6 and v7 backfills, crypto_coin_rotation v1 backfill, xrp-wide-band-width.
- (Executor 2026-10-20 09:10) nothing sent this run; the day plan's three tests all answered.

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

- 2026-10-24 23:30 · Answered: the gold sizing question (breakout_ema v4 and donchian v8 are one bet) is the Book's, the Researcher's (direction 11: hrp caps a cluster at one strategy's swing); no switch from me.
- 2026-10-22 12:10 · Dead: the hedgers' dollar into the month-end fix (both formations rejected), band_ibs and three_red on GER40 / UK100 / JP225 (dip-buying is a US index effect).
- 2026-10-23 14:20 · Fixed: COSTS.md priced a market entry without the Trader's delay (A-25): it now pays slippage + drift, so its proposals can't make backtests cheaper than the open really costs.

