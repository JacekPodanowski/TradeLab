# PLAN.md: the Inventor's plan

The Inventor's file (INVENTOR.md, owner 2026-10-06): where the app is going, what is being invented, researched
and built, and what waits for the Lab. The Manager writes only its Last runs line, Waiting for the Lab, the
Research plan and For the Inventor; the Keeper (KEEPER.md) its Last runs line, Research plan → Sent, the arrived
lines of Waiting for the Lab and For the Manager; the Developer (DEVELOPER.md) its Last runs line and its taken or
finished items in For the Developer. **At most 200 lines** (owner, 2026-10-07): a dead or finished item leaves as
one line in Done; a handoff is at most 3 lines.

**Goal:** strategies that make the most profit after costs, proven on our data (knowledge/README.md: Proven).
**Phase 4 target (owner, 2026-10-09): 10 proven profitable strategies, then live with real money
(the owner decides). Score: 4 of 10 (2026-10-13: keltner_breakout v3 joins; 2026-10-12: ger40_h1_dual_ma_long_trend; the two gold breakouts are drift candidates, I-023)** (Proven = knowledge/README.md; the holdout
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
  on 5,209; direction and **timing placebo p 0.001 / 0.001**. **Thin and cost-fragile:** 3x slippage 10Y -0.005R (the H1
  tracks); oil loses on every period. Not on the demo.
- **xauusd_h4_donchian@v1** and **xauusd_h4_breakout_ema@v1** (one MQL5 rule twice: long gold on an H4 close above the
  20-bar high, above the EMA 200, 2R): above 0 in every period, but **candidates: the drift** (I-023): the timing placebo
  (10Y p 0.14 / 0.29) says the drift above the EMA 200 earns, not the breakout. Their home is direction 9.

**Where we stand (2026-10-13):** four proven (index_orb, supertrend, ger40_h1_dual_ma_long_trend, keltner_breakout: thin) plus two gold drift candidates, two on the demo (index_orb v2, supertrend
v7). The Lab imports the free agents' drafts by itself: two of ~60 survived (the gold H4 breakouts), the rest are
archived or with the Inventor. Gold and NAS100 trends carry nearly every result of 2023-26; the 10Y decides.
Every improvement that worked is in knowledge/worked.md → Improvements that worked.

## Last runs

- Manager (Sonnet 5.5) · 2026-10-14 01:10 UTC · Lab ok (doctor: Trader flat and TRADING, heartbeat 3 s; 4 explore topics still time out on the free model, T-145) · cleared the inbox (8 files, 0 left; 12 imported drafts left to the Lab, tokyo_fix_gotobi checked) · demo: **ger40_h1_dual_ma_long_trend switched on, pin v6** (swing score 3.57/3.03/3.01, placebo and 3x stress passed); xauusd donchian v5 / breakout_ema wait for their timing placebo (drift candidates), keltner v3/v4 fail the 3x stress on 10Y · K-mass-001/003: needs_more_data, kept under test · 2 topics added.
- Keeper (Haiku 5.5) · 2026-10-13 22:20 UTC · broken: the free research topics explore-20261013-1306 to -1909 timed out on the free model ("free limit?", harvester log 14:06 to 21:10 UTC), restart of the harvester asked (`restart service=harvester`, answer pending); doctor's 3 fails were the Trader's and lab_ops' snapshot lag, re-checked in the run note · T-141 done (docs hours), T-142 done (both fear formations under 100 events, verdicts in TODO History); 5 topics sent (Research plan), 1 database scan of 5 · left for the Manager: the 5 answered topics in topics.yaml (review, then remove), K-mass-003's two verdicts (For the Manager), T-127 (DATA.md's last pass 2026-10-09 has none of the 7 new symbols yet: a check for the next weekly pass)
- Developer (Opus 5.5) · 2026-10-13 13:30 UTC · Sentiment in the engine (K-mass-003): done · `sentiment` indicator
  (strategy/indicators.py): CNN's index, its indicators' raw values or the crypto index as of the bar's close, a day's
  reading only from the next UTC midnight, unknown after 5 days without one; the validator warns W_LIVE_DATA (the Trader has
  no results/, so it never trades there yet); the PC helper runs such a file only on the VPS's copy of the CSV · formations
  fear_index_extreme_fear_rebound (US500, NAS100) and crypto_fear_extreme_fear_rebound (BTCUSD, ETHUSD) test K-mass-003 ·
  7 new tests, the reached suite · left: the verdicts (Haiku check T-142). Also fixed: every evolver plan failed since 11:59 UTC on
  vol_regime_momentum_d1's archived file; a chain whose base file is gone now ends as `gone`.
- Inventor (Opus 5.5) · 2026-10-13 12:40 UTC · Lab queue empty · **the significant step: 5 versions and 7 jobs to the Lab
  (directions 1, 2)**: keltner v4 (break-even), ger40 dual-MA v6 (260-point target, from the sweep), the signal exit for three
  watched families (ichimoku_tk_cloud v2, fx_ema_cross_daily_trend v2, turtle_fixed_bracket v2); jobs: keltner new markets,
  stop and band sweeps, supertrend and ger40 stop sweeps, golden_master target sweep, ger40_four_ema stop sweep. Read:
  **keltner_breakout v3 proven (4 of 10)**; index_orb v4, ger40 v4/v5, golden_master v6 lost; jp225 and London opens archived.
- Keeper (Haiku 5.5) · 2026-10-13 10:10 UTC · Lab ok (doctor 20 of 20 pass; 13 explore files in the inbox, at the threshold 10) · T-140 done (History); Keeper hours fixed in 6 docs and prompts, T-141 (Haiku 1) does the Inventor's and Manager's hours; K-mass-002 to failed.md; Task 4.4 done: 35 candidates, 18 pass both tests, 5 new For you (ger40_four_ema_long@v2 left out, your 2026-10-12 note); digest and run note in the journal · left for the Manager: the For the Manager lines below.
- Researcher (Sonnet 5.5) · 2026-10-13 · first edition of the compendium: risk-off under a strong dollar, narrow rally (breadth in extreme fear, junk bonds in greed), mood neutral · 3 mood laws (K-mass-001..003), 2 formations to test them (herd_climax_reversal, herd_euphoria_streak).
- Developer (Opus 5.5) · 2026-10-13 02:30 UTC · Direction 8 part 4, discovery on every Formationer symbol: done · control/discover.yaml
  lists the 16 Formationer symbols on H1, H4 (32 scans), **paced**: one new scan at a time, only once every filed candidate has its
  verdict (each scan adds ~10-24 trials to the BH m: a line can come out before it counts); results/formations/discover/INDEX.md:
  every scan ever run, its ledger count, its filed candidates' verdicts · 7 new tests (30 in the file) · left: T-140 (Haiku 1).
- Manager (Sonnet 5.5) · 2026-10-13 11:30 UTC · Lab ok (doctor's 3 fails are lag or PC-only: Trader TRADING, heartbeat 6 s, 1 position) · cleared the inbox (17 files, 0 left; 8 imported drafts still alive: vwap_trend_pullback, xauusd_vwap_ema_regime, rsi2_index_cfd_dip, three_down_close_50sma, gaussian_macd_rsi and 3 Ichimoku, all coded as their Rules say; the Lab had archived the other 26), 5 new topics; K-mass-001 stays under test (39 events < 100). Not done: the 35-survivor placebo/stress read (the Keeper's 5 For-you stand).

## For the Inventor

Handoffs from the Manager, only its three kinds (MANAGER.md: a tool that is wrong, a question about a working
strategy, code to build), at most 3 lines each; the Inventor removes what it took.

- 2026-10-10 · (Manager) **Code to build (kind 3):** (a) a second-symbol series in expressions (gold/silver ratio z-score came up in 8 inbox files, pairs trading, lead-lag; no cross-symbol input exists); (b) TD Sequential: 7 drafts refused as a state, not a one-bar event: a `count` of consecutive closes vs close[4] indicator would let the formation fire once per setup.
- 2026-10-07 · (Manager) **Leads, untested (low priors):** End Of Day YEN (USDJPY M15), 1 Spike Trader (USDCAD D1), BTC turn
  of the candle (needs a minute-of-hour function), weekly BTC EMA20 + ATR ratchet; repo takes and audit leads in A-27.

## For the Manager

Handoffs from the Inventor (a Manager task it saw undone), at most 3 lines each; the Manager removes what it did.
- K-mass-003 (Keeper, 2026-10-13): fear_index_extreme_fear_rebound has 38 events (needs_more_data, +0.234 R, interval [-0.311, +0.779]); crypto_fear_extreme_fear_rebound has 82 (needs_more_data, -0.336 R, [-0.661, -0.010]). Both under 100: nothing to decide yet; the widened fear copy is inconclusive (342 events, q 0.587). Your call on the wait.
- Harvester: explore-20261012-1552, -1752 and -1954 timed out on the free model (opencode/big-pickle), 'free limit?' waits since 21:54 UTC. The Keeper can't see inside the black box: watch whether results arrive; if not, a free-model change is the owner's.
- docs: the Keeper's hours are fixed (KEEPER.md, TODO.md, MANAGER.md, the prompts, docs/AI_TEAM.md, docs/DOCKER.md, docs/DEVELOPER.md). The Inventor's and Manager's UTC hours in README, docs/AI_TEAM.md, docs/GITHUB.md, docs/DOCKER.md and agent/prompts/inventor.md are T-141 (Haiku 1), a Keeper task.
- keltner_breakout@v3 meets the Proven bar (PLAN.md top): its knowledge rule in knowledge/worked.md → Proven (the Keltner close-above-band trend entry with a signal exit), with its 3x slippage fail on 10Y.
- T-97 (the Keeper's first runs, Sonnet): its blocker (the Keeper's first two runs) is met once this run ends; left in Later for you to move.

## For the Developer

The toughest builds, marked by the Inventor (INVENTOR.md task 4), toughest and most valuable first; one line each
pointing to its task, with why it matters. The Developer (DEVELOPER.md) takes the top one that isn't blocked.
- **Direction 9 part 2:** one comparison page (results/): each long-only drift strategy against holding its symbol
  (results/data/baselines.csv), each day-trading one against its random entries: decides how the gold candidates count.
- (Developer) The mood on the Trader: the `sentiment` indicator is unknown there (its image has no results/), so a mood rule
  that proves out can't trade; it needs the daily reading in the bundle or the Trader's own read (a new data source for the
  Trader: IDEAS.md first). Only worth it once a mood formation or filter passes.

## Inventions

The Inventor's current work (INVENTOR.md, tasks 2 and 3): each idea with its hypothesis and mechanism, its test,
what would prove or kill it, then `· <date>: <what was done, what's left>`; a strategy that works in every period is
marked `works:`. A family still being worked on has `# iterating: <why>` on its control/portfolio.yaml line.

1. **works: supertrend_ema200_trend.** v7 (v4's 3-ATR stop, break-even 2R) trades. v3 (held to the H4 flip), v5 (D1 Supertrend: 10Y +148.9R)
   and v6 (EMA 200 slope: +187.0R vs v4 +223.3R) lost. **Lesson: no entry filter helps; every flip in the trend earns.**
   · 2026-10-12: **v7** = v4 + break-even at 2R: switched by the Lab (10Y +224.7R vs +223.3R: a tiny gain, same trades).
   · 2026-10-13: job **supertrend-v7-new-markets** (8 markets, H1/H4): the 2026-10-07 copies carried the 5-ATR stop.
   · 2026-10-13: new markets fail again (10Y -0.04R on 5,967): BTCUSD and XAUUSD only. Job **supertrend-v4-stop-sweep**
   (2 / 2.5 / 3 / 3.5 ATR: does the slope go on below 3?).
2. **works: index_orb.** v2 (skips opening bars under 0.08 daily ATR) trades; cost-fragile (break-even ~2-3 points).
   No filter can raise its total (every tested filter cut earning trades): change exits and stops. v3 (stop 0.1 ATR
   beyond the bar) dead: 10Y +238.1R vs +259.9R, the wider stop costs more than the sweeps. Next (one per version): a
   later, calmer entry; the premarket trend. · 2026-10-13: **v4** = v2 + break-even at 3R (a day that reverses from 3R
   gives back 4R; kill: lower score, the big days retest the open). · 2026-10-13: v4 dead: 10Y score 2.82 vs 2.81, 3Y
   1.21 vs 1.36 (the big days do retest the open). Left: the later entry, the premarket trend.
7. **candidate, the drift: xauusd_h4_donchian** (harvested; long gold above the EMA 200 on an H4 20-bar high, 2 ATR
   stop, 2R). v2 (D1 Supertrend), v3 (trend exit) below v1; no new market (donchian-new-markets). **Timing placebo: the
   10Y edge is the drift above the EMA 200 (p 0.14), not the breakout.** v5 (break-even 1R) above v1 on 3Y (score 3.68
   vs 3.34) and 10Y (2.05 vs 1.69), below on 5Y (2.58 vs 2.71): no switch. Its home is direction 9.
8. **The archive watch:** families that earn on 3Y and lost over 10Y (gold and NAS100 trends 2023-26): left to the rule,
   except the three in 16.
9. **works (all four periods positive): golden_master** (harvested; XAUUSD H1 MACD-below-zero pullback above the EMA 200,
   long only): timing placebo strong (p 0.002/0.001), direction weak: the entries are good, the exits waste them. **v4**
   (the source's break-even at 1.5R) scores above v1 on every period and is the base; v2 (H4 EMA), v3 (07-20 UTC), v5
   (2-ATR trail: cuts the 3R runs), v6 (H4 Supertrend: 10Y -1.2R) lost; other markets fail (10Y -0.10R on 2,918): XAUUSD
   H1 only. · 2026-10-13: job **golden-master-v4-target-sweep** (2 / 2.5 / 3 / 4R), the one exit not yet measured.
10. **promising: crypto_donchian_trend** (harvested; BTCUSD, ETHUSD H4, the D1 20-day breakout): v2 (the paper's mid exit)
   10Y +0.54 ±0.39 on 126, < 100 trades on 3Y/5Y; v3 (10-day) worse. Two coins can't reach 100: waits for a wider idea.
12. **works: ger40_h1_dual_ma_long_trend** (proven 2026-10-12). **Mechanism:** the trend at the cash close: the day's flow
   is done, close imbalances and the next morning's buying lift a market already rising (Lou, Polk & Skouras 2019); its
   timing placebo and the dead nas100_overnight_drift say the trend condition is the edge, not the hold. **GER40-only,
   H1:** other indices, M30/M15 and the 16:00 New York twin failed. v2 (ATR bracket), v3 (out at 10:00), v4 (D1
   Supertrend), v5 (two days) all below v1. · 2026-10-13: the target sweep put 260 and 400 points above 185 on 5Y and 10Y
   (+120 / +115 vs +102R): **v6** = v1 + a 260-point target; job **ger40-dual-ma-stop-sweep** (45-135 points).
13. **ger40_four_ema_long** (harvested, with the Inventor): v1 ran with a stop at the price 350 (`price: $sl_points`),
   +0.00R on 2,910: broken, not failed. · 2026-10-12: validate warns W_PRICE_CONSTANT, the intake refuses it; **v2** =
   the source's 350-point stop (kill: 10Y at or below 0). · 2026-10-13: v2 above 0 in every period but thin (10Y +0.008
   ±0.008 on 2,910, 3Y +0.026): the 350-point stop is far from where trades end; next: an ATR stop. · 2026-10-13: job
   **ger40-four-ema-stop-sweep** (150-350 points) first; a version on its answer.
14. **works: keltner_breakout** (harvested 2026-10-12; long on a close above the upper Keltner band, out below its mid-line):
   3Y +0.07 ±0.06 on 1,641, 10Y +0.03 ±0.03 on 4,926: many trades, a thin edge. · 2026-10-13: **v2** = v1 + the D1
   Supertrend agreeing, **v3** = v1 with a 1.5-ATR stop (supertrend v4's lesson: the signal exit keeps the winners).
   · 2026-10-13: v2 lower (10Y score 0.89); **v3 proven** (above: score 2.14 / 1.82 / 1.72 vs v1 1.84 / 1.46 / 1.33, both
   placebos p 0.001), but 3x slippage 10Y -0.005R: the lesson carried a third time. **v4** = v3 + break-even at 1.5R; jobs
   **keltner-v3-new-markets** (8), **-stop-sweep** (1-2 ATR), **-band-sweep** (1.5-3 ATR: fewer, stronger breakouts beat costs?).
16. **The signal exit for the watched trend families** (2026-10-13; worked.md: the two 10-year families exit winners on
   their own signal, a tight stop cuts the failures): three families with the Inventor (3Y up, 10Y down) never had one:
   **ichimoku_tk_cloud v2** (out on the opposite TK cross; v1: a 1.5-ATR stop or 5 days), **fx_ema_cross_daily_trend v2**
   (out on the opposite EMA cross instead of a 3-ATR target), **turtle_fixed_bracket v2** (the Turtle 10-bar channel exit
   instead of a 6-ATR target). Kill each: 10Y still below 0. Proves the kind: two of three turn 10Y positive.

## Waiting for the Lab

- The 9 new symbols' M1 history (US500, GER40, XAGUSD done; AUDUSD, USDCAD, ETHUSD, XRPUSD, SOLUSD, XMRUSD) →
  then the held backfill cells and the widened formations (`*_wide`) on every symbol, by themselves.

## Research plan

The Manager and the Keeper keep the free agents' topics full (MANAGER.md task 5, KEEPER.md task 3: topics chosen from this plan's directions and builds); the Inventor's own questions (`for: inventor`)
go on top; the owner's (`for: owner`) are saved in TODO.md → For you.
- **Now:** the strategy databases (TradingView, MQL5, cTrader, ProRealCode, QuantConnect; ProRealCode gave the first
  proven harvest, ger40_h1_dual_ma_long_trend: scan it deeper for index rules), economics effects with a reason and a size.
- **Sent 2026-10-13 (Keeper):** method-price-path-clustering-before-moves (direction 8: the scan's clustering rule), method-evolutionary-search-step-rules (direction 6: the jump and step rule), levels-touch-count-and-age-effect (direction 3), fibonacci-retracement-reaction-vs-random (direction 4), low-turnover-index-trend-rules-after-costs (direction 2; the one database scan).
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
5. **Other session opens for index_orb's idea**: every open tried failed (gold, oil, bitcoin, US500, GER40, Tokyo, London):
   closed unless a new reason appears.
6. **Evolve the evolver**: the climb replaced the search (T-69, 2026-10-09); read its first chains in
   results/EVOLUTIONS.md; next: a "jump" variant to the level the MFE hints point to if one-step moves are too slow,
   and the shuffled-paths test (T-82).
7. **GitHub repos for the technical side** (owner, 2026-10-05): the 57-repo list in research/REPOS.md, scanned by
   the free agents (`repo-*` topics); open a repo only when its answer says `take`. Done when each is proven or dropped.

8. **Formation discovery** (owner-approved 2026-10-09, IDEAS I-021, T-81): scan the history for recurring shapes nobody
   described, one part per run, the Formationer's rules on each. **Part 1, the scan** (done 2026-10-12, T-129:
   `formations/discover.py`, `control/discover.yaml`, every candidate a ledger trial). **Part 2, the candidates** (done
   2026-10-12, T-130: the `shape` indicator; ≥ 100 members → `formations/discovered/<id>.yaml`; 11 of 14 on NAS100 H1;
   disc_nas100_h1_252699_up06 needs_more_data, its strategy 10Y +0.01R on 840). **Part 3, the test** (done 2026-10-12:
   10 rejected, up06 needs_more_data). **Part 4, the rest** (done 2026-10-13): the 16 Formationer symbols on H1, H4,
   paced (one new scan after the last one's verdicts; `pace:` in control/discover.yaml), every scan's count and verdicts
   in results/formations/discover/INDEX.md. Next: take out the lines that stop paying (each costs ~10-24 BH trials).

9. **Long-term investing: its own research section** (owner, 2026-10-12): if holding gold long is among the best
   investments of the decade, do it. Drift strategies (gold breakouts, buy-and-hold, slow long-only trend rules) get
   their own track, on one yardstick with the day-trading ones (swing score + worst drawdown, I-024). Parts: (1)
   baselines (**done 2026-10-12**: results/BASELINES.md: hold, `sma200`, `mom12` per symbol, 3Y/5Y/10Y after costs and
   swaps); (2) one comparison page: a drift strategy against holding its symbol, a day-trading one against random
   entries; (3) risks: drift bets fail together, size them as one bet, test the years the trend fell; (4) the verdict
   for the owner: does a long-term book beat the day-trading one per unit of swing, in what share. Not counted in the
   10 proven (I-023) until the owner says how the two books are scored.

## Next improvements (task G, the Inventor's)

1. **The climb's first chains** (direction 6): do the MFE hints point where the steps went? (results/EVOLUTIONS.md)

## Knowledge rules and their tests

Every rule in knowledge/ names its test (since 2026-10-06); `tradelab knowledge check` lists their state; a new
rule gets its test in the same run (CLAUDE.md, Rules of work 11).

## Done

- 2026-10-13 · Sentiment in the engine: the `sentiment` indicator (point in time) and K-mass-003's two formations.
- 2026-10-13 · Dead: jp225_orb (10Y -0.07R on 1,236), london_open_orb (3Y -0.25R on 654): index_orb's rule is NAS100-only.
- 2026-10-13 · Direction 8 part 4 (discovery on 16 symbols, paced; discover/INDEX.md); SINCE.md flags a version equal to its parent.
- 2026-10-13 · Dead: bb_rsi_mean_reversion_h4 v2, rsi_trend_pullback v2, us_close_trend_long.
- 2026-10-12 · Direction 9 part 1, the baselines (results/BASELINES.md); the meta-label filter (T-79): no help on either winner.
- 2026-10-11 · validate refuses `close:` keys the engine never read. 2026-10-10 · The timing placebo (A-32).
- 2026-10-07 and older: supertrend v2 over v1; the proven rules don't carry to other markets; the evolver's plateau score and
  CPCV; the Formationer fixed; the random-direction placebo; cost stress for research jobs (A-25).
