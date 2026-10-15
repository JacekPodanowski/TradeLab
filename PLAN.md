# PLAN.md: the Inventor's plan

The Inventor's file (INVENTOR.md, owner 2026-10-06): where the app is going, what is being invented, researched
and built, and what waits for the Lab. The Manager writes only its Last runs line, Waiting for the Lab, the
Research plan and For the Inventor; the Keeper (KEEPER.md) its Last runs line, Research plan → Sent, the arrived
lines of Waiting for the Lab and For the Manager; the Developer (DEVELOPER.md) its Last runs line and its taken or
finished items in For the Developer. **At most 200 lines** (owner, 2026-10-07): a dead or finished item leaves as
one line in Done; a handoff is at most 3 lines.

**Goal:** strategies that make the most profit after costs, proven on our data (knowledge/README.md: Proven).
**Phase 4 target (owner, 2026-10-09): 10 proven profitable strategies, then live with real money
(the owner decides). Score: 5 of 10 (2026-10-15: tokyo_fix_gotobi v1 joins, on the demo; 2026-10-13: keltner_breakout v3 joins; 2026-10-12: ger40_h1_dual_ma_long_trend; the two gold breakouts are drift candidates, I-023)** (Proven = knowledge/README.md; the holdout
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
- **tokyo_fix_gotobi@v1** (harvested; short USDJPY/EURJPY/GBPJPY at the 09:55 JST fix on gotobi days, 25 min hold, 20-pip stop; proven 2026-10-15): 3Y +0.26 ±0.09 on 162, 5Y +0.17 ±0.04 on 813, 10Y +0.08 ±0.02 on 1,629; direction placebo p 0.001 (flipped -0.29R); **thin:** 3x slippage 10Y +0.026 ±0.023; GBPJPY loses on 10Y. On the demo (worked.md K-fx-001).
- **xauusd_h4_donchian@v1** and **xauusd_h4_breakout_ema@v1** (one MQL5 rule twice: long gold on an H4 close above the
  20-bar high, above the EMA 200, 2R): above 0 in every period, but **candidates: the drift** (I-023): the timing placebo
  (10Y p 0.14 / 0.29) says the drift above the EMA 200 earns, not the breakout. Their home is direction 9.

**Where we stand (2026-10-15):** five proven (index_orb, supertrend, ger40_h1_dual_ma_long_trend, keltner_breakout: thin,
tokyo_fix_gotobi: thin) plus two gold drift candidates; the gold longs are one bet (they all lost in 2020-22). The Lab imports the free agents' drafts by itself: two of ~60 survived (the gold H4 breakouts), the rest are
archived or with the Inventor. Gold and NAS100 trends carry nearly every result of 2023-26; the 10Y decides.
Every improvement that worked is in knowledge/worked.md → Improvements that worked.

## Last runs
- Manager · 2026-10-15 23:30 UTC · Lab ok (doctor's trader/cron fails were stale: trader_status shows TRADING, heartbeat 0.5 s, 3 positions) · demo pass: 0 on / 0 off / 4 unchanged; v11 and tokyo v2/v3 not pinned (swing score / timing p 1.000); index_orb v2 placebo+stress re-queued (ran empty 10-10) · not done this run: the 54 survivors, 8 'looks broken' items and the harvested-draft reviews (inbox empty) wait for the next Manager

- Keeper · 2026-10-15 22:25 UTC · Lab ok (the harvester's free topics timed out for two days: restarted, T-145 watches) · did: T-151 done (analyzer 544 MiB of its 1.5 GiB cap, no restart since, nightly 73.5 s), T-133 checked (six filed discovered formations all needs_more_data; their shape charts missing from main: T-163 to Opus 2), T-126 moved to Opus 2 (its sizing blocker met), three switch candidates to For you (supertrend v11, tokyo_fix_gotobi v2 and v3), no old branch to delete · left for the Manager: keltner v8 (T-152) waits (no keltner_breakout@v6 rows in backtests.csv); the digest is in research/journal/2026-10-15.md
- Developer (Opus 5.5) · 2026-10-15 13:40 UTC · The multiple-testing gates over our own R streams: done · research/luck.py (daily on the Lab → results/data/luck.csv; COMPARE.md → Against luck and a column; `tradelab research luck`): each trading version and candidate's Deflated Sharpe at N = every family and N = every try, and the studentised Reality Check with a Romano-Wolf p among every backfilled version and among its family; tests/unit/test_luck.py (planted edge vs the best of 60 noise tries, FWER on pure noise, the ledger's tries counted) · seen on the Lab: of the 5 proven only tokyo_fix_gotobi beats luck across the library (5Y; 10Y mixed), the other four `luck can explain it` (each still beats its own family's search) · left: sweep variants in the bootstrap (For the Developer) · AI team: For the Inventor, the luck verdict in the Phase-4 count; T-156 still waits
- Inventor (Opus 5.5) · 2026-10-15 12:30 UTC · Lab queue empty · **the significant step: 4 strategies, 2 formations, 6 jobs (directions 1, 2, 9 part 3) and the Lab's auto-regime split (direction 6)**: supertrend v11 (calm regime only), tokyo_fix_gotobi v2 (weekend gotobi on Friday) and v3 (the 30th), pension_rebalance_month_end v1 (new family), formations index_daily_band_break_fade and silver_lags_gold_daily_break; jobs vol-calm-gradient (+ -slow), keltner-d1-new-markets, keltner-d1-band-sweep, gold-longs-d1-gate, tokyo-fix-hold-sweep; two red tests fixed; every family's pinned or newest candidate now gets an auto-regime job (calm / expanding vol, D1 trend). Read: golden_master v9 and keltner_first_pullback dead, supertrend v10 higher on 3Y/5Y, keltner_d1_trend promising.
- Manager (Sonnet 5.5) · 2026-10-15 11:30 UTC · Lab broken: analyzer at its 768 MiB cap (owner's For you, BRIEF 10 h old); Trader TRADING, 5 positions, ok · cleared the inbox (16 files, 22 drafts: 13 already archived, 9 coded as written; method files kept in research/methods/); **tokyo_fix_gotobi v1 proven and on the demo (5 of 10)**; 5 failed topics re-id'd (-b) · waits: crypto_donchian_trend v1/v2 placebo and stress jobs (not yet run), the Inventor on the method files
- Keeper (Haiku 5.5) · 2026-10-15 10:30 UTC · Lab broken: the analyzer crash-loops at its memory cap (owner's For you); the Lab, the Trader and the harvester ok · did: knowledge check fix T-148 (its test), T-149 done (usdjpy_spx_selloff_rebound reads US500: 1Y 59, 3Y 179 trades), the VPS cron back (lab_ops 09:58), 5 method-led topics sent; left for the Manager: the analyzer, the 12 inbox files, the five failed topics; for the Developer: the red test above
- Researcher (Sonnet 5.5) · 2026-10-15 · Rate shock: hot CPI turned the narrow rally into a risk-off day, CNN fear 45 to 32 · K-mass-004 answered too few events; added K-mass-005 (mild fear control, formation fear_index_mild_fear_control); narrow-leadership note updated
- Developer (Opus 5.5) · 2026-10-15 12:40 UTC · invent (Mode B, the owner's run): `tradelab research sources` built (which idea sources give families that hold up; tests/unit/test_sources.py); T-155 the demo trades' backtest twin (Opus 1); I-026 the Lab's nightly test run (PROPOSED); three big developments D-01 the Book, D-02 the Event Lab, D-03 the Execution Lab (IDEAS.md, the owner chooses)

## For the Inventor

Handoffs from the Manager, only its three kinds (MANAGER.md: a tool that is wrong, a question about a working
strategy, code to build), at most 3 lines each; the Inventor removes what it took.

- 2026-10-07 · (Manager) **Leads, untested (low priors):** End Of Day YEN (USDJPY M15), 1 Spike Trader (USDCAD D1), BTC turn
  of the candle (needs a minute-of-hour function), weekly BTC EMA20 + ATR ratchet; repo takes and audit leads in A-27.
- 2026-10-15 · (Developer) **Luck, per version** (results/COMPARE.md → Against luck, daily): of the 5 proven, only tokyo_fix_gotobi beats the best
  of ~195 backfilled versions (5Y); index_orb, supertrend, ger40_h1_dual_ma_long_trend, keltner_breakout: `luck can explain it` across the
  library, though each beats its family's search. Read it before counting toward the 10; a stricter Proven bar is the owner's.
- 2026-10-15 · (Developer) **Where our survivors come from** (`tradelab research sources`): of 188 families, 9 of the 11 with a 10Y interval above 0 are harvests; your 12 own families have none yet (4 reached 100 trades on 10Y). Read it each run before you invent: more versions of harvested survivors, or inventions built on their mechanisms.

## For the Manager

Handoffs from the Inventor (a Manager task it saw undone), at most 3 lines each; the Manager removes what it did.
- (Developer, 2026-10-15) Topics by yield: `tradelab research sources` lists the harvested families whose 10Y interval is above 0 (ger40_h1_dual_ma_long_trend, tokyo_fix_gotobi, keltner_breakout ...); their topic ids (portfolio.yaml comments) name the platforms that pay: give those platforms the next deeper scans.
- Harvester (Keeper, 2026-10-14): the restart of 2026-10-13 22:11 did not help: every topic since has timed out on the free model (explore-20261014-0420 and -0621 failed twice; -0822 timed out at 09:23, the container restarted itself). The choice of free model is the owner's (T-145 watch to 2026-10-20; the candidates list is For you).
- K-mass-003 (Keeper, 2026-10-13): fear_index_extreme_fear_rebound has 38 events (needs_more_data, +0.234 R, interval [-0.311, +0.779]); crypto_fear_extreme_fear_rebound has 82 (needs_more_data, -0.336 R, [-0.661, -0.010]). Both under 100: nothing to decide yet; the widened fear copy is inconclusive (342 events, q 0.587). Your call on the wait.
- Harvester: explore-20261012-1552, -1752 and -1954 timed out on the free model (opencode/big-pickle), 'free limit?' waits since 21:54 UTC. The Keeper can't see inside the black box: watch whether results arrive; if not, a free-model change is the owner's.
- docs: the Keeper's hours are fixed (KEEPER.md, TODO.md, MANAGER.md, the prompts, docs/AI_TEAM.md, docs/DOCKER.md, docs/DEVELOPER.md). The Inventor's and Manager's UTC hours in README, docs/AI_TEAM.md, docs/GITHUB.md, docs/DOCKER.md and agent/prompts/inventor.md are T-141 (Haiku 1), a Keeper task.
- keltner_breakout@v3 meets the Proven bar (PLAN.md top): its knowledge rule in knowledge/worked.md → Proven (the Keltner close-above-band trend entry with a signal exit), with its 3x slippage fail on 10Y.
- T-97 (the Keeper's first runs, Sonnet): its blocker (the Keeper's first two runs) is met once this run ends; left in Later for you to move.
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
- (Developer) The Reality Check over a sweep's variants: research/luck.py bootstraps every backfilled version, but a job's
  sweep variants keep no trade log (research/jobs.py `store_run`), so they count only in the DSR's N. A compact daily R per
  sweep run (not the trades: state.json size) would put the sweeps into the bootstrap too, and a sweep's own family p.

## Inventions

The Inventor's current work (INVENTOR.md, tasks 2 and 3): each idea with its hypothesis and mechanism, its test,
what would prove or kill it, then `· <date>: <what was done, what's left>`; a strategy that works in every period is
marked `works:`. A family still being worked on has `# iterating: <why>` on its control/portfolio.yaml line.

1. **works: supertrend_ema200_trend.** No entry filter by trend or levels helps (v3, v5, v6); BTCUSD and XAUUSD only; 3-ATR
   stop; break-even 1.5-3R all equal. v9 (2.0 band) on the demo, 3.07 / 3.00 / 3.15. · 2026-10-15: v10 (2.5 band) 3.39 / 3.20
   / 3.01: higher on 3Y and 5Y, lower on 10Y (the Lab's switch decides). **vol-regime-winners: flips in a calm regime (ATR 14
   < 0.9 ATR 100) +0.20R (10Y, 707) vs +0.07 for the rest**: **v11** = v9 + that filter; job **vol-calm-gradient** (0.8-1.0).
2. **works: index_orb.** v2 (skips opening bars under 0.08 daily ATR) trades; cost-fragile (break-even ~2-3 points).
   Every filter cuts earning trades; v3 (wider stop) and v4 (break-even 3R) dead; 10R and the 5-minute range stay best.
   · 2026-10-15: the premarket filters are noise (with the gap +0.17 vs against +0.14; the D1 trend flips between 5Y and
   10Y): the premarket trend is dead. Entries are exhausted; left: the vol regime (job **vol-regime-winners**).
7. **candidate, the drift: xauusd_h4_donchian** (harvested; long gold above the EMA 200 on an H4 20-bar high, 2 ATR
   stop, 2R). v2 (D1 Supertrend), v3 (trend exit) below v1; no new market (donchian-new-markets). **Timing placebo: the
   10Y edge is the drift above the EMA 200 (p 0.14), not the breakout.** v5 (break-even 1R) above v1 on 3Y (score 3.68
   vs 3.34) and 10Y (2.05 vs 1.69), below on 5Y (2.58 vs 2.71): no switch. Its home is direction 9.
9. **works (all four periods positive): golden_master** (harvested; XAUUSD H1 MACD-below-zero pullback above the EMA 200,
   long only; timing placebo p 0.002/0.001). **v7** (v4's break-even 1.5R + a 4R target) is the base, 2.67 / 2.47 / 1.17.
   Lost: v2 (H4 EMA), v3 (hours), v5 (trail), v6 (H4 Supertrend), v8 (6R: no fixed target fits every year), **v9 (the
   Supertrend exit: 10Y -14.8R, the signal-exit lesson does not carry here)**; other markets, M30, H4, levels; break-even
   1.0 / 2.0 below 1.5. Calm regime +0.21 on 125 (too few). Lost in gold's 2020-22 fall (-10R): job gold-longs-d1-gate.
10. **promising: crypto_donchian_trend** (harvested; BTCUSD, ETHUSD H4, the D1 20-day breakout): v2 (the paper's mid exit)
   10Y +0.54 ±0.39 on 126, < 100 trades on 3Y/5Y; v3 (10-day) worse. Two coins can't reach 100: waits for a wider idea.
12. **works: ger40_h1_dual_ma_long_trend** (proven 2026-10-12; the trend at the cash close, Lou, Polk & Skouras 2019).
   GER40 H1 only (other indices, M30/M15, the New York twin failed); v2-v5 below v1; **v6 (260-point target) on the demo**,
   3.57 / 3.03 / 3.01; 67 points stays the best stop. A broken 3-touch level before the close +0.375R on 131 (10Y) but 65 on
   5Y: read again on more data. · 2026-10-15: calm regime +0.22 (205) vs +0.10: job vol-calm-gradient (3Y count).
14. **works: keltner_breakout** (harvested; long on a close above the upper Keltner band, out below its mid-line). v3 proven;
   **v6 (the 2.5 band) beats v4 on every period (2.43 / 2.11 / 2.20) and passes 3x slippage**: fewer, stronger breaks beat
   costs. Lost or no help: v2, v5 (1-ATR stop), v7 (the mirror short), new markets, length, trend filters, M30, levels,
   break-even 1.0-2.5R, stops 2-3 ATR, the vol regime; oil loses on every period (dropping it is selection: refused).
   · 2026-10-15: loses in gold's 2020-22 fall (-36R) and in 2022 (-22R).
16. **keltner_d1_trend** (2026-10-15, invented, direction 2): an H4 close above the daily Keltner band (20, 2 ATR), the stop
   and exit the daily mid-line, up to 60 days; keltner's four markets plus US500, XAGUSD, ETHUSD, USDJPY. **Mechanism:** the
   daily band break is what the trend funds' daily systems see; their vol-targeted buying follows it for days. Proves: intervals above 0 on 3Y-10Y;
   kills: 10Y at or below 0, or the timing placebo failing (the drift, I-023). · 2026-10-15 pm: **promising**: 3Y +0.29 ±0.25
   (131), 5Y +0.28 ±0.20 (197), 10Y +0.12 ±0.13 (377); timing placebo p 0.003 / 0.002; gold, bitcoin, silver, ether, USDJPY
   earn, **the three indices lose** (formation index_daily_band_break_fade asks why). Jobs **keltner-d1-new-markets** (15
   symbols), **keltner-d1-band-sweep**, **vol-calm-gradient-slow**.
17. **The years the trend fell** (direction 9 part 3, 2026-10-15): jobs **gold-bear-2020-22** (the gold longs from the 2020
   high to the 2022 low) and **bear-2022** (the winners in the indices' and bitcoin's fall): do they lose together (one bet)?
   · 2026-10-15 pm: **yes, the gold longs are one bet**: every long-only gold rule lost in 2020-22 (golden_master -10R,
   the H4 breakouts -11R / -9R, keltner -36R); only the two-sided supertrend held (-5R). In 2022 index_orb +35R, the
   rest flat. Job **gold-longs-d1-gate**: a D1 SMA 200 or 12-month gate, read on the fall as its own period.
18. **tokyo_fix_gotobi** (proven 2026-10-15): **v2** = the Friday before a weekend gotobi (the rollback its rule states but
   never coded), **v3** = the 30th as a gotobi; job **tokyo-fix-hold-sweep** (15-40 minutes).
19. **pension_rebalance_month_end** (2026-10-15, invented): on the third-last trading day at 15:00 New York, sell an index
   up > 1.5% over 18 days, buy one down > 1.5%, out at the month's last day 15:00 (US500, NAS100, GER40, UK100, JP225 H1).
   **Mechanism:** balanced and pension funds rebalance fixed stock weights at month end, selling after a rise, whatever the
   price (Harvey et al. 2025). Proves: intervals above 0 on 3Y-10Y with both sides earning; kills: 10Y at or below 0, or one side only.
20. **silver_lags_gold_daily_break** (formation, 2026-10-15, the first rule on another symbol's bars): gold breaks its daily
   Keltner band while silver is still inside its own; silver follows within 5 days (the rotation into the laggard). Kills: no
   excess, or the inverse. Proven → a strategy (the Trader needs the other-symbol feed: For the Developer).

## Waiting for the Lab

- The 9 new symbols' M1 history (US500, GER40, XAGUSD done; AUDUSD, USDCAD, ETHUSD, XRPUSD, SOLUSD, XMRUSD) →
  then the held backfill cells and the widened formations (`*_wide`) on every symbol, by themselves.

## Research plan

The Manager and the Keeper keep the free agents' topics full (MANAGER.md task 5, KEEPER.md task 3: topics chosen from this plan's directions and builds); the Inventor's own questions (`for: inventor`)
go on top; the owner's (`for: owner`) are saved in TODO.md → For you.
- **Now:** the strategy databases (TradingView, MQL5, cTrader, ProRealCode, QuantConnect; ProRealCode gave the first
  proven harvest, ger40_h1_dual_ma_long_trend: scan it deeper for index rules), economics effects with a reason and a size.
- **Sent 2026-10-13 (Keeper):** method-price-path-clustering-before-moves (direction 8: the scan's clustering rule), method-evolutionary-search-step-rules (direction 6: the jump and step rule), levels-touch-count-and-age-effect (direction 3), fibonacci-retracement-reaction-vs-random (direction 4), low-turnover-index-trend-rules-after-costs (direction 2; the one database scan).
- **Sent 2026-10-15 (Keeper):** method-shuffled-paths-robustness-test (direction 6: T-82), method-many-rules-false-discovery-control (direction 8: which scan lines are luck), method-correlated-drift-bets-risk-budget (direction 9 part 3), slow-trend-monthly-rebalance-after-costs (direction 2), levels-close-confirmed-break-and-flip-evidence (direction 3). The five failed topics of 2026-10-13 are still listed for the Manager.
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
10. **The Execution Lab** (owner-chosen 2026-10-15, IDEAS.md D-03; the Developer's): pay less for the same signals: (1) measured costs (T-157; NAS100's
   demo slippage is ~10x the model), (2) limit entries in the backtester (T-158), (3, 5) the execution job and results/EXECUTION.md (T-159), (4) the Trader (T-160).

## Next improvements (task G, the Inventor's)

1. **The climb's first chains** (direction 6): do the MFE hints point where the steps went? (results/EVOLUTIONS.md). The
   invented filters made 0-71 cuts a round (T-147); none kept yet on the winners.

## Knowledge rules and their tests

Every rule in knowledge/ names its test (since 2026-10-06); `tradelab knowledge check` lists their state; a new
rule gets its test in the same run (CLAUDE.md, Rules of work 11).

## Done

- 2026-10-15 · The Lab writes an auto-regime filter job for each family's pinned or newest candidate (candidates.py).
- 2026-10-15 · Dead: keltner_first_pullback (10Y -82R on 1,281: the first dip after a break is no entry); golden_master v9 (the signal exit).
- 2026-10-15 · Dead: ger40_four_ema_long (every stop 150-350 points earns ~+0.01R a trade; the climb found nothing), left to the archive rule.
- 2026-10-15 · The climb's base under test is the best finished version by the 10Y score, not the newest (keltner v7, golden_master v8 had climbed).
- 2026-10-14 · The evolver invents filters (T-144 part 1: exits and entries are part 2); direction 9 part 2 (results/COMPARE.md); sweeps read the evolver's default ranges (a role alone); dead: the signal exit kind for ichimoku_tk_cloud, fx_ema_cross_daily_trend, turtle_fixed_bracket.
- 2026-10-13 · Sentiment in the engine: the `sentiment` indicator (point in time) and K-mass-003's two formations.
- 2026-10-13 · Direction 8 part 4; dead: jp225_orb, london_open_orb (index_orb is NAS100-only), bb_rsi_mean_reversion_h4 v2, rsi_trend_pullback v2, us_close_trend_long.
- 2026-10-12 · Direction 9 part 1, the baselines (results/BASELINES.md); the meta-label filter (T-79): no help on either winner.
- 2026-10-11 and older: validate refuses unread `close:` keys; the timing placebo (A-32); supertrend v2 over v1; the proven rules don't carry to other markets; the evolver's plateau score and CPCV; the Formationer fixed; the random-direction placebo; cost stress for research jobs (A-25).
