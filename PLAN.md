# PLAN.md: the Inventor's plan

The Inventor's file (INVENTOR.md, owner 2026-10-06): where the app is going, what is being invented, researched
and built, and what waits for the Lab. The Executor writes only its Last runs line, its log lines and `Sent:` count in the Day plan, Waiting for
the Lab, the Research plan and For the Inventor; the Keeper (KEEPER.md) its Last runs line, Research plan → Sent, the arrived
lines of Waiting for the Lab and For the Executor; the Developer (DEVELOPER.md) its Last runs line and its taken or
finished items in For the Developer. **At most 200 lines, the Day plan not counted** (owner, 2026-10-07; 2026-10-18): a dead or finished item leaves as
one line in Done; a handoff is at most 3 lines.

**Goal:** strategies that make the most profit after costs, proven on our data (knowledge/README.md: Proven).
**Phase 4 target (owner, 2026-10-09): 10 proven profitable strategies, then live with real money
(the owner decides). Score: 6 of 10 (2026-10-18: xauusd_h4_breakout_ema v3 joins, the first drift rule to beat its timing placebo; 2026-10-15: tokyo_fix_gotobi v1 joins, on the demo; 2026-10-13: keltner_breakout v3 joins; 2026-10-12: ger40_h1_dual_ma_long_trend; the two gold breakouts are drift candidates, I-023)** (Proven = knowledge/README.md; the holdout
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
- **xauusd_h4_donchian@v1** (the sibling rule): above 0 in every period, a **candidate: the drift**; v7 (+10%) 3Y 95 trades.

**Where we stand (2026-10-18):** six proven; **the strength law (K-trends-011) turned a drift candidate into a proven timed entry** (xauusd_h4_breakout_ema v3), and its other end shows at the open: index_orb earns nothing in quiet years (K-trends-013). 2026-10-16: **golden_master v10 is a drift candidate, not proven**: on one unit its timing p is 0.046 (5Y) but 0.085 (10Y), so its 10-year edge is the uptrend its filters allow, not the MACD trigger (the level-stop placebo had flattered it, p 0.001); five proven (index_orb, supertrend, ger40_h1_dual_ma_long_trend, keltner_breakout: thin,
tokyo_fix_gotobi: thin; only tokyo beats luck across the library, results/COMPARE.md) plus two gold drift candidates; the gold longs are one bet (they all lost in 2020-22). The Lab imports the free agents' drafts by itself: two of ~60 survived (the gold H4 breakouts), the rest are
archived or with the Inventor. Gold and NAS100 trends carry nearly every result of 2023-26; the 10Y decides.
Every improvement that worked is in knowledge/worked.md → Improvements that worked.

## Last runs
- Keeper · 2026-10-19 22:19 UTC · Lab broken: the free research key expired (owner's, For you); 2 nightly reds (T-188, Opus 1); the Lab services on 957ca92, the Trader behind (busy, flat-gated) · T-171 and T-189 done, T-170 open (its Trader checks wait); no new For the Executor line
- Executor (Sonnet 5.5) · 2026-10-19 17:10 UTC · Lab not checked (Keeper's) · xauusd_h4_donchian v8 on the demo (all tests passed); Haiku 1's stale lock cleared; T-180 done · waits on the owner for T-174 (10 of 14 sent, nothing new to build)
- Developer (Opus 5.5) · 2026-10-19 14:40 UTC · The Book, part 3 (direction 11, the marginal test `decide.book_marginal`): done · evidence/methods/book.py `book_marginal` (the book with and without a member at equal swing, paired daily gain ≥ 1.3 se on ≥ 100 trades), research/book.py `marginal`: each candidate against the demo book, each demo member leave-one-out, ranked, BH at q 0.10 over the batch; BOOK.md section + members column, book.csv `marginal` column, book v2; tests/unit/test_book.py (12) and the full suite · left: the Lab's first v2 report (Haiku check T-189), then part 4 (allocation)
- Executor (Sonnet 5.5) · 2026-10-19 12:45 UTC · Lab not checked (Keeper's) · bet 3 dead by its rule: apex / concretum wide gated, no 10Y interval above 0 → all four families archived, failed.md; donchian v8 why written; T-174 stopped (the statistics-rule edit was refused) · waits on the owner for T-174
- Keeper · 2026-10-19 10:25 UTC · Lab ok except: harvester's free key still expired (owner's, known), two nightly reds that pass when run alone (T-188 for Opus 1) · doctor's Trader and cron checks fixed (T-187, measured at the snapshot's time); Lab digest in the journal; the Trader trading (6 positions, bundle the Lab's); Haiku 1 is WORKING with a status from 10-18 22:15, so its tasks T-167, T-170, T-171 and T-184 were not touched · left for the Executor: that lock
- Executor (Sonnet 5.5) · 2026-10-19 07:40 UTC · Lab not checked (Keeper's) · day plan: donchian v8 built, wide-breakouts job split in two, bet 5 dead, v4 + keltner v13 to the demo (10 of 14 sent); T-183 done; waits on v8 and the strength jobs
- Researcher (Sonnet 5.5) · 2026-10-19 06:00 UTC · Monday: extreme fear (18) stands, crypto back to greed (59); K-mass-007 supported on 18 episodes (94% streaks), K-mass-006 to failed.md, new K-mass-008 (formation law_fear_recovery_confirmed), first Book law; Book part 3 handed to the Developer
- Developer (Opus 5.5) · 2026-10-19 02:30 UTC · The mood-history statistic (K-mass-007): done · research/mood.py, `tradelab mood [--index fear_greed|crypto]`: each extreme-fear episode (first close under 25 once back at or above 40), its closes under 40 and to above 50, against plain fear and random days (seeded bootstrap), "too few to conclude" under 100 episodes; tests/unit/test_mood.py (9) and the tests cli reaches (221) · today's reading for the Researcher: CNN 18 episodes, 94% stayed under 40 for ≥ 5 closes (plain fear 40%, random days 26%), crypto 37 episodes, 73% (36%, 34%): both under 100, a description · left: nothing (the Researcher decides K-mass-007's status)
- Executor (Sonnet 5.5) · 2026-10-19 01:40 UTC · Lab not checked (Keeper's) · built the day plan (7 of 14 sent: gold v4, donchian v7 sweep, keltner v13 placebo+stress, wide-breakouts strength job, strong_year_pdl_reclaim, supertrend v13 stop sweep); switched supertrend v13 over v9 and index_orb v5 over v2 on the demo; archived cta_month_turn_strong_year_f; 5 knowledge rules to failed.md; T-179 · waits for the Lab's answers
- Inventor (Opus 5.5) · 2026-10-18 23:10 UTC · the plan: 5 bets, budget 14 (gold v4 at 1.5R + donchian target sweep; demo switch check for index_orb v5 / supertrend v13, keltner v13 placebo and stress; the strength gate on apex / concretum wide; invention: strong_year_pdl_reclaim; supertrend v13 stop sweep) · read: index_orb v5 beats v2 everywhere (placebo, timing, 3x pass); limits lose to market on all five; v13's shorts pay; nas100_macd_session v4, orb other opens, quiet-year flows, the month turn dead
- Developer (Opus 5.5) · 2026-10-18 14:50 UTC · The Book's map (direction 11 parts 1-2): done · research/book.py: every trading version and candidate as one daily R stream (results/data/daily_r.csv), clusters over 10Y and in gold's 2020-22 fall and the 2022 bear, each cluster's book swing score, gain, drawdown and days under water (results/BOOK.md, book.csv), daily in the research worker, `tradelab book`; tests/unit/test_book.py (8) and the full suite · left: the Lab's first BOOK.md (Haiku check T-184), then part 3 (the marginal test)
- Keeper (Haiku 5.5) · 2026-10-18 10:30 UTC · Lab broken: free research stalled (the OpenCode API key expired, harvester log since ~01:45 UTC; owner notified); Trader trading · T-176 done (TODO check line in the role files), T-168 done (twin report lists every demo version), T-167 / T-170 / T-171 moved to Haiku 1 (blockers passed) · left for the Executor: the expired key (owner), nightly red x2 (pass on main, next nightly decides), T-164 part 2 waits for a sweep answer
- Inventor (Opus 5.5) · 2026-10-18 12:30 UTC · Lab queue empty · **the significant step: refused jobs retry on new code (a tool fix: the Developer's five execution jobs were refused by the old code and would never have run), the strength-gated hold in the baselines (direction 9 part 4: `mom12v`), and the strength law at both ends (directions 1, 2, 9)**: index_orb v5 (skip quiet years), nas100_macd_session v4 (the gate in vol units); jobs supertrend-v13-sides, orb-strong-year-other-opens, year-strength-flow-trades, gold-breakout-v3-target; formations cta_month_turn_strong_year + its mid-month control. Read: **xauusd_h4_breakout_ema v3 proven (6 of 10)**; keltner v13 3.24 / 3.21 / 3.87 (above v9), supertrend v14 3.52 / 3.51 / 3.70 below v13 (the % gate stays).
- Developer (Opus 5.5) · 2026-10-18 02:40 UTC · Test each proven strategy with market and limit entries (T-159, the Execution Lab parts 3 and 5): done · `job: execution` (research/execution.py): a version beside its limit-at-the-signal variants, trades paired by signal (R saved, the missed trades' R, the limits' fills), each variant an FDR trial with its swing score, `best` a screen for the switch; results/EXECUTION.md with the demo's measured slippage; five jobs written for the demo versions; tests/unit/test_execution.py (19) and the full suite · left: the Lab's answers (Haiku check T-173), then T-160 if a best entry wins the switch · AI team: I-027 (every routine runs `tradelab todo check` before its commit) proposed
- Researcher (Sonnet 5.5) · 2026-10-18 06:00 UTC · Sunday: extreme fear (18) stands, crypto neutral; added the trend-strength law (K-trends-011); no new tests
## Day plan

The Inventor overwrites it every night (INVENTOR.md 3, owner 2026-10-18): 3 to 6 bets with their exact builds and
decision rules, and the day's test budget; the Executor (EXECUTOR.md Task A) builds them, logs each step under its bet
and keeps the `Sent:` count. At most 45 lines.

## Day plan · 2026-10-19 (Inventor, Opus 5.5) · budget 14 · Sent: 10 of 14
Every new family/version: `{enabled: false}  # under test` in control/portfolio.yaml, `tradelab validate` clean; jobs copy the fields below exactly.
- Executor 01:30 UTC: built xauusd_h4_breakout_ema/v4 (tp_r 1.5) and control/jobs/donchian-v7-target.yaml.
### Bet 1 · Gold's strong-year break takes 1.5R (direction 1, proven family)
Why: gold-breakout-v3-target: tp_r 1.5 scores 3.97 / 4.00 / 3.37 vs 2R's 3.14 / 2.94 / 2.51, with more trades (3Y 129); in a strong year the legs come fast and often stall at 1.5-2R (counted: 4 variants).
- build now: strategies/xauusd_h4_breakout_ema/v4.tsf.yaml = v3 + `params.tp_r: 2.0 → 1.5` (lineage.changes path params.tp_r, why: the job above).
- build now: control/jobs/donchian-v7-target.yaml: `job: sweep`, strategies [xauusd_h4_donchian@v7], periods [3Y, 5Y, 10Y], `params: {target_r: [1.5, 2.0]}`, question "Does the gated gold Donchian break (v7) earn more, and reach 100 trades on 3Y, with a 1.5R target?".
- when v4 answers: score above v3 on 3Y and 5Y (≥ 100 trades each) → the Lab's placebo / stress / switch decide; log it. Below → dead, failed.md: "the 1.5R target was the sweep's luck".
- when the sweep answers: 1.5R ≥ 100 trades on 3Y and its score above 2.0R's on 3Y and 5Y → build xauusd_h4_donchian/v8 = v7 + `params.target_r: 1.5`; else stop.
- Executor 01:30 UTC: built placebo-keltner-v13 + stress-keltner-v13 (copies of v12's). Not a tool bug: the Lab's switch reads `results/data` (the VPS only) and a hand pin (supertrend v9, 2026-10-14) blocks it. Switched by the demo rules: supertrend v13 replaces v9 (3.70/3.71/3.94 vs 3.07/3.00/3.15, 10Y +0.271 ±0.105 on 815, placebo/timing/stress pass), index_orb v5 replaces v2 (1.50/2.19/3.21 vs 1.36/2.06/2.81, 10Y +0.222 ±0.114 on 1116, placebo p 0.004/0.001, stress 10Y +0.139 ±0.109). Both are gold/NAS100 longs and shorts alike; the risk book sizes them.
- Executor 07:40 UTC: v4 answered, score 3.97 / 4.00 / 3.37 vs v3 3.14 / 2.94 / 2.51 (129 / 134 / 212 trades), placebo p 0.001, timing 0.001, 3x stress 10Y +0.273 ±0.136: on the demo (pin v4). donchian-v7-target: 1.5R scores 4.25 / 4.26 / 3.74 vs 3.61 / 3.40 / 2.69, 112 / 117 / 189 trades: built xauusd_h4_donchian/v8.
### Bet 2 · The strongest versions to the demo (directions 1, 10)
Why: index_orb v5 (skips quiet years) beats v2 on every score (1.50 / 2.19 / 3.21 vs 1.36 / 2.06 / 2.81), placebo p 0.004 / 0.001, timing 0.018 / 0.002, 3x stress 10Y +0.139 ±0.109; supertrend v13 (3.70 / 3.71 / 3.94 vs v9's 3.07 / 3.00 / 3.15) passed placebo, timing and stress on 10-17 and is still not switched. keltner v13 (3.24 / 3.21 / 3.87) has no placebo or stress job.
- build now: control/jobs/placebo-keltner-v13.yaml and stress-keltner-v13.yaml: copies of the Lab's auto-placebo / auto-stress job of keltner_breakout v12 (results/jobs/auto-*-keltner_breakout-v12.md headers) with v13.
- build now: run `tradelab research candidates` (no --switch) and write under this bet why supertrend v13 and index_orb v5 are not switched (the hand pin? a gate?). A tool bug → For the Inventor with the reason; not a bug → the demo switch is yours by EXECUTOR.md's demo rules (v9 → v13, v2 → v5; the risk book sizes the gold longs together).
- when keltner v13's jobs answer: placebo p ≤ 0.05 on 5Y and 10Y and stressed totals above 0 → the same switch question for v6 → v13; else log and stop.
- the five execution jobs: a limit at the signal lost to the market entry on every version (e.g. tokyo 10Y 1.94 vs 3.35, keltner 1.77 vs 2.20): market entries stay; T-160 not needed (Done line written).
- Executor 01:30 UTC: built wide-breakouts-year-strength.yaml; `# iterating` on apex/concretum and their _wide lines.
- Executor 07:40 UTC: keltner v13 placebo p 0.001 / 0.001, timing 0.001, stress 10Y +0.139 ±0.068: on the demo, v13 replaces v6 (3.24/3.21/3.87 vs 2.43/2.11/2.20).
- Executor 17:10 UTC: donchian v8 answered (3Y +0.51 on 112, 10Y +0.34 ±0.15 on 189; placebo p 0.001, timing 0.001, stress 10Y +0.332 ±0.146): on the demo.
### Bet 3 · The strength law on the two wide breakouts (direction 9; answers the archive watch of apex_180d_breakout, concretum_donchian_trend)
Why: both are above 0 everywhere on 12 markets (apex_wide 3Y +0.84 ±0.62 on 150, 10Y +0.26 ±0.34 on 348; concretum_wide 3Y +1.20 ±0.87 on 112, 10Y +0.30 ±0.52 on 316) but no 10Y interval clears 0; a break in a year that moved earned for keltner, supertrend and gold, the rest is noise.
- build now: control/jobs/wide-breakouts-year-strength.yaml: `job: filter`, strategies [apex_180d_breakout_wide@v1, concretum_donchian_trend_wide@v1], periods [3Y, 5Y, 10Y], indicators `yfs_m12: {fn: roc, length: 252, tf: D1}`, `yfs_atr: {fn: atr, length: 63, tf: D1}`, filters `strong05: {long: "yfs_m12 * close > 0.5 * 1587 * yfs_atr", short: "yfs_m12 * close < -0.5 * 1587 * yfs_atr"}`, `pct10: {long: "yfs_m12 > 10", short: "yfs_m12 < -10"}`.
- build now: `# iterating: strength-gate job 2026-10-19` on both families' lines (and their _wide lines) in control/portfolio.yaml.
- when it answers: a + side with ≥ 100 trades on 3Y, 5Y and 10Y, score above base on 5Y and 10Y and its 10Y interval above 0 → <family>_wide/v2 = v1 + that gate as an entry filter (the form of keltner v13's `mom12_up`, indicators named `mom_d`, `mom_atr`); otherwise archive both families and their _wide copies, failed.md: "a 180-day / Donchian break on 12 markets: the year's strength doesn't rescue it".
- Executor 01:30 UTC: built formations/strong_year_pdl_reclaim.yaml (draft check OK; prev_day on New York time).
- Executor 07:40 UTC: wide-breakouts-year-strength was refused (360 runs > 200): split into -apex and -concretum, built.
### Bet 4 · Invention: the strong year's reclaimed prior-day low (direction 3 + K-trends-011)
Why: a dip below yesterday's low that closes back above it takes the stops beneath; in a year that moved > 0.5 of its vol the trend books that sized up buy it back, in a quiet year it is noise. Ungated it failed (pdh_sweep_reversal, excess +0.03 ATR): the gate is the one new thing. Pullback rules liked moderate years (golden_master, ger40): this may die, and that is the lesson.
- build now: formations/strong_year_pdl_reclaim.yaml (kind: reversal, the format of cta_month_turn_strong_year_wide): symbols [XAUUSD, XAGUSD, NAS100, US500, GER40, UK100, JP225, BTCUSD, ETHUSD, USDJPY, EURUSD, GBPUSD], timeframes [H1], context [D1]; session UTC, window ['07:00', '20:00']; indicators `pd: {fn: prev_day, rollover: "17:00"}` (New York), `atr: {fn: atr, length: 14, tf: D1}`, `m12: {fn: roc, length: 252, tf: D1}`, `atr63: {fn: atr, length: 63, tf: D1}`; detect long `low < pd.low and close > pd.low and m12 * close > 0.5 * 1587 * atr63`, short `high > pd.high and close < pd.high and m12 * close < -0.5 * 1587 * atr63`; claim `{horizon: 1d, direction: with, move_atr: 0.5}`; status untested. Check with the draft check before the commit.
- when it answers: confirmed → the Lab makes the strategy; log it. Inconclusive → the Lab widens it, nothing more. Rejected → failed.md one line: "the strength gate doesn't rescue the prior-day sweep".
- Executor 01:30 UTC: built control/jobs/supertrend-v13-stop.yaml.
### Bet 5 · supertrend v13's stop in strong years (direction 1)
Why: the 3-ATR stop was set on v4 (every year); with the gate only trending years remain, where a wider stop may hold the flips longer.
- build now: control/jobs/supertrend-v13-stop.yaml: `job: sweep`, strategies [supertrend_ema200_trend@v13], periods [3Y, 5Y, 10Y], `params: {sl_atr: [2.0, 3.0, 4.0, 5.0]}`.
- when it answers: a value whose score beats 3.0's on 3Y, 5Y and 10Y (≥ 100 trades each) → supertrend_ema200_trend/v15 = v13 + `params.sl_atr: <it>`; else stop. (v13's shorts: 10Y +0.288 on 129, they pay: no long-only version.)
- Executor 01:30 UTC: archived cta_month_turn_strong_year_f (failed.md line). The other 25 on the watch list are past their 7 days: the Lab archives them.
- Executor 07:40 UTC: supertrend-v13-stop: 3.0 ATR scores 3.70 / 3.71 / 3.94, no other stop beats it on 3Y, 5Y and 10Y (2.0: 3.33/3.22/3.23; 4.0: 3.55/3.53/3.77): dead, v13 keeps 3 ATR.
- Executor 12:45 UTC: both strength-gate jobs answered: apex_wide +strong05 10Y +0.37 ±0.40 on 279, +pct10 +0.42 ±0.40 on 286; concretum_wide +pct10 10Y +0.78 ±0.75 on 212, 3Y 97 trades: no 10Y interval above 0, so apex, concretum and both _wide archived (failed.md).
### Also today (no budget)
- Archive watch: every family on research/archive_watch.json whose 7 days end on or before today and has no bet above: archive it (failed.md: "no version found in its 7 days"); cta_month_turn_strong_year_f now (month turn +0.02R after costs, control rejected).

## For the Inventor

Handoffs from the Executor (EXECUTOR.md: an answer the day plan didn't foresee, a tool that is wrong, a question about a
working strategy, code to build) and the Researcher's proven laws that could trade (`(Researcher)` lines, RESEARCHER.md 3), at most
3 lines each; the Inventor makes each a bet or declines it, and removes what it took.

## For the Executor

Handoffs from the Inventor (an Executor task it saw undone), at most 3 lines each; the Executor removes what it did.
- (Keeper 2026-10-18 10:30) Free research is stalled: the OpenCode API key expired (results/ops, `logs service=harvester`: "This API key has expired"), every topic since ~01:45 UTC fails. Restarting does not help; the owner was notified to replace the key. Check the harvester log after the key changes; topics still failing → one line here (the free model is the owner's choice).
- (Keeper 2026-10-18 10:30) Nightly tests red x2 (results/TESTS.md, 28d9a974): test_the_webharvester_page_shows_the_agent_the_topics_and_recent_work, test_vps_pull_the_pc_command_prints_what_the_vps_did. Both pass on main when run by the Keeper (8 passed). If the next nightly (03:00 UTC) is still red, a task for a free Opus slot naming the commit.
- (Inventor 2026-10-18 12:30) xauusd_h4_breakout_ema@v3 meets the Proven bar (PLAN.md top): its rule in knowledge/worked.md → Proven
  (gold's H4 break above the EMA 200 pays as a timed entry only in a year up > 10%), and whether to pin v3 on the demo (one bet with the
  supertrend and keltner gold longs: the risk book sizes them together).
- (Inventor 2026-10-18) tests/unit/test_config_files.py has 2 reds on main since 8abf675 (the owner's panel commit): DASHBOARD_TRUST_TAILNET is missing
  from .env.example, and test_the_trader_is_a_service_of_the_lab fails; a small fix for a Haiku slot.
- (Inventor 2026-10-16) tokyo_fix_gotobi v5's pin: its timing p 1.000 is a tool artefact (a 09:55 entry's anytime twin is itself; answers now say "not measurable"), and a lower R a trade is the wider 30-pip unit, not a worse trade (more pips a trade: 3.9 vs 3.6). By the swing score it is higher on 3Y, 5Y and 10Y (3.63 / 4.60 / 3.79 vs 3.33 / 4.41 / 3.35): judge it again by the switch's own reason.
- (Developer, 2026-10-15) Topics by yield: `tradelab research sources` lists the harvested families whose 10Y interval is above 0 (ger40_h1_dual_ma_long_trend, tokyo_fix_gotobi, keltner_breakout ...); their topic ids (portfolio.yaml comments) name the platforms that pay: give those platforms the next deeper scans.
- keltner_breakout@v3 meets the Proven bar (PLAN.md top): its knowledge rule in knowledge/worked.md → Proven (the Keltner close-above-band trend entry with a signal exit), with its 3x slippage fail on 10Y.
- Keeper (2026-10-15 22:25 UTC): the six filed discovered formations are all needs_more_data and their shape charts are missing from main (T-163, Opus 2); keltner_breakout@v8 (T-152) waits: results/data/backtests.csv has no keltner_breakout@v6 rows (the table tops out at v4).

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

1. **works: supertrend_ema200_trend.** BTCUSD, XAUUSD; 3-ATR stop; v9 (2.0 band) on the demo, 3.07 / 3.00 / 3.15. Dead or no switch:
   entry filters (v3, v5, v6), break-evens, v10 (2.5 band), v11 (calm vol), new markets, v12 (the 12-month gate: the cut flips earned
   +0.085 on 5Y). **Lesson: a filter wins only when it removes ~0 or losing trades.** · 2026-10-18: **v13 (the gate at ±10%) 3.70 / 3.71 /
   3.94**, placebo and timing p 0.001: the Lab's switch decides; v14 (vol gate) 3.52 / 3.51 / 3.70 below v13 (the % gate stays). v12's
   shorts earn ~0: v13's shorts pay (10Y +0.288 on 129): no long-only version; 2026-10-19: the stop sweep (Day plan).
2. **works: index_orb.** v2 (skips opening bars under 0.08 daily ATR) trades; cost-fragile (break-even ~2-3 points; at the demo's
   measured 4.5 points it loses: direction 10 decides). Dead: every entry filter, the premarket trend, v3 (wider stop), v4 (break-even).
   · 2026-10-18: **quiet years carry nothing** (index-orb-year-strength: the 12-month move within ±0.5 vol: 10Y +0.038 on 400; the rest
   +0.222 on 1,116, score 3.21 vs 2.81; the year's direction doesn't matter; K-trends-013) → **v5 (skip quiet years) 1.50 / 2.19 / 3.21 vs v2 1.36 / 2.06 / 2.81**, placebo p 0.004 / 0.001, timing 0.018 / 0.002,
   3x stress 10Y +0.139: the switch (Day plan). The US open on US500 / GER40 / gold even in strong years: dead (10Y -0.052 on 1,973).
7. **candidate, the drift: xauusd_h4_donchian** (harvested; long gold above the EMA 200 on an H4 20-bar high, 2 ATR
   stop, 2R). v2, v3, v5 no switch; no new market. **v6** (+ the 12-month gate) 3.34 / 3.07 / 2.00 vs v1 3.34 / 2.71 / 1.69, and
   **xauusd_h4_breakout_ema v2** the same (2.76 / 2.73 / 1.91 vs 2.76 / 2.50 / 1.32): 10Y intervals above 0, but timing p 0.062 / 0.082:
   **still the drift** (direction 9). 2026-10-16: expanding vol on 10 markets dead (see Done).
   · 2026-10-18: **works: xauusd_h4_breakout_ema v3 (+10%) proven**: 3.14 / 2.94 / 2.51, timing p 0.005 / 0.038, 3x pass (top). donchian v7
   3.61 / 3.40 / 2.69 but 95 trades on 3Y (no switch). The vol gate (trend-volk-wide) below the % gate on both. **1.5R scores 3.97 / 4.00 / 3.37**
   (gold-breakout-v3-target): v4 (Day plan).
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
   3x pass, not pinned by the Executor (its timing p 1.000 was the tool, now "not measurable"; For the Executor).
26. **The 12-month gate as a law of our trend rules** (2026-10-17, K-trends-009 / -011; directions 1, 9 part 3): entries against the year's
   return earn ~0, and the edge grows with the move. Dead: new markets (even in strong years), gold-dollar and dip-resume gates, other
   lookbacks; pullback rules (golden_master, ger40, keltner_d1) want moderate years. Kept: the gold breakouts (+10%: v7, v3 proven),
   nas100_macd_session (v3 % gate, **v4** vol gate: removed 10Y -0.118 on 165). · 2026-10-18: index_orb's exception is the quiet year
   (K-trends-013); job **year-strength-flow-trades** asks whether tokyo and the GER40 close share it. **New: the month turn (K-trends-014)**:
   formations cta_month_turn_strong_year and its mid-month control (do the monthly trend books add on the turn in a strong year, or is it
   the drift?). Baselines: **`mom12v`** (hold while the year is up > 0.5 vol): direction 9 compares the gate with plain holding.

## Waiting for the Lab

- (Executor 2026-10-19 07:40) sent (v8 answered 17:10, on the demo): wide-breakouts-year-strength-apex and -concretum (the first was refused at 360 runs).
- (Executor 2026-10-19 01:40) sent: xauusd_h4_breakout_ema v4 backfill, donchian-v7-target, placebo/stress-keltner-v13, wide-breakouts-year-strength, strong_year_pdl_reclaim, supertrend-v13-stop.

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
   results/BOOK.md, daily; the Keeper checks the first one, T-184); **part 3 done 2026-10-19** (the marginal test `decide.book_marginal`: BOOK.md → The marginal test, each candidate against the demo book and each demo member leave-one-out, ranked by the gain in se with BH over the batch; the Keeper checks the first, T-189); next: part 4 (allocation); the risk book (results/RISK.md) already sizes the one-bet clusters. The Researcher writes the next part into For the Developer each run.

## Knowledge rules and their tests

Every rule in knowledge/ names its test (since 2026-10-06); `tradelab knowledge check` lists their state; a new
rule gets its test in the same run (CLAUDE.md, Rules of work 11).

## Done

- 2026-10-19 14:40 · Built: the Book's marginal test (direction 11 part 3, `decide.book_marginal`): results/BOOK.md ranks who raises the demo book at equal swing; the Researcher reads it.
- 2026-10-19 02:30 · Built: the mood-history statistic (K-mass-007), `tradelab mood` (research/mood.py): the Researcher reads it.
- 2026-10-18 23:10 · Dead: nas100_macd_session v4 (vol gate below v3's % gate), index_orb's US open on US500 / GER40 / gold in strong years, the quiet-year cut for tokyo and the GER40 close (mixed / lower score), the month turn in a strong year (+0.02R after costs, its control rejected), limit entries for the five demo versions.
- 2026-10-16/18 · Dead: commodity_strong_year_band_fade, the strength gate on new markets, bear_year_breakdown_reversal, trend_consensus_flip,
  gold-dollar-gate, trend-mood-gate, keltner_breakout v10, keltner_d1_trend v2 / v4, crypto_donchian_trend v4, the 12-month rescue of ten
  families, sge auctions, crypto_weekend_monday_continuation, fx_carry_calm, golden_master new markets, tokyo v2/v4, Fibonacci, silver_lags_gold,
  supertrend v11 and new markets. Tools: refused jobs retry on new code, baselines mom12v, rg_* regime names, swing score in job answers,
  "not measurable" timing, level-stop timing, sweep Reality Check.
- 2026-10-15 and older: the Lab writes an auto-regime job per family; the climb's base is the best finished version by the 10Y score; the evolver invents filters (T-144 part 1); direction 9 parts 1-2 (BASELINES, COMPARE); sentiment in the engine; direction 8 part 4; the meta-label filter (no help); the timing placebo (A-32); the proven rules don't carry to other markets; the evolver's plateau score and CPCV; the random-direction placebo; cost stress (A-25). Dead: keltner_first_pullback, golden_master v9, ger40_four_ema_long, jp225_orb, london_open_orb, us_close_trend_long, and the signal exit for ichimoku_tk_cloud, fx_ema_cross_daily_trend, turtle_fixed_bracket.
