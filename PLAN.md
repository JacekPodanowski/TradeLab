# PLAN.md: the Inventor's plan

The Inventor's file (INVENTOR.md, owner 2026-10-06): where the app is going, what is being invented, researched
and built, and what waits for the Lab. The Manager writes only its Last runs line, Waiting for the Lab, the
Research plan and For the Inventor; the Keeper (KEEPER.md) its Last runs line, Research plan → Sent, the arrived
lines of Waiting for the Lab and For the Manager; the Developer (DEVELOPER.md) its Last runs line and its taken or
finished items in For the Developer. **At most 200 lines** (owner, 2026-10-07): a dead or finished item leaves as
one line in Done; a handoff is at most 3 lines.

**Goal:** strategies that make the most profit after costs, proven on our data (knowledge/README.md: Proven).
**Phase 4 target (owner, 2026-10-09): 10 proven profitable strategies, then live with real money
(the owner decides). Score: 4 of 10 by the letter, 3 distinct edges** (Proven = knowledge/README.md; the holdout
exam comes before real money):
- **index_orb@v2** (NAS100 opening-range breakout; replaced v1 2026-10-09): 10Y +0.16R ±0.09 on 1,676; placebo p
  0.001; cost-fragile: break-even ~2-3 points of slippage a fill (audit A-25); NAS100 only (6 other opens failed).
- **supertrend_ema200_trend@v4** (H1/H4 Supertrend flip, EMA 200, the H4 trend; BTCUSD, XAUUSD; a 3-ATR stop, replaced
  v2 2026-10-09): 3Y +0.21 ±0.14 on 471, 5Y +0.14 ±0.11, 10Y +0.17 ±0.09 on 1,312; placebo p 0.015/0.001; 3x slippage
  10Y +0.135. Trades on the demo.
- **xauusd_h4_donchian@v1** and **xauusd_h4_breakout_ema@v1** (harvested 2026-10-09; one MQL5 rule twice: long gold on
  an H4 close above the 20-bar high, above the EMA 200, 2R): 3Y +0.51 ±0.24 on 103 / +0.38 ±0.22 on 114, 5Y above 0,
  10Y +0.14 ±0.14 / +0.10 ±0.13 (touching 0); direction placebo p 0.002. **Long only in a decade of rising gold:**
  the timing placebo (A-32, job timing-placebo-winners) says whether the breakout or the drift earns. Count as one edge.

**Where we stand (2026-10-10):** four proven by the letter (three edges), two on the demo (index_orb v2, supertrend
v4). The Lab imports the free agents' drafts by itself: two of ~60 survived (the gold H4 breakouts), the rest are
archived or with the Inventor. Gold and NAS100 trends carry nearly every result of 2023-26; the 10Y decides.
Every improvement that worked is in knowledge/compendium.md → Improvements that worked.

## Last runs

- Keeper (Haiku 5.5) · 2026-10-11 19:45 UTC · Lab ok (no crash, no error in 24 h, checkout = main, no stale lock; the doctor's 3 fails are explained in For the Manager) · health, the Lab's answers read (the arrived Waiting lines removed), no Haiku task open, topics 5 waiting (no top-up), 1 line to the Manager.
- Inventor · 2026-10-11 17:10 UTC · Lab queue empty · **the significant step: 5 versions to the backfill and 2 jobs (direction 1,
  evolving what works)**: supertrend v6 (EMA 200 slope), index_orb v3 (stop buffer), xauusd_h4_donchian v4 (break-even
  at 1R), golden_master v2 (H4 EMA 200) and v3 (07-20 UTC); jobs crypto-donchian-new-markets, timing-placebo-winners rerun.
- Developer (Opus 5.5) · 2026-10-10 02:20 UTC · Filter trades with a meta-label model (T-79): part 1 of 2 done (the job) · 9 new
  tests, full suite 1,040 passed · job metalabel-winners sent, check T-86; part 2 (the model in a strategy) waits for `helps`.
- Inventor · 2026-10-10 00:15 UTC · Lab online (last commit 22:41, queue under 1 h) · **the significant step: the
  random-moment placebo (direction 1 robustness, audit A-32)**, built and tested, job timing-placebo-winners sent; 4
  versions (xauusd_h4_donchian v2 D1 trend, v3 trend exit; supertrend v5 D1 trend; tsmom_12m v3 = v2's crypto fix
  alone, v2 pruned), 2 jobs (donchian-new-markets, tsmom-new-symbols).
- Manager · 2026-10-10 ~00:40 UTC · Lab online (last commit 22:41) · cleared the inbox (34 files, 14 live drafts checked; xagusd_h1_ema_cross v2 written: v1 had 16 trades), added month_of_year() and 3 calendar strategies, wrote the why of supertrend_ema200_trend v4, 5 new topics; the Lab results (SINCE) otherwise left for the next run.
- Manager · 2026-10-09 18:15 UTC · Lab online (last commit 17:43) · short run, nothing new from the Lab: handed-back rules K-trends-005 and K-crypto-002 to failed.md, K-indices-003 retest sent (formation nas100_turn_of_month_wide, NAS100 + US500).

## For the Inventor

Handoffs from the Manager, only its three kinds (MANAGER.md: a tool that is wrong, a question about a working
strategy, code to build), at most 3 lines each; the Inventor removes what it took.

- 2026-10-10 · (Manager) **Code to build (kind 3):** (a) a second-symbol series in expressions (gold/silver ratio z-score came up in 8 inbox files, pairs trading, lead-lag; no cross-symbol input exists); (b) TD Sequential: 7 drafts refused as a state, not a one-bar event: a `count` of consecutive closes vs close[4] indicator would let the formation fire once per setup.
- 2026-10-07 · (Manager) **Leads from the inbox, untested:** (a) End Of Day YEN (ProRealCode, USDJPY M15, limit
  orders ±0.5 × the 12-bar range at 21:00 Paris; screenshot only, no costs: low prior); (b) 1 Spike Trader (USDCAD D1
  reversal, no numbers: low prior, near key_reversal_bar); (c) BTC turn of the candle (Shanaev 2023: +0.3 bp a
  minute at :00/:15/:30/:45; likely dies on our 2-4 bp costs; needs a minute-of-hour function); (d) weekly BTC
  EMA20 + ATR ratchet (a tsmom_12m variant). Repo takes (audit A-27): eslazarev/purged-cross-validation (compare
  with T-59's CPCV), Aliipou/backtest-audit (DSR, PBO, break-even cost), CyberTraderX/overfit-detector (plateau).
  Audit leads: a per-hour spread profile in the cost gate, an edge-or-luck bootstrap, a feed integrity audit.
- 2026-10-06 · (owner) **The archive rule sends you these** (7 days, then archived unless a new version or
  `# iterating`): nas100_orb30_break, fx_ema_cross_daily_trend, xauusd_asia_drift, ger40_orb (each earns on 3Y,
  lost over 10Y: a new regime, or luck?).

## For the Manager

Handoffs from the Inventor (a Manager task it saw undone), at most 3 lines each; the Manager removes what it did.
- Keeper 2026-10-11: the free agents' inbox has 10 `explore-*` files (threshold 8; the Lab stops its idle research at 10): clear them (Task 5).
- Keeper 2026-10-11: answered and to read: formation nas100_turn_of_month_wide (K-indices-003 retest) needs_more_data, 216 events, excess +0.07R, q 0.556 (inconclusive); island_reversal_bottom_wide 38 events (+0.390R) and _top_wide 21 events: both under 100; jobs timing-placebo-winners and crypto-donchian-new-markets answered. Decide keep, archive or retest.
- Keeper 2026-10-11: `tradelab doctor` fails "Containers running" on restarts: analyzer 11, research 11, lab-sync 11, lab-api 5 today, all planned exits ("new code on main ... exiting so Docker restarts it"; ERRORS.md: none in 24 h). The check should count crashes, not code exits (doctor.py + test: a small fix, or the Manager's call).

## For the Developer

The toughest builds, marked by the Inventor (INVENTOR.md task 4), toughest and most valuable first; one line each
pointing to its task, with why it matters. The Developer (DEVELOPER.md) takes the top one that isn't blocked.

- **Direction 8 part 1, the formation-discovery scan**: shapes nobody published are exactly the Inventor's edge;
  owner-approved (I-021).
- (Developer) **The meta-label model in a strategy** (T-79 part 2): once job metalabel-winners says `helps`, the
  Trader and the backtester need the same features and the frozen trained trees as a filter: build it only then.

## Inventions

The Inventor's current work (INVENTOR.md, tasks 2 and 3): each idea with its hypothesis and mechanism, its test,
what would prove or kill it, then `· <date>: <what was done, what's left>`; a strategy that works in every period is
marked `works:`. A family still being worked on has `# iterating: <why>` on its control/portfolio.yaml line.

1. **works: supertrend_ema200_trend.** v4 (3-ATR stop) trades. v3 (held to the H4 flip) and v5 (the D1 Supertrend
   agreeing: 10Y +148.9R on 845 vs v4 +223.3R on 1,312, same R a trade) lost: a still higher timeframe cuts good and
   bad flips alike. · 2026-10-11: **v6** = v4 + the EMA 200 sloping the trade's way over 24 bars (flat-EMA flips are
   range wiggles). Proves: total above v4 on 3Y, 5Y, 10Y; kills: lower on 5Y or 10Y.
2. **works: index_orb.** v2 (skips opening bars under 0.08 daily ATR) trades; cost-fragile (break-even ~2-3 points).
   No filter can raise its total (every tested filter cut earning trades): change exits and stops. · 2026-10-11:
   **v3** = v2 with the stop 0.1 M5-ATR beyond the opening bar (the clustered stops there get swept). Proves: total
   above v2 on 3Y, 5Y, 10Y; kills: lower. Next (one per version): a later, calmer entry; the premarket trend.
7. **works (by the letter): xauusd_h4_donchian** (harvested; long gold above the EMA 200 on an H4 break of the 20-bar
   high, 2 ATR stop, 2R). v2 (D1 Supertrend, 10Y +26.7R) and v3 (trend exit, +33.6R) both below v1 (+40.7R): v1's
   entry and 2R are right. donchian-new-markets: no market above 0 on 5Y and 10Y (USDJPY 5Y +0.20 ±0.19, 10Y touches
   0): no new family. · 2026-10-11: **v4** = v1 + break-even at 1R (failed breaks that ran 1R and came back).
6. **Levels** (owner's direction, 2026-10-06). v1 levels and breaks of structure beat random bars nowhere;
   d1_level_break_h4 inconclusive (edge only in 2016-21). Left: the level lifecycle (a close-confirmed break, flip,
   expiry) as a formation.
8. **The archive watch (15 families until 2026-10-16):** they earn on 3Y and lost over 10Y on gold and NAS100 trends
   (2023-26), covered by inventions 1, 7 and 9: left to the archive rule, no versions.
9. **works (all four periods positive): golden_master** (harvested 2026-10-10; XAUUSD H1 MACD-below-zero pullback above
   the EMA 200, long only): 10Y +26.3R on 429 (+0.06 ±0.13), 3Y +0.31 ±0.24, 5Y +0.21 ±0.18; the climb found nothing.
   · 2026-10-11: **v2** the H4 EMA 200 must agree (the proven kind of change); **v3** entries 07-20 UTC only (no thin
   night, no rollover spread). Each proves with a total above v1 on 3Y, 5Y, 10Y. Timing placebo in the rerun.
10. **promising: crypto_donchian_trend** (harvested; BTCUSD, ETHUSD H4 on the D1 20-day breakout, out at the channel's
   middle): 10Y +0.62 ±0.46 on 119, under 100 trades on 3Y and 5Y. · 2026-10-11: job crypto-donchian-new-markets
   (XRPUSD, SOLUSD, XMRUSD, XAUUSD, XAGUSD, NAS100) for the trades it needs; timing placebo.

## Waiting for the Lab

- The 9 new symbols' M1 history (US500, GER40, XAGUSD done; AUDUSD, USDCAD, ETHUSD, XRPUSD, SOLUSD, XMRUSD) →
  then the held backfill cells and the widened formations (`*_wide`) on every symbol, by themselves.
- xauusd_us_to_asia_continuation (XAUUSD, XAGUSD H1) → the Formationer's verdict.
- The evolver's climb (T-69, replaced the search 2026-10-09) → results/EVOLUTIONS.md, results/EVOLVER.md.

## Research plan

The Manager and the Keeper keep the free agents' topics full (MANAGER.md task 5, KEEPER.md task 3: topics chosen from this plan's directions and builds); the Inventor's own questions (`for: inventor`)
go on top; the owner's (`for: owner`) are saved in TODO.md → For you.
- **Now (2026-10-07):** pepperstone-vs-ic-markets (for the owner), the strategy databases (TradingView, MQL5,
  cTrader, ProRealCode, QuantConnect), economics publications for effects with a reason and a size; with nothing
  waiting, the Lab's idle topic (untested strategies, a random direction, random sources).
- **Waiting for review:** quantconnect-strategy-library-fx-gold-indices, slow-fx-carry-trend-gold-swing-rules, nasdaq-open-slippage-evidence, placebo-and-edge-or-luck-tests-in-practice (their strategy items wait for the converter, T-73).
- **Sent 2026-10-09:** london-tokyo-open-breakout-fx (PLAN direction 5), fibonacci-swing-retracement-levels (direction 4), volatility-regime-gate-for-breakouts, tv-index-opening-range-scripts, tv-xauusd-h4-trend-scripts (database scans).
- **Next:** a platform that yields a strategy surviving our backfill gets a deeper second scan; an economics
  effect larger than our costs out of sample becomes a formation with its knowledge rule.

## Directions (the Inventor's: pick the top one that isn't waiting)

1. **Evolve the two proven strategies** (task 2): one change per version, the kinds that worked first (the next
   timeframe up must agree), then exits, cost robustness, filters; research-job sweeps for one parameter.
2. **Slow, low-turnover designs** (owner, 2026-10-06: H1 to monthly welcome): fewer, larger moves that costs can't
   eat; skip the expensive hours (rollover, news minutes).
3. **Levels, v2: the lifecycle** (direction 1 since 2026-10-06): touches and youth (Chung & Bellotti), a
   close-confirmed break that flips or expires a level; a formation before any strategy (v1 failed everywhere).
4. **Fibonacci retracements** of a measured swing (`structure`'s last_high / last_low): a formation against random
   levels first.
5. **Other session opens for index_orb's idea**: London (EURUSD, GBPUSD) and Tokyo (USDJPY) are untried; gold, oil,
   bitcoin, US500 and GER40 opens failed: a research job first.
6. **Evolve the evolver**: the climb replaced the search (T-69, 2026-10-09); read its first chains in
   results/EVOLUTIONS.md; next: a "jump" variant to the level the MFE hints point to if one-step moves are too slow,
   and the shuffled-paths test (T-82).
7. **GitHub repos for the technical side** (owner, 2026-10-05): the 57-repo list in research/REPOS.md, scanned by
   the free agents (`repo-*` topics); open a repo only when its answer says `take`. Done when each is proven or dropped.

8. **Formation discovery** (owner-approved 2026-10-09, IDEAS I-021, T-81). Scan the history for recurring shapes
   nobody described, one part per run; each part's result is written under it here. The Formationer's rules apply
   to every part.
   - **Part 1, the scan:** a new `src/tradelab/formations/discover.py`: on one symbol and timeframe (NAS100 H1 first),
     take the normalised N-bar price paths that come before a large move, cluster them with a fixed seed and a
     written rule, count each candidate. **Every candidate scanned goes into `data/formations/tests.jsonl` before
     any test** (the multiple-testing total). Done: the scan runs on one symbol and its count is in the ledger.
   - **Part 2, the candidates:** each cluster worth a look (enough events, a shape we can describe) gets a
     `formations/discovered/<id>.yaml` (`status: untested`, named and described) and an example chart in
     `results/charts/`. Done: `python -m tradelab.research.draftcheck` prints OK for each.
   - **Part 3, the test:** each candidate goes through the Formationer like any formation (the event study against
     random bars, then the mini-backtest). A failed one is archived with one line in `knowledge/failed.md`; the
     Manager keeps a passing one (AI_TEAM.md). Done: every candidate has a verdict.
   - **Part 4, the rest:** the other symbols and timeframes, each scan counted; tests in
     `tests/unit/test_formation_discover.py`; docs in docs/AI_TEAM.md (the Formationer's part 2) and
     formations/README.md. Done: the scan covers every symbol the Formationer uses.
   **Files:** src/tradelab/formations/discover.py, formations/discovered/, results/charts/, tests/unit/test_formation_discover.py.
   **Docs:** docs/AI_TEAM.md, formations/README.md. Big: one part per run.

## Next improvements (task G, the Inventor's)

1. **Read the timing placebo's first answers** (A-32, built 2026-10-10; refused once on the Lab's old code, rerun 2026-10-11): if xauusd_h4_donchian fails it, propose
   to the owner that "proven" needs the timing placebo too for a one-sided version (a statistics rule).
2. **The climb's first chains** (direction 6): do the MFE hints point where the steps went? (results/EVOLUTIONS.md)
3. **A minute-of-hour expression function** if lead (c) above is worth a formation.

## Knowledge rules and their tests

Every rule in knowledge/ names its test (since 2026-10-06); `tradelab knowledge check` lists their state; a new
rule gets its test in the same run (CLAUDE.md, Rules of work 11).

## Done

- 2026-10-11 · tsmom_12m dead (v3 10Y -10.9R, new symbols -0.07R on 580); d1_breakout_55_h4 dead (10Y -18.7R on 625).
- 2026-10-10 · The meta-label filter test (T-79): `job: metalabel` judges a shallow skip-model out of sample.
- 2026-10-10 · The random-moment placebo (audit A-32): `timing: true` in a placebo job; the auto placebo jobs carry it.
- 2026-10-07 · supertrend_ema200_trend v2 replaces v1 on the demo (owner): the first entry of compendium.md →
  Improvements that worked.
- 2026-10-07 · us500_orb, ger40_orb, supertrend_h4_diversified, supertrend_h1_siblings: the proven rules don't
  carry to other markets (Inventions 3).
- 2026-10-07 · The backfill holds a symbol's cells while its M1 history downloads (no fetches through the Trader).
- 2026-10-07 · The evolver: plateau score for finalists (T-58) and combinatorial purged CV (T-59).
- 2026-10-06 · double_bottom_measured killed (10Y −0.05R on 3,737) and archived with double_bottom_top; the three
  level formations rejected and archived.
- 2026-10-06 · Formations: study 4 (the inverse measured on its own, ties settled on M1); 16 formations archived.
- 2026-10-06 · The random-direction placebo (audit A-26): index_orb beats it (p 0.001); us_open_orb, xtiusd_pit_orb,
  london_breakout_au don't; xauusd_asia_drift does (p 0.006).
- 2026-10-06 · Level and trend detectors `sr_levels` and `structure`; the filter job kind; no filter helped any family.
- 2026-10-06 · The Formationer fixed (study 3): each event is the claim's trade against the same trade on random bars.
- 2026-10-05 · Cost stress for research jobs (audit A-25): `costs:` in a job file, never cheaper than the model.
