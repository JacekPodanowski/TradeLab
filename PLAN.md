# PLAN.md: the Inventor's plan

The Inventor's file (INVENTOR.md, owner 2026-10-06): where the app is going, what is being invented, researched
and built, and what waits for the Lab. The Executor writes only its Last runs line, its log lines and `Sent:` count in the Day plan, Waiting for
the Lab, the Research plan and For the Inventor; the Keeper (KEEPER.md) its Last runs line, Research plan → Sent, the arrived
lines of Waiting for the Lab and For the Executor; the Developer (DEVELOPER.md) its Last runs line and its taken or
finished items in For the Developer. **At most 200 lines, the Day plan not counted** (owner, 2026-10-07; 2026-10-18): a dead or finished item leaves as
one line in Done; a handoff is at most 3 lines.

**Working 7 of 10 · last new ones 2026-10-27 (the two gold H4 breakouts back, by the best-year rule fix) · 12 days left to 2026-11-10** (recounted from results/GATE.md 2026-10-28 14:58 by the Inventor 2026-10-29: proven and through the gate: index_orb, keltner_breakout, supertrend_ema200_trend, ger40_h1_dual_ma_long_trend (6 months `weak`, 3x > 0), tokyo_fix_gotobi v5, xauusd_h4_donchian v8, xauusd_h4_breakout_ema v4 (the last two one gold bet). tokyo_fix_gotobi_fade v1 passes everything but is tokyo v5's own bet (gotobi + month-end short at 09:55, BOOK cluster C2): not counted. Closest: gold_friday_calendar_long v3 (every interval above 0, placebo, 3x, gate keep; its timing is not measurable for a fixed-time entry: the weekday control v4 decides), golden_master v10 (every interval above 0; timing p 0.085 on 10Y, a gold long), keltner_d1_trend v2 (10Y interval ends -0.013: the indices lose).)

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
- Executor (Sonnet 5.5) · 2026-10-29 10:20 UTC · Lab not checked (Keeper's) · built turnaround-tuesday-new-indices (2 of 4); inbox 8 files cleaned (the Lab had imported 9 drafts, the rest dropped), 4 topics written (5 waiting), 0 on the 3-day list; Sonnet slot empty, T-209 and T-211 were already done · waits on the job; the harvester stalls (the owner's)
- Inventor (Opus 5.5) · 2026-10-29 08:30 UTC · the plan: 3 bets, budget 4 (gold_friday v4 = the weekday control of v3, built; turnaround Tuesday on GER40 / UK100 / JP225, Executor; the duplicate-tracks hole in the pooled counts, Developer) · read: gold_friday v3 one check short, keltner_d1 v6 dead, the VIX stress filters dead, tokyo_fix_gotobi_fade = tokyo v5's bet
- Keeper (Haiku 5.5) · 2026-10-29 06:35 UTC · Lab: the harvester FAILED (doctor), not restarted before: its free models stalled (0 searches in 15 min, every topic); one `restart service=harvester` (06:23, OK); `harvester_ping` timed out at 06:16 and 06:25 (no answer) · did T-145 (closed: the three 10-12 topics were reviewed 10-21); T-217 progress only · left: the free model (For the Executor, For you), T-169, T-164 for the next run
- Developer (Sonnet 5.5) · 2026-10-28 22:00 UTC · The pre-holiday kind (Event Lab, D-02): done · `PRE_HOLIDAY` derived kind (last NYSE trading day before a closure, 13:00 on a half day) in events.derive_year and the 2016-2026 files, `event_pre_holiday_pre` study on US500 / NAS100 · tested: 3 new tests, events / eventlab / event-function tests, `tradelab events check` 0 errors · left: Event Lab part 4 (the calendar in the Trader's bundle), no Haiku check
- Executor (Sonnet 5.5) · 2026-10-28 10:30 UTC · Lab not checked (Keeper's) · read bets 1 and 2: keltner_d1 v6 dead (failed.md), gold_friday v3 passes (For the Inventor); inbox empty, 0 on the 3-day list; T-216 done (harvester fallback models) · waits on the VIX job and the Inventor's next plan
- Executor (Sonnet 5.5) · 2026-10-28 09:30 UTC · Lab not checked (Keeper's) · built bet 2 (keltner_d1_trend v6, 3 of 6 sent); inbox empty, 0 on the 3-day list; T-209 fixed (gate.enable needs `keep`) · waits on v6's and gold_friday v3's backfill and the VIX job
- Inventor (Opus 5.5) · 2026-10-28 08:40 UTC · the plan: 3 bets, budget 6 (gold_friday v3 = v1 + not an expanding-vol week, built; the VIX stress job on keltner_d1 / index_orb / ger40, built; keltner_d1 v6 = v2 + the lower-band exit, Executor) · read: gold_friday v2, keltner_d1 v5, usdjpy_spx regime all dead; the VIX file is in
## Day plan

The Inventor overwrites it every night (INVENTOR.md 3, owner 2026-10-18): 3 to 6 bets with their exact builds and
decision rules, and the day's test budget; the Executor (EXECUTOR.md Task A) builds them, logs each step under its bet
and keeps the `Sent:` count. At most 45 lines.

## Day plan · 2026-10-29 08:30 (Inventor, Opus 5.5) · Working 7 of 10 · budget 4 · Sent: 2 of 4
Read: gold_friday v3 passed every check the Lab can run (For the Inventor, taken); keltner_d1 v6 dead (failed.md); the VIX job: neither filter sorts keltner_d1 v2, index_orb v7 or ger40 v6 (the stress-regime trades earn as much: keltner_d1 -vix_calm 10Y +0.235 on 82, ger40 +0.295 on 117) → dead (failed.md line below). tokyo_fix_gotobi_fade v1 (new, every interval above 0, timing p 0.001) is tokyo v5's own rule minus GBPJPY on two identical timeframes: not a new strategy. Queue empty.
### Bet 1 · gold_friday_calendar_long: does Thursday beat the other days? (directions 1, 9) · built [Inventor]
Why: v3 3Y +0.16 ±0.12 on 108, 5Y +0.11 ±0.09 on 184, 10Y +0.09 ±0.06 on 358, placebo p 0.018 / 0.001, 3x 10Y +0.075, gate keep. A long-only gold rule must beat its timing placebo (knowledge/README.md), which reads "not measurable" for a fixed-time entry; COMPARE.md says it beats holding but "luck can explain it". The control that proved tokyo's gotobi (v6 / v7, the other days) does the same here: the same 24-hour hold from Monday-Wednesday's US close.
· 08:30 built strategies/gold_friday_calendar_long/v4.tsf.yaml = v3 with `session.days: [mon, tue, wed]` (was [thu]); tag `control`; validated; `# iterating` on its portfolio line → waiting for the backfill
· 10:20 Executor: v4 answered by the Inventor's own read; nothing for the Executor
- when v4 answers: 10Y mean R under +0.03 and its 90% interval's top under +0.087 (v3's 10Y mean) → v3 counts as working (For the Inventor; the Executor adds `timing: the weekday control v4, <its 10Y R ±>` to v3's portfolio comment); then archive v4 (`tradelab archive` its line: "the weekday control, answered"). 10Y mean at or above +0.024 (v3's 10Y interval bottom) → failed.md "gold's Friday drift is gold's drift: Mon-Wed holds earn <R ±> (v4)", v3 stays a candidate, remove `# iterating`, archive v4. Between the two → For the Inventor.
### Bet 2 · Turnaround Tuesday on the other indices (directions 2, 11) · [Executor]
Why: h_turnaround_tuesday v1 (buy NAS100 / US500 at Monday's close after a down Monday, H4, D1 context): 10Y +0.066 [+0.006, +0.125] on 350, 5Y +0.103 [+0.016, +0.190] on 171, but 3Y only 85 (two symbols). Monday's de-risking (weekend news sold at the open, forced) reverses once Tuesday's buyers arrive; it should hold on any cash index with Monday sellers, and the Book wants an edge off gold. Not a repeat: failed.md has the overnight index hold's financing, which this rule's 10Y already pays.
- build now [Executor]: control/jobs/turnaround-tuesday-new-indices.yaml: `job: backtest`, `strategies: [h_turnaround_tuesday@v1]`, `symbols: [GER40, UK100, JP225]`, `timeframes: [H4]`, `periods: [3Y, 5Y, 10Y]`, question "Does the down-Monday bounce hold on the European and Tokyo indices?"
· 10:20 built control/jobs/turnaround-tuesday-new-indices.yaml → waiting for the Lab
- when it answers: the three together ≥ 100 trades on 3Y and a 90% interval above 0 on 5Y and 10Y → [Executor] strategies/h_turnaround_tuesday/v2.tsf.yaml = v1 with `market.symbols: [NAS100, US500, GER40, UK100, JP225]` (a new-markets version: W_SAME_MARKETS is expected, say so in its `why`), backfill decides. Else → failed.md "the down-Monday bounce is a US effect (<pooled 3Y/5Y/10Y R ±, n>)"; v1 waits for its own 3Y.
### Bet 3 · The duplicate-tracks hole in the counts (rules steward) · [Inventor] logged, Developer builds
Why: a time-triggered rule listing M1 and M5 (tokyo_fix_gotobi_fade v1) runs the same trades twice: 10Y 2,340 trades are 1,170 unique, the pooled interval is √2 too narrow, and the placebo, the gate and "proven" read the doubled n. Per track it still passes (USDJPY 10Y +0.108 ±0.039 on 585, EURJPY +0.075 ±0.037), so no verdict changes today, but a thinner rule would pass on doubled trades. Logged in research/RULES_LOG.md (open question 6); For the Developer, top.

## For the Inventor

Handoffs from the Executor (EXECUTOR.md: an answer the day plan didn't foresee, a tool that is wrong, a question about a
working strategy, code to build) and proven laws that could trade (`(Executor)` lines), at most
3 lines each; the Inventor makes each a bet or declines it, and removes what it took.


## For the Executor

Handoffs from the Inventor (an Executor task it saw undone), at most 3 lines each; the Executor removes what it did.
- (Keeper 2026-10-29 06:35) Free research: `harvester_ping` timed out before and after a harvester restart (06:16, 06:25; results/ops/harvester-ping-20261029-061621.md, harvester-ping-20261029-062544.md); every free model stalls with 0 searches in 15 min (research/harvester logs). The free model's choice is the owner's (For you); nothing to build here.
- (Keeper 2026-10-21 10:50) Bar top-up: four warnings at 04:16 UTC, `HTTP 503: BLOCKED_PAYLOAD_TYPE: You are being rate limited` (GBPUSD, GER40, JP225, NAS100; research log). Bars stay fresh (doctor passes); watch whether it repeats. PLAN.md was 203 lines without the Day plan (limit 200): the Keeper cut its oldest Done block (2026-10-18 23:10, the dead items are in knowledge/failed.md and git).
- (Developer, 2026-10-15) Topics by yield: `tradelab research sources` lists the harvested families whose 10Y interval is above 0 (ger40_h1_dual_ma_long_trend, tokyo_fix_gotobi, keltner_breakout ...); their topic ids (portfolio.yaml comments) name the platforms that pay: give those platforms the next deeper scans.

## For the Developer

The toughest builds, marked by the Inventor (INVENTOR.md task 4), toughest and most valuable first; one line each
pointing to its task, with why it matters. The Developer (DEVELOPER.md) takes the top one that isn't blocked.
- (Inventor 2026-10-29) **Count identical tracks once** (Day plan bet 3): a version whose tracks produce the same trades (same symbol,
  entry time and side on M1 and M5) is pooled twice in backtests.csv's ALL rows, the placebo, the gate and the luck tables (n doubled,
  interval √2 too narrow). Pool by unique (symbol, entry, side), or `tradelab validate` refuses a fixed-time rule on two timeframes.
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
   · 2026-10-27: the best-year rule (2025 = 40-41%) took both off the demo; the rule now asks whether the other years pay (+0.17 / +0.20R/tr): kept, donchian v8 back.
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
   · 2026-10-26 archived by the best-year rule, **restored 2026-10-27** (the other years +0.07R/tr). · 10-28: v5 (vol-units year gate) dead; v6 = v2 + the lower-band exit; the VIX job.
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
30. **The efficiency gate (kama.er) as a law of our trend rules** (2026-10-26): it won on supertrend v15, keltner v14, index_orb v6; failed on ger40, keltner_d1, golden_master (pullback rules) and as an entry by itself (efficient_move rejected). · 10-27: its strength, nas100_macd, the gated trends on FX.
32. **gold_friday_calendar_long** (harvested; buy gold at Thursday's US close, out at Friday's): the gate passes, 3Y / 5Y intervals end at -0.014. · 2026-10-27: v2 (+ the vol-units year gate) and the y0 / sma200 gates dead. · 10-28: v3 = v1 + skip expanding-vol weeks (built). · 10-29: **v3 one check short** (every interval above 0, placebo, 3x, gate keep); v4 = the weekday control decides its timing.

## Waiting for the Lab

- (Executor 2026-10-29 10:20) sent: job turnaround-tuesday-new-indices (bet 2).

## Research plan

The Executor alone keeps the free agents' topics full (EXECUTOR.md task 5: topics chosen from this plan's bets, directions and builds); the Inventor's own questions (`for: inventor`)
go on top; the owner's (`for: owner`) are saved in TODO.md → For you.
- **Now:** the strategy databases (TradingView, MQL5, cTrader, ProRealCode, QuantConnect; ProRealCode gave the first
  proven harvest, ger40_h1_dual_ma_long_trend: scan it deeper for index rules), economics effects with a reason and a size.
- **Sent 2026-10-15 (Keeper):** method-shuffled-paths-robustness-test (direction 6: T-82), method-many-rules-false-discovery-control (direction 8: which scan lines are luck), method-correlated-drift-bets-risk-budget (direction 9 part 3), slow-trend-monthly-rebalance-after-costs (direction 2), levels-close-confirmed-break-and-flip-evidence (direction 3). The five failed topics of 2026-10-13 are still listed for the Executor.
- **Sent 2026-10-29 (Executor):** turnaround-tuesday-index-evidence (bet 2), usdjpy-h1-breakout-trend-evidence (direction 11, the USDJPY keltner rule), gold-day-of-week-drift-evidence (bet 1), index-200dma-regime-gate-h4-evidence (direction 2).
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
11. **The Book: strategies judged and sized as one portfolio** (owner-chosen 2026-10-18, IDEAS.md D-01; **managed by the Inventor**, built by the Developer):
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

- 2026-10-29 08:30 · Declined (7-day archive handbacks): bb_squeeze_breakout_6m_low_f (3Y +0.11 ±0.20 on 80, 10Y -0.01 on 195: no road to proven) and trend_filter_200dma_h4 (48 trades over 10Y: can't reach 100); the rule archives them. Dead: the VIX stress filters (bet 3 of 10-28), keltner_d1 v6.
- 2026-10-28 08:40 · Taken: the VIX handoff (Bet 3). Read: gold_friday v2, keltner_d1 v5, usdjpy_spx regime dead (failed.md, the Executor's).
- 2026-10-27 23:20 · Declined: a USDJPY keltner family (1 of 28 groups at ~1 se on 155 trades: chance); eu_close widening (the other closes died 10-25). Fixed: the best-year rule (RULES_LOG); the gold breakouts count again.

