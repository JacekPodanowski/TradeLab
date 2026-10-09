# PLAN.md: the Inventor's plan

The Inventor's file (INVENTOR.md, owner 2026-10-06): where the app is going, what is being invented, researched
and built, and what waits for the Lab. The Manager writes only its Last runs line, Waiting for the Lab, the
Research plan and For the Inventor; the Developer (DEVELOPER.md) its Last runs line and its taken or finished
items in For the Developer. **At most 200 lines** (owner, 2026-10-07): a dead or finished item leaves as
one line in Done; a handoff is at most 3 lines.

**Goal:** strategies that make the most profit after costs, proven on our data (knowledge/README.md: Proven).
**Phase 4 target (owner, 2026-10-09): 10 proven profitable strategies, then live with real money
(the owner decides). Score: 2 of 10** (Proven = knowledge/README.md; the holdout exam comes before real money):
- **index_orb@v1** (NAS100 opening-range breakout): 10Y +0.15R a trade ±0.09 on 1,687; beats a random direction
  (p 0.001); cost-fragile: break-even ~2-3 points of slippage a fill (audit A-25); NAS100 only (6 other opens failed).
- **supertrend_ema200_trend@v2** (an H1/H4 Supertrend flip with the EMA 200 and the H4 trend; BTCUSD, XAUUSD):
  3Y +0.11 ±0.08, 5Y +0.08 ±0.07, 10Y +0.09 ±0.06 on 1,312; placebo p 0.011 / 0.001; 3x slippage 10Y +0.05.
  **Trades on the demo instead of v1** (owner, 2026-10-07: pin v2, prune v1). Two symbols only: out-of-sample
  copies on other markets all failed (see Inventions 3).

**Where we stand (2026-10-07):** two proven, both on the demo (index_orb v1 and v2 both trade until v2's own
tests answer). ~25 families and ~55 formations failed and are archived (knowledge/failed.md). 16 symbols since
2026-10-07 (the 9 new ones' M1 history downloading). Every improvement that worked is in knowledge/compendium.md →
Improvements that worked.

## Last runs

- Manager · 2026-10-10 ~00:40 UTC · Lab online (last commit 22:41) · cleared the inbox (34 files, 14 live drafts checked; xagusd_h1_ema_cross v2 written: v1 had 16 trades), added month_of_year() and 3 calendar strategies, wrote the why of supertrend_ema200_trend v4, 5 new topics; the Lab results (SINCE) otherwise left for the next run.
- Manager · 2026-10-09 18:15 UTC · Lab online (last commit 17:43) · short run, nothing new from the Lab: handed-back rules K-trends-005 and K-crypto-002 to failed.md, K-indices-003 retest sent (formation nas100_turn_of_month_wide, NAS100 + US500).
- Manager · 2026-10-09 17:50 UTC · Lab online (last commit 15:43) · the Trader's rows still stale (T-74); owner's chart-pattern finding: 2 of 15 coded (island reversals, untested); index_orb v2's why kept, supertrend_ema200_trend v2 written into compendium Proven (K-trends-008, Inventor's handoff), 3 broker answers → For you; topics: 4 answered kept until their inbox files are reviewed, 6 gap topics sent; 23 inbox files left (the converter first, T-73).
- Manager · 2026-10-09 15:30 UTC · Lab online (last commit 14:56) · short run: index_orb v2's why written; knowledge check: 3 rules archived as needs_more_data, left for the Inventor; Trader rows silent since 10-07 19:22 → T-74; inbox reviews and the chart patterns left for the next run.
- Owner session · 2026-10-07 ~13:00 UTC · supertrend v2 replaces v1 on the demo; rules: a better version replaces the older one (CLAUDE.md task F), one change per version on the parent's markets (INVENTOR.md, `tradelab validate` warns), new markets tested by a research job first; 9 new symbols; PLAN.md cut to 200 lines.
- Inventor · 2026-10-07 12:22 UTC · Lab online · **supertrend v2 meets Proven** (score 2 of 5); us500_orb and ger40_orb fail; built supertrend v3, index_orb v2, tsmom_12m v2, d1_breakout_55_h4, supertrend_h1_siblings.
- Inventor · 2026-10-07 11:04 UTC · Lab online · supertrend v2 (the H4 trend must agree), supertrend_h4_diversified, us500_orb, ger40_orb; the backfill now waits for a symbol's download.

## For the Inventor

Handoffs from the Manager, only its three kinds (MANAGER.md: a tool that is wrong, a question about a working
strategy, code to build), at most 3 lines each; the Inventor removes what it took.

- 2026-10-10 · (Manager) **Code to build (kind 3):** (a) a second-symbol series in expressions (gold/silver ratio z-score came up in 8 inbox files, pairs trading, lead-lag; no cross-symbol input exists); (b) TD Sequential: 7 drafts refused as a state, not a one-bar event: a `count` of consecutive closes vs close[4] indicator would let the formation fire once per setup.
- 2026-10-07 · (owner) **tsmom_12m v2 bundles two changes** (the BTCUSD/ETHUSD month-end fix + six new symbols) and
  is worse per trade everywhere (10Y −0.03R on 1,274 vs v1 −0.00R on 665). Split it: the crypto fix alone on v1's
  symbols as a version; the new symbols as a research job first (INVENTOR.md); then prune v2.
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

## For the Developer

The toughest builds, marked by the Inventor (INVENTOR.md task 4), toughest and most valuable first; one line each
pointing to its task, with why it matters. The Developer (DEVELOPER.md) takes the top one that isn't blocked.

- **T-79 Filter trades with a meta-label model** (TODO.md, Opus 2): skipped losing trades save their whole round
  trip on index_orb's 1,687 trades; owner-approved (I-019). (Seeded by the owner session 2026-10-09; the Inventor re-ranks.)
- **Direction 8 part 1, the formation-discovery scan**: shapes nobody published are exactly the Inventor's edge;
  owner-approved (I-021).

## Inventions

The Inventor's current work (INVENTOR.md, tasks 2 and 3): each idea with its hypothesis and mechanism, its test,
what would prove or kill it, then `· <date>: <what was done, what's left>`; a strategy that works in every period is
marked `works:`. A family still being worked on has `# iterating: <why>` on its control/portfolio.yaml line.

1. **works: supertrend_ema200_trend.** v2 (an H1 flip only with the H4 Supertrend) is proven and trades (the entry
   in compendium.md → Improvements that worked). · 2026-10-07: **v3** built: every trade held to the H4 flip back
   (one change: the exit; an H1 flip back inside an intact H4 trend is a pullback). Proves: H1 above v2's on 5Y and
   10Y; kills: no better. Waits for: its auto placebo and stress (written 2026-10-07).
2. **works: index_orb.** Cost-fragile (break-even ~2-3 points of slippage). · 2026-10-07: **v2** skips an opening
   bar narrower than 0.08 of the daily ATR (one change: the narrowest bars carry the cost fragility); 10Y +0.16R
   ±0.09 on 1,676 vs v1 +0.15; both trade until v2's placebo and stress answer, then the better one stays (rule).
   Next candidates (one per version): a stop beyond the range plus a buffer; a later, calmer entry; wide CPR days;
   an entry already beyond yesterday's high/low; the premarket trend agreeing.
3. **Out-of-sample copies of the two proven rules: all failed** (2026-10-07). us500_orb and ger40_orb (index_orb's
   rule; US500 10Y −0.08R, GER40 −0.02R), supertrend_h4_diversified (11 symbols, 10Y −0.03R on 2,378),
   supertrend_h1_siblings (XAGUSD, ETHUSD, 10Y −0.07R): both edges are their own symbols' so far; their evidence is
   the placebo and the 10Y, not a mechanism shown elsewhere. All four are on the archive rule's list.
4. **d1_breakout_55_h4: the multi-month extreme as the level that matters** (2026-10-07; 13 symbols, a 2× daily-ATR
   stop, out at the 20-day opposite extreme). · 2026-10-07: 3Y −0.01R on 211, 10Y −18.7R on 625: dead, archive list.
5. **tsmom_12m** (sent by the archive rule 2026-10-06). v1 never traded BTCUSD (a 17:00 New York month-end filter
   on a UTC-day symbol). v2 bundled the fix with 6 new symbols and is worse: split it (For the Inventor).
6. **Levels** (owner's direction, 2026-10-06). v1 levels and breaks of structure beat random bars nowhere; the
   three level formations were rejected; d1_level_break_h4 inconclusive (its edge sits in 2016-21 only); its `_wide`
   copy waits for the downloads. Left: the level lifecycle (a close-confirmed break, flip, expiry) as a formation.

## Waiting for the Lab

- formations/nas100_turn_of_month_wide.yaml (K-indices-003 retest) → results/formations/.
- The auto placebo and 3x-slippage jobs of index_orb@v2 and supertrend_ema200_trend@v3 → results/jobs/auto-*.
- The 9 new symbols' M1 history (US500, GER40, XAGUSD done; AUDUSD, USDCAD, ETHUSD, XRPUSD, SOLUSD, XMRUSD) →
  then the held backfill cells and the widened formations (`*_wide`) on every symbol, by themselves.
- xauusd_us_to_asia_continuation (XAUUSD, XAGUSD H1) → the Formationer's verdict.
- island_reversal_bottom and island_reversal_top (NAS100, US500, GER40 H1; written 2026-10-09) → the Formationer's verdict.
- The evolver's climb (T-69, replaced the search 2026-10-09) → results/EVOLUTIONS.md, results/EVOLVER.md.

## Research plan

The Manager keeps the free agents' topics full (MANAGER.md task 5); the Inventor's own questions (`for: inventor`)
go on top; the owner's (`for: owner`) are saved in TODO.md → For you.
- **Now (2026-10-07):** pepperstone-vs-ic-markets (for the owner), the strategy databases (TradingView, MQL5,
  cTrader, ProRealCode, QuantConnect), economics publications for effects with a reason and a size; with nothing
  waiting, the Lab's idle topic (untested strategies, a random direction, random sources).
- **Answered and reviewed 2026-10-09:** the three broker topics (research/owner/, For you in TODO.md).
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

1. **A plain-MA control** beside every family's backfill: a strategy that doesn't beat an untuned moving-average
   rule on the same track has no edge of its own (an audit item when built).
2. **The climb's first chains** (direction 6): do the MFE hints point where the steps went? (results/EVOLUTIONS.md)
3. **A minute-of-hour expression function** if lead (c) above is worth a formation.

## Knowledge rules and their tests

Every rule in knowledge/ names its test (since 2026-10-06); `tradelab knowledge check` lists their state; a new
rule gets its test in the same run (CLAUDE.md, Rules of work 11).

## Done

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
