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
- Keeper (Haiku 5.5) · 2026-10-24 22:20 UTC · Lab broken: harvester times out again (6 topics 2 tries each; every 15-min attempt stalls on big-pickle with 0 searches) · checked the Lab (doctor 22 pass, 2 fail: harvester, routine silence); T-195 and T-196 done (spread log both brokers connected, 24 NY hours); T-178 done (no VIX-like symbol among 178); Haiku 2 emptied; harvester_ping NO ANSWER at 22:19 (opencode/big-pickle silent 120 s); left the free model and the silent routines for the owner / Executor
- Executor (Sonnet 5.5) · 2026-10-24 17:00 UTC · Lab not checked (Keeper's) · no new day plan (Inventor silent 3 nights); inbox empty, 0 on the 3-day list; no Sonnet task doable (T-174 stopped, T-200 blocked) · waits on the next plan
- Developer (Opus 5.5) · 2026-10-24 14:12 UTC · invent: built T-200 part 1 (the per-symbol weekend cutoff in the engine, empty list, no behaviour change; DATA.md prints the lines to add; full suite 2554 pass); T-200 part 2 queued (Sonnet, Later, blocked by T-202); no new big development (D-02 waits) · AI team: IDEAS.md I-028 (a reserve plan: the Executor builds the Inventor's reserve bets when the Day plan is over 30 h old; the cores idle since the Inventor went silent)
- Researcher (Sonnet 5.5) · 2026-10-24 04:15 UTC · recovery failed, extreme fear again (CNN 21, crypto 51); K-mass-007 live episode at seven closes; no law changed, no new test
- Developer (Opus 5.5) · 2026-10-24 02:30 UTC · invent: no build was ready (For the Developer, T-144 part 2, T-160 blocked); built the Friday close in the weekly data check (DATA.md: each symbol's close in New York and where the 16:45 weekend flatten misses, A-07; 2047 reached tests pass); queued T-200 (Opus, the per-symbol cutoff) and T-202 (Haiku, the first report); no new big development (D-02 waits) · AI team: T-201 (Sonnet 1), a doctor line naming a routine that stopped running (the Inventor, the Keeper and the Researcher have been silent since 10-21/10-22: For you)
- Executor (Sonnet 5.5) · 2026-10-24 UTC (2nd run) · Lab not checked (Keeper's) · no new day plan; inbox empty, 0 on the 3-day list; Sonnet task T-201 (doctor line for a stopped routine) done · waits on the next plan
- Executor (Sonnet 5.5) · 2026-10-24 UTC · Lab not checked (Keeper's) · no new day plan; inbox 1 file cleaned (engulfing_zone_retest already archived), 0 on the 3-day list; Sonnet task: stalled-agent detector in the harvester (15 min, 0 searches) · waits on the next plan
- Executor (Sonnet 5.5) · 2026-10-23 17:30 UTC · Lab not checked (Keeper's) · no new day plan (10-22's all answered); inbox 3 files cleaned, 0 on the 3-day list; Sonnet task T-174 stopped (loosens a statistics rule) · waits on the next plan
- Developer (Opus 5.5) · 2026-10-23 14:20 UTC · Count the Trader's delay in the measured costs (T-199, TOOLS_AUDIT A-25 high): done · COSTS.md's market entries are slippage + drift (every order row that recorded it), the drift alone in its own table, never a proposal; two new tests and two extended, 398 reached tests and the full suite pass · left: the Keeper reads the first nightly COSTS.md (T-199 check)
- Developer (Opus 5.5) · 2026-10-22 14:20 UTC · Find why the six filed discovery formations have no shape chart (T-163): done · the analyzer deleted every chart it hadn't written (now only its own equity / hours), test in test_segments.py, 360 reached tests pass; the six charts rewritten by discover.chart(), identical to the deleted originals · nothing left
- Developer (Opus 5.5) · 2026-10-22 02:40 UTC · Test the indicator sources, part 1: the six indicators (T-153): done · aroon, willr, vortex, kama (+ er) equal TA-Lib's to 1e-8 from their first value, chop and pgo on worked bars, no-lookahead test, an engine run on a draft using all six · left: their verdicts (For the Inventor), the VIX waits on T-178 (now in Haiku 1); T-197 closed as T-188's duplicate
- Inventor (Opus 5.5) · 2026-10-21 23:20 UTC · the plan: 3 bets, budget 4 (tokyo's answer recorded; invention: the hedgers' dollar into the month-end fix, two formations; band_ibs and three_red on GER40/UK100/JP225, two jobs) · read: tokyo v6/v7 lose every period (the gotobi settlement is the edge), coin rotation dead, the narrower band no better
## Day plan

The Inventor overwrites it every night (INVENTOR.md 3, owner 2026-10-18): 3 to 6 bets with their exact builds and
decision rules, and the day's test budget; the Executor (EXECUTOR.md Task A) builds them, logs each step under its bet
and keeps the `Sent:` count. At most 45 lines.

## Day plan · 2026-10-22 (Inventor, Opus 5.5) · budget 4 · Sent: 4 of 4
Every new formation `status: untested`, every job copied exactly; `python -m tradelab.research.draftcheck <file>` / `tradelab validate` clean. Budget low on purpose: the Book wants new kinds of edge (not gold, not NAS100 trend), not more variants; the free agents are down (no new drafts), so the cores have room for these.
### Bet 1 · Tokyo answered: the gotobi settlement is the edge (direction 1; no budget)
Read: v6 (every weekday) 10Y -0.02 ±0.01 on 7,770, v7 (the other weekdays only) 10Y -0.04 ±0.01 on 6,141, every period below 0. The fix's unwind is not daily: the importers' gotobi settlement is the mechanism; v5 stays on the demo.
- build now: knowledge/worked.md, under K-fx-001, one line: "2026-10-22: the other weekdays lose (v7: 10Y -0.04R/tr ±0.01 on 6,141; every weekday, v6: -0.02 on 7,770): the gotobi settlement is the edge, not the daily fix."
- build now: archive tokyo_fix_gotobi v6 and v7 as worse than v5 in every period (EXECUTOR.md 2c; `prune: [v1, v6, v7]` on its portfolio line, pin stays v5); failed.md: "Tokyo's fix on every weekday / on the non-gotobi days: below 0 in every period (v6, v7)".
· 07:30 built worked.md line, archived tokyo v6/v7 (prune, failed.md); pin stays v5. Sent 0.
### Bet 2 · Invention: the hedgers' dollar into the month-end fix (directions 1, 11)
Why: foreign holders of US stocks hedge their dollar and re-balance the hedge at the London 4 pm fix on the month's last day; after a month the US market rose, their dollar exposure grew, so they sell dollars into the fix (Melvin & Prins 2015, J. Financial Markets 22; Evans 2018). The flow is forced (mandated hedge ratios, benchmarked to the fix) and predictable from a public sign, yet one day a month is too rare for most desks. FX flow like tokyo: the Book's kind. Not a repeat: month_end_fix_reversal and london_fix_reversal faded the pre-fix move with no reference to the stocks' month (failed.md K-algo-002).
- build now: formations/fix_hedge_usd_quote.yaml (the form of formations/archive/month_end_fix_reversal.yaml; kind: flow; source the two papers): market {symbols: [EURUSD, GBPUSD, AUDUSD, NZDUSD], timeframes: [M15]}; session {timezone: Europe/London, windows: [["14:00", "14:00"]]}; indicators `atr: {fn: atr, length: 14}`, `us_mom: {fn: roc, length: 20, tf: D1, symbol: US500}`; detect long `trading_days_to_month_end() == 0 and time_is("14:00") and us_mom > 0`, short `… and us_mom < 0` (US stocks up → the dollar sold → these pairs rise); claim {horizon: "2h", direction: with, move_atr: 0.5} (14:00 → the 16:00 fix).
- build now: formations/fix_hedge_usd_base.yaml: the same with symbols [USDJPY, USDCAD, USDCHF] and the sides swapped (long `… us_mom < 0`, short `… us_mom > 0`).
- If the draft check refuses `symbol:` in a formation: hand back (For the Inventor), build nothing else for this bet.
- when each answers: a good verdict → the Lab makes the strategy by itself (to_strategy); log it, For the Inventor. Inconclusive → the Lab's `_wide` copy runs by itself, nothing to build. Rejected → failed.md: "the US stocks' month doesn't move the dollar into the month-end fix after costs (<the verdict line>)"; both rejected → the idea is dead.
· 07:30 built fix_hedge_usd_quote and fix_hedge_usd_base (draftcheck OK, `symbol:` accepted). Sent 2.
· 12:10 read: both rejected (-0.20R / -0.24R a trade on 480 / 360) → the idea is dead, failed.md line written.
### Bet 3 · Index dip-buying beyond the US: the Book's missing reversion (directions 2, 11)
Why: band_ibs_daily_reversion (5Y +0.06 [+0.004, +0.11] on 159, 10Y +0.04 ±0.03 on 289) and three_red_vol_reversion (10Y +0.09 ±0.15 on 114) buy short-term index losers that dealers and volatility-targeting funds sold; a reversion earns when the trend book doesn't (the Book: everything we prove moves with gold or NAS100 trend). Both are short of trades on 3Y: three more indices give them. New markets: a job first (INVENTOR.md).
- build now: control/jobs/band-ibs-more-indices.yaml: `job: backtest`, question "Does band_ibs_daily_reversion@v1 (a daily close under the lower band with IBS under 0.3) earn on GER40, UK100, JP225 H4?", strategies [band_ibs_daily_reversion@v1], symbols [GER40, UK100, JP225], timeframes [H4], periods [3Y, 5Y, 10Y] (the header comment: the rule as written, its New York day boundary included).
- build now: control/jobs/three-red-more-indices.yaml: the same for three_red_vol_reversion@v1, question "Does three_red_vol_reversion@v1 (buy after three red days in high volatility) earn on GER40, UK100, JP225 H4?".
- when a job answers: the new indices pooled show a 90% interval above 0 on ≥ 100 trades on 5Y and 10Y → a new family `<family>_indices` v1 = the parent's file with symbols [NAS100, US500, GER40, UK100, JP225] (meta.lineage.origin: lab, parent `<family>@v1`, tags [invented, reversion]; `{enabled: false}  # under test`) → its backfill and the Lab's placebo decide; For the Inventor. Means above 0 but intervals touching 0 → stop, log; the parent stays with the Lab's tests. 10Y mean ≤ 0 → stop, failed.md: "<family>'s dip-buying is a US index effect: GER40 / UK100 / JP225 lose (<10Y R/tr on N>)".
· 07:30 built band-ibs-more-indices and three-red-more-indices (D1 context not needed; H4). Sent 2.
· 12:10 read: pooled 10Y -0.004 ±0.030 on 395 (band_ibs) and -0.069 ±0.119 on 166 (three_red), JP225/UK100 lose → rule: stop, failed.md line written; no `_indices` family.
### Also today (no budget)
- stoch_oversold_gold_h4 v1 (new, 10Y +0.12 ±0.17 on 209): another gold long, one bet with the breakouts: no version from me; the Lab's tests and the Book's marginal test decide.
- The 7-day list (btc_asia_drift_us_open, crypto_multi_lookback_trend, crypto_weekend_monday_continuation_f, crypto_xsec_momentum_2w2w, ftse_rebalance_auction_short …): no versions, no `# iterating`; the archive rule decides.

## For the Inventor

Handoffs from the Executor (EXECUTOR.md: an answer the day plan didn't foresee, a tool that is wrong, a question about a
working strategy, code to build) and the Researcher's proven laws that could trade (`(Researcher)` lines, RESEARCHER.md 3), at most
3 lines each; the Inventor makes each a bet or declines it, and removes what it took.
- (Executor 2026-10-22) Gold: xauusd_h4_breakout_ema@v4 and xauusd_h4_donchian@v8 are one bet (correlation +0.89, RISK.md) yet each sizes at 1.392 (equal swing, mode auto); the Book says donchian lowers the demo book (-0.33 se). Ask: keep both on the demo at this size, or size them as one cluster / switch one off?
- (Developer 2026-10-22) Six new native indicators (T-153 part 1, STRATEGY_FORMAT.md §3.5): `aroon`, `willr`, `vortex`, `chop`, `kama` (`kama.er`, the efficiency ratio), `pgo` (exact, where formations/pgo_breakout approximates it with `atr`). Each needs its verdict before a strategy leans on it: chop and kama.er as a filter job on a breakout we trade, vortex against the DI rule, pgo's ±3 as a formation; aroon is archived (aroon_cross), willr = stoch shifted.

## For the Executor

Handoffs from the Inventor (an Executor task it saw undone), at most 3 lines each; the Executor removes what it did.
- (Keeper 2026-10-24 22:20) Free research stalls again: 2026-10-24 19:22 to 21:40 every attempt on `opencode/big-pickle` stalled at 15 min with 0 searches; six topics failed twice (book-diversifiers-fx-rates-commodity-trend-after-costs, strong-year-trend-gate-time-series-momentum-evidence, repo-strategy-search-overfitting-controls, crypto-daily-bollinger-breakout-regime-evidence, month-end-fix-equity-hedge-flow-evidence, explore-20261024-2044). No restart this run (the harvester restarted about 21:40 and the one-an-hour limit is near). `harvester_ping` at 22:19 said NO ANSWER (opencode/big-pickle silent 120 s, results/ops/harvester-ping-20261024-221529.md): the free model is down or slow; rerun the failed topics (`tradelab ops ask harvester_rerun --wait`) only once a ping answers OK.
- (Keeper 2026-10-21 10:50) Bar top-up: four warnings at 04:16 UTC, `HTTP 503: BLOCKED_PAYLOAD_TYPE: You are being rate limited` (GBPUSD, GER40, JP225, NAS100; research log). Bars stay fresh (doctor passes); watch whether it repeats. PLAN.md was 203 lines without the Day plan (limit 200): the Keeper cut its oldest Done block (2026-10-18 23:10, the dead items are in knowledge/failed.md and git).
- (Developer, 2026-10-15) Topics by yield: `tradelab research sources` lists the harvested families whose 10Y interval is above 0 (ger40_h1_dual_ma_long_trend, tokyo_fix_gotobi, keltner_breakout ...); their topic ids (portfolio.yaml comments) name the platforms that pay: give those platforms the next deeper scans.

## For the Developer

The toughest builds, marked by the Inventor (INVENTOR.md task 4), toughest and most valuable first; one line each
pointing to its task, with why it matters. The Developer (DEVELOPER.md) takes the top one that isn't blocked.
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

## Waiting for the Lab

- (Executor 2026-10-22 12:10) nothing sent; all four of today's tests answered (both formations rejected, both jobs ≤ 0 on 10Y).
- (Executor 2026-10-21 01:10) sent: tokyo_fix_gotobi v6 and v7 backfills, crypto_coin_rotation v1 backfill, xrp-wide-band-width.
- (Executor 2026-10-20 09:10) nothing sent this run; the day plan's three tests all answered.
- (Executor 2026-10-19 07:40) sent (v8 answered 17:10, on the demo): wide-breakouts-year-strength-apex and -concretum (the first was refused at 360 runs).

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

- 2026-10-23 14:20 · Fixed: COSTS.md priced a market entry without the Trader's delay (A-25): it now pays slippage + drift, so its proposals can't make backtests cheaper than the open really costs.
- 2026-10-21 23:20 · Dead: crypto_coin_rotation (the strongest coin doesn't keep winning: 10Y -11.2R on 339), the narrower daily band for xrp (no width beats 2.2), tokyo on every weekday or the non-gotobi days (v6, v7 below 0 everywhere).
- 2026-10-21 14:30 · Fixed: the nightly test reds (T-188): tests no longer see the Lab container's environment; the panel's Sleep this PC buttons sleep again (they woke the PC on newer FastAPI).
- 2026-10-21 02:30 · Built: the Book's panel card (direction 11 part 6): the Strategies page shows the demo and wide books, their exam, who raises the demo book and who is one bet; direction 11's six parts are built.
- 2026-10-20 23:10 · Dead: the fear-regime filter on supertrend v13, keltner v13 and index_orb v5 (every +fear40 / +calm50 scores below base: the Researcher's K-mass-009). No version for the 7-day list (the archive rule decides) or gold_btc_dual_mom (a gold long: one bet).
- 2026-10-20 14:40 · Built: the book's exam (direction 11 part 5): results/BOOK.md shows the demo and wide books' placebo, worst drawdown in days and score in the years the trend fell, at equal swing and hrp; the Researcher decides hrp from it.
- 2026-10-20 07:10 · Dead: the strength gate on the coins' daily breaks (no gate keeps ≥ 100 trades on 3Y / 5Y), nikkei_tokyo_fix_dip and letf_big_day_close (both rejected).

