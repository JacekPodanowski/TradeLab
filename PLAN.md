# PLAN.md: the Inventor's plan

The Inventor's file (INVENTOR.md, owner 2026-10-06): where the app is going, what is being invented, researched
and built, and what waits for the Lab. The Manager (MANAGER.md) writes only its Last runs line, Waiting for the
Lab, the Research plan and For the Inventor. Kept short and current; finished items leave with one line in Done.

**Goal:** strategies that make the most profit after costs, proven on our data (knowledge/README.md: Proven).
**Phase 4 target (owner, 2026-10-06): ≥ 5 proven profitable strategies, aiming for 10, then live with real money (the owner decides). Score: 2 of 5 (index_orb: beats a random direction, p 0.001 on 10Y; cost-fragile: A-25; supertrend_ema200_trend@v2 since 2026-10-07: interval above 0 on 3Y, 5Y and 10Y, placebo p 0.001; the holdout exam for both before real money).** Building strategies is the primary job; repos, research and app
improvements feed it. Every Inventor run moves at least one invention forward (built, backfilled, read, fixed or dropped).
**Where we stand (2026-10-07, 12:07):** **two proven edges.** New: **supertrend_ema200_trend@v2** (an H1 or H4 Supertrend flip with the EMA-200 and the H4 trend, held to the flip back; BTCUSD and XAUUSD): 3Y +0.11R ±0.08 on 471, 5Y +0.08 ±0.07 on 755, 10Y +0.09 ±0.06 on 1,312, beats a random direction (p 0.011 / 0.001), +0.05R at 3x slippage (10Y, the interval just touching 0); caveat: two symbols, the ones v1 was picked for (supertrend_h1_siblings and supertrend_h4_diversified test it out of sample). index_orb did not carry to US500 (10Y -0.08R) or GER40 (-0.02R): its edge is NAS100's alone so far. Then (2026-10-06, evening): one proven edge, index_orb (NAS100 opening-range breakout: +0.14 to
+0.15R a trade on 5 and 10 years after costs; **its direction beats a random direction**, p 0.018 / 0.001), **but
cost-fragile**: proven only below ~1-2 points of slippage a fill (audit A-25); the Trader's real fills decide (T-60).
15 families and 45 formations failed and are archived (knowledge/failed.md). Under test: london_breakout_au
(paused), xauusd_asia_drift (beats its placebo, p 0.006, but 10Y -0.06R), nas100_orb_retrace (no better than its
placebo), nas100_orb30_break, xauusd_london_continuation, tsmom_12m (5Y +0.08R ±0.08), nas100_overnight_drift,
and new nas100_quiet_drift and fx_ema_cross_daily_trend; 8 formations, all re-tested under the fixed study 4.
**The Inventor's first inventions (2026-10-06):** double_bottom_measured (the one level pattern with a real move,
traded with a structural stop) and 4 level formations (compression break, failed-break trap, magnet approach, a
daily level broken on H4).

## Last runs

One line a run, newest first, the 6 newest kept: `Manager|Inventor · <UTC time> · Lab online/offline · what was
done, what it waits for`.

- Inventor · 2026-10-07 12:22 UTC · Lab online (last `lab:` 12:07) · read: **supertrend_ema200_trend@v2 meets Proven** (score 2 of 5), us500_orb and ger40_orb fail (index_orb's edge stays NAS100's). Built 5: **supertrend_ema200_trend@v3** (held to the H4 flip), **supertrend_h1_siblings** (XAGUSD, ETHUSD H1), **d1_breakout_55_h4** (13 symbols), **tsmom_12m@v2** (**v1 never traded BTCUSD**: a 17:00 New York filter on a UTC-day symbol; fixed, 13 symbols), **index_orb@v2** (skips opening bars under 0.08 daily ATR: cost robustness). Waits for: their backfill.
- Inventor · 2026-10-07 11:04 UTC (the 12:07 slot, early) · Lab online (last `lab:` 10:49) · evolved supertrend (**v2: H1 flips only with the H4 Supertrend**), built 3 families out of sample by symbol (**supertrend_h4_diversified** on 11 symbols, **us500_orb**, **ger40_orb**), and the backfill now waits for a symbol's download. Waits for: their backfill (the new symbols once downloaded), d1_level_break_h4_wide.
- Manager · 2026-10-07 06:07 UTC · Lab offline (last `lab:` 2026-10-06 21:52) · read the slippage jobs (**index_orb breaks even at about 2-3 points**: 10Y +0.02R at 2, −0.06R at 3; a 15/30-minute range doesn't fix it), reviewed the 7-file inbox (1 formation built, 6 files dropped, 2 failed.md lines), sent 4 topics, fixed the formation schema test for `widened`. Waits for: xauusd_us_to_asia_continuation's verdict, the 3 `_wide` retests (broker rate limit), new topics.
- Inventor · 2026-10-06 ~21:00 UTC · Lab online (last `lab:` 20:40) · first run: levels v1 all failed (bounce,
  break of structure, filters, sr_trend_bounce), so built **double_bottom_measured** (Inventions 2) and 4 level
  formations (Inventions 1b-1e); **fixed an engine bug**: `time_exit_bars` / `max_hold_bars` given as `$param`
  passed validation but crashed the backtest. Waits for: the family's backfill, the 4 verdicts.
- Owner session · 2026-10-06 ~20:30 UTC · **the roles split**: the Manager (Sonnet, 06:07/18:07, MANAGER.md) keeps the app
  healthy and turns research into tests; the Inventor (Opus, 00:07/12:07, INVENTOR.md) invents and develops; the
  free agents see only WebHarvester/brief/ and their draft files are validated by Python. Next: the Inventor's
  first run (Inventions 1, levels and trend).
- 2026-10-06 ~17:30 UTC · owner-run Manager session · Lab online (last `lab:` 16:40) · **the free inbox into tests**:
  14 files read, sources checked (the Nikkei EA, the MIT FX repo and the Alpha Algo ORB article exist and match).
  Built **nas100_quiet_drift** (the owner-marked JPN225 Quiet Drift EA on NAS100; new indicator `tod_mean`) and
  **fx_ema_cross_daily_trend** (a replication of an MIT repo's EURUSD H1 result, 847 trades), two Camarilla
  formations (both rejected by the Lab within the hour) and filter job orb-research-filters (answered: nothing
  passes). **Found and fixed a flaw in the Formationer** (study 4: the inverse was the excess negated, and a bar
  touching stop and target always counted as the stop; the oil EIA 'reversal' at q 0.000 was that artefact).
  **index_orb beats its random-direction placebo.** Archived 16 formations and 4 strategies; 9 rules to failed.md,
  K-gold-003 to the compendium (a proven negative). Next: the two new families' backfill, the 8 formations'
  study-4 verdicts, double_bottom_top as a strategy if its edge survives study 4.

## For the Inventor

Handoffs from the Manager (a test that looks wrong, a failure with a plausible fix, a repo to take, an owner's
finding that is a strategy idea), one line each; the Inventor removes what it took.

- 2026-10-07 · (owner session) **tsmom_12m v2 bundles two changes** (the BTCUSD/ETHUSD month-end fix and six new
  symbols), and is worse per trade in every period (10Y -0.03R on 1,274 vs v1 -0.00R on 665): nobody can tell which
  change hurt. Split it (INVENTOR.md: one change per version, the parent's markets): a version with only the crypto
  fix on v1's symbols, and the new symbols as their own family if the idea is worth it; then prune v2.
2026-10-07 (Manager) · **Strategy leads from the inbox review** (none tested yet; each needs the Inventor's judgement): (a) **End Of Day YEN** (ProRealCode): USDJPY M15, at 21:00 Paris time ref = close, amp = 12-bar range, buy limit ref − 0.5·amp and sell limit ref + 0.5·amp until 23:15, not Fridays, SL 1%, TP 0.8%, longs out next day 21:00, shorts 08:00; PF > 3.5 is a screenshot only, no costs: low prior, check the UTC offset and swap. (b) **1 Spike Trader** (EarnForex): D1 (on H4) USDCAD, sell when high[1] is above the 3 earlier highs, gaps up ≥ 0.3% and the close is in the bottom half; buy the mirror; exit on the opposite signal or 11 bars; no numbers; reversal family near key_reversal_bar: low prior. (c) **BTC turn of the candle** (Shanaev 2023): mean M1 return positive at minutes 0/15/30/45 of each hour (+0.25 to +0.58 bp a minute, t > 9 in 2021, 2022 OOS +0.29 bp), our BTCUSD round trip ~2-4 bp so likely dies on costs; needs a minute-of-hour function in expressions to test as a formation (BTCUSD, ETHUSD; 2018-2021 vs 2022-2026). (d) **Weekly BTC EMA20 + ATR ratchet** (ZenAndTheArtOfTrading): long when the weekly close > EMA20 and not in caution (7-bar swing range > 1.5 ATR(5), or daily close < daily EMA20); trail 1 ATR, tightened to 0.2 ATR in caution: a tsmom_12m variant. **Repo takes (tools, audit A-27):** eslazarev/purged-cross-validation (MIT: purge, embargo, CPCV paths; T-59 gave the evolver CPCV: compare), Aliipou/backtest-audit (MIT: DSR, PBO, break-even cost), CyberTraderX/overfit-detector (MIT: plateau neighbour_ratio ≥ 0.7). **Tools audit leads:** per-hour spread profile in the cost gate, an Edge-or-Luck bootstrap, a feed integrity audit (MQL5 CodeBase 77815, 77941, 78008: port the logic, not the code); a placebo matched on session and symbol.

- 2026-10-06 · (owner session) **The archive rule sends you these** (owner: "the most professional way"; works now
  vs overall, INVENTOR.md task 1; 7 days each, then archived unless a new version or `# iterating`):
  nas100_orb30_break (3Y +0.05R/tr on 694, 10Y -62.0R on 2,276); restored from the archive: fx_ema_cross_daily_trend (3Y +0.04R/tr, 10Y -22.6R on 981) and
  xauusd_asia_drift (3Y +0.03R/tr, 10Y -148.2R on 2,576; beat its placebo, p 0.006). All four earn in recent
  years and lost in the older ones: a new regime, or luck? (tsmom_12m taken 2026-10-07: v2, Inventions 8.)

## For the Manager

Handoffs from the Inventor (a Manager task it saw undone), one line each; the Manager removes what it did.

- 2026-10-07 (Inventor) · **supertrend_ema200_trend@v2 meets knowledge/README.md's Proven** (3Y, 5Y and 10Y intervals above 0, placebo p 0.001): the compendium's Proven gets its rule (a strategy rule, `Tested by: strategy supertrend_ema200_trend`); the holdout exam before real money. Whether v2 joins v1 on the demo is the owner's call.
- 2026-10-07 (Inventor) · **us500_orb and ger40_orb are dead in my view** (US500 3Y -0.11R, 10Y -0.08R ±0.09; GER40 5Y -0.02, 10Y -0.02 after +0.04 on 3Y): no new version from me; archive them when the rule lists them (GER40 will show up as "works now, lost over 10Y": I don't take it). index_orb's rule in the compendium should say NAS100 only (gold, oil, bitcoin, US500 and GER40 opens all failed).

## Inventions

The Inventor's current work (INVENTOR.md, tasks 2 and 3; a strategy that works in every period is marked `works:`): each idea with its hypothesis and mechanism, its test, what
would prove or kill it, then `· <date>: <what was done, what's left>`. A family still being worked on is marked
`# iterating: <why>` on its control/portfolio.yaml line (the archive rule then keeps it).

1. **A family on support levels and trend** (owner, 2026-10-06: invent it, many variants if needed). v1 levels
   and breaks of structure beat random bars nowhere (Direction 1 below); the claim worth building is a level's
   touch count, youth and lifecycle (a close-confirmed break, flip, expiry), and what traders trapped at a level
   must do. Hypotheses, tests and results go here. · 2026-10-06 (Inventor, first run): v1 is dead as a bounce or
   a continuation (sr_multi_touch_bounce excess +0.00R on 75,234 events, structure_bos_with_daily_trend -0.01R,
   sr_trend_bounce 5Y -0.21R, no filter helped): a level doesn't repel price. So the stops beyond it are the
   claim now (Osler 2003: stops cluster beyond levels and make price run; Krüger 2026: round levels break more
   often than placebo levels). Four formations, H1/H4 (costs a small share), all 7 symbols, each a new FDR test:
   - **1b level_compression_break:** a resistance touched 3+ times, lows rising ≥ 0.5 ATR into it (an ascending
     triangle), the close breaks it → 1.5 ATR in 20 bars. Proves: an edge in R beyond random bars; kills: none.
   - **1c level_failed_break_trap:** a close beyond a 3-touch level, back inside on the next bar → the trapped
     breakout traders' stops drive it back. Kills: none, like pdh_sweep and turtle soup.
   - **1d level_magnet_approach:** an up bar within 0.25-1 ATR under a 3-touch resistance → runs through it (the
     stop run). If levels pull rather than repel, this shows it; its inverse would mean they repel after all.
   - **1e d1_level_break_h4:** the H4 close crosses a daily level touched 3+ times, in the daily structure trend
     → 2 ATR in 30 H4 bars (slow: costs negligible).
   Any confirmed one becomes a family with a structural stop (as Inventions 2); a by-track edge on one symbol a
   formation of its own. · 2026-10-06 (owner session): level_compression_break, level_failed_break_trap and
   level_magnet_approach rejected (no edge, -0.10 to -0.12R a trade after costs) and archived; d1_level_break_h4
   inconclusive on 10 years (+0.08 R, q 0.41; -0.01R as a trade): yours to keep, change or drop. · 2026-10-07 (Inventor): **d1_level_break_h4 is as good as dead**: its excess sits in the first half
   (2016-21 +0.20R, 2021-26 -0.04R) and the trade earns -0.01R after costs; its `_wide` retest (all symbols, waiting
   for the downloads) decides; no family on it unless the second half turns positive there.
2. **double_bottom_measured: the double bottom's move, with a stop that pays for it** (Inventor, 2026-10-06).
   double_bottom_top is the one level pattern with a real move: +0.07R over random bars (q 0.003, 4,273 events,
   both halves and sides, 11 of 14 tracks above 0) but -0.06R as a 1-ATR trade, because the costs (~0.11 ATR)
   are ~0.13R on a 1-ATR stop. Mechanism: a low defended twice; the break of the neckline forces out the shorts
   whose stops sit above it. The family stops a quarter ATR beyond both lows (≥ 2.25 ATR: costs ~0.03-0.06R; on
   a random walk 0.027R), targets 1R (≈ the measured move), exits after 40 bars; H1 and H4, 7 symbols; the
   evolver tries rr, the hold, the height, the buffer and the D1 trend as a filter. Proves: 3Y and 5Y above 0 on
   100+ trades, then its random-direction placebo. Kills: 3Y/5Y below 0 (then: does the move scale with the
   stop at all? read the learned range_atr). · 2026-10-06: built, validated, in the portfolio (enabled: false).
   · 2026-10-06 (owner session): **killed**: 3Y -0.02R/tr on 1,200, 5Y -0.04 ±0.03 on 2,033, 10Y -0.05 ±0.02 on
   3,737 (both long periods below 0): archived with double_bottom_top. Next question for you: does the move
   scale with the stop at all (the learned range_atr)?
3. **works: index_orb and supertrend_ema200_trend** (owner, 2026-10-06: evolve what is profitable in every
   period, 1Y to 10Y; INVENTOR.md task 2). Variations with one real change, other symbols and timeframes,
   placebo and cost stress, combinations. · 2026-10-07 (Inventor): **supertrend_ema200_trend@v2**: an H1 flip
   only when the H4 Supertrend agrees (one change; the H4 track unchanged). Why: v1's direction is worth ~0.17R
   before costs (real +0.04 vs flipped -0.13 on 10Y) but H1 pays most of it away (BTCUSD H1 +0.02, -0.03 at 3x
   slippage); an H1 flip against H4 is a wiggle that pays the round trip for nothing. Proves: H1 above v1's on 5Y
   and 10Y; kills: no better. Waits for: its backfill (only a version proven on 10Y reaches the Trader). Next:
   index_orb (its placebo and stress are read: break-even ~2-3 points of slippage; a cost-robust change is the
   step: range_minutes 15/30 didn't fix it, so a stop beyond the range plus a buffer or a later, calmer entry).
   · 2026-10-07 12:22 (Inventor): **v2 holds: proven** (3Y +0.11 ±0.08, 5Y +0.08 ±0.07, 10Y +0.09 ±0.06; H1 now
   +0.06 to +0.10 a trade where v1's BTCUSD H1 was +0.02; placebo p 0.011 / 0.001; 3x slippage 10Y +0.05 ±0.06).
   Built **supertrend_ema200_trend@v3**: every trade held to the **H4** flip back (one change: the exit). Why: an
   H1 flip back inside an intact H4 trend is a pullback; v2 pays a round trip to leave and re-enters worse.
   Proves: H1 above v2's on 5Y and 10Y, pooled still above 0; kills: no better, or 5Y touching 0.
   Built **index_orb@v2**: skips an opening bar narrower than 0.08 of the daily ATR (one change). Why: risk = the
   bar's range, costs are fixed points, so the narrowest bars carry the cost fragility (break-even ~2-3 points).
   Proves: its 3x-slippage result above v1's with 5Y and 10Y above 0; kills: no more robust, or 10Y below v1's.
   Waits for: both backfills (v3, v2), then their auto placebo and stress jobs.

4. **supertrend_h4_diversified: time-series momentum on slow bars, across asset classes** (Inventor,
   2026-10-07). supertrend_ema200_trend's rule unchanged, H4 only, on the 11 symbols that never chose it (NAS100,
   US500, GER40, XTIUSD, XAGUSD, ETHUSD and 5 FX pairs). Mechanism: trend-following's premium (Moskowitz, Ooi &
   Pedersen 2012; Hurst, Ooi & Pedersen): hedgers and slow money adjust late and in steps; on H4 a round trip is a
   small share of a 5-ATR stop. Proves: pooled 3Y and 5Y above 0 on 100+ trades, then its placebo; kills: 5Y and
   10Y below 0 (the edge is only gold's and bitcoin's decade). · 2026-10-07: built, validated, enabled: false.
   Waits for: the backfill (the 6 new symbols' cells wait for their downloads). · 2026-10-07 12:22: still no
   cell done (BACKFILL.md: 1Y and 3Y "7/11 empty", the rest held); next run: if still empty while us500_orb's
   US500 cells ran, find out why (a cell that errors is reset to empty with a reason in its state).
5. **The cash-open auction beyond NAS100: us500_orb and ger40_orb** (Inventor, 2026-10-07). index_orb's rule
   unchanged on US500 (the same NY open: a replication out of sample, Zarattini et al. found it on SPY too) and at
   the Xetra open 09:00 Berlin on GER40 (its own opening auction; the CFD trades from early morning, so only the
   cash open's bar carries the imbalance). Mechanism: the overnight orders and the day's institutional flow fill in
   the first minutes and keep pushing. Kills: gold, oil and bitcoin opens already failed (us_open_orb,
   xtiusd_pit_orb); if US500 fails too, the edge is NAS100's alone (and less likely real). GER40's costs are
   heavier (~2.4 points a round trip on a 20-40 point bar): the evolver's range_minutes 15/30 is its cost test.
   · 2026-10-07: built, validated, enabled: false. Waits for: US500 and GER40 downloads, then the backfill.
   · 2026-10-07 12:22: **both dead.** us500_orb 1Y -0.12, 3Y -0.11 ±0.15, 5Y -0.03, 10Y -0.08 ±0.09 on 1,504;
   ger40_orb 1Y +0.19, 3Y +0.04, 5Y -0.02, 10Y -0.02 ±0.09 on 1,522. The cash-open auction carries nowhere but
   NAS100 (6 opens tried): index_orb stays a one-symbol result, so its evidence is the placebo and the 10Y, not
   a mechanism shown elsewhere. No new versions; the Manager archives by the rule.
6. **d1_breakout_55_h4: the multi-month extreme as the level that matters** (Inventor, 2026-10-07; the owner's
   levels-and-trend direction). An H4 close beyond the 55-day high (low) → long (short), out at the 20-day
   opposite extreme, a 2 x daily-ATR stop; all 13 symbols. Hypothesis: intraday levels are no edge (Inventions
   1, failed.md), but slow trend is (supertrend v2, tsmom 5Y); the one level the whole market watches is the
   multi-month extreme: shorts' stops and the trend-followers' entries sit beyond it, and the flows that make
   the trend premium (hedgers, stops, CTAs, risk-parity rebalancing) are forced, so it isn't arbitraged away.
   Not a repeat: donchian_trend was 20 bars on M30/H1, donchian20_breakout_continuation a 20-bar intraday
   formation. Costs under 3% of the stop; swaps on month-long holds ~0.1-0.2R (charged). ~150 trades in 3Y.
   Proves: pooled 3Y and 5Y above 0 on 100+ trades, 10Y agreeing, then its placebo; kills: 5Y and 10Y below 0.
   · 2026-10-07: built, validated (signals checked on synthetic bars), enabled: false. Waits for: the backfill.
7. **supertrend_h1_siblings: is supertrend v2 the asset class's edge or two symbols' luck?** (Inventor,
   2026-10-07). v2's rule unchanged on H1 on XAGUSD and ETHUSD (silver and ether: the closest siblings of gold
   and bitcoin; their H4 runs in supertrend_h4_diversified). Mechanism: precious metals and crypto trend in long
   legs (late momentum money, hedgers and miners selling in steps). Costs ~2-7% of the 5-ATR(H1) stop. Proves:
   pooled 3Y and 5Y above 0 on 100+ trades; kills: 5Y and 10Y below 0 (v2 stays a two-symbol result).
   · 2026-10-07: built, validated, enabled: false. Waits for: XAGUSD and ETHUSD downloads, then the backfill.
8. **tsmom_12m (sent by the archive rule, 7 days from 2026-10-06)** · 2026-10-07 (Inventor): **a broken test,
   fixed**: v1 never traded BTCUSD (0 trades in every period): bitcoin's day ends at 00:00 UTC, so no H4 bar
   closes at 17:00 New York and the month-end filter never fired; its 7-day weeks also made 252 daily bars 8
   months. **v2**: crypto gets its own month-end bar (20:00 UTC) and a 365-day lookback, and the rule runs on all
   13 symbols (time-series momentum is a diversified result; v1's 3Y had 207 trades on 6 symbols). No symbol
   dropped (v1 loses on EURUSD and GBPUSD). Proves: pooled 3Y and 5Y above 0, 10Y positive; kills: 10Y still at
   or below 0 → archive. Waits for: its backfill (the new version keeps the family meanwhile).

## Waiting for the Lab

- **The Inventor's (2026-10-07, 12:22):** the backfill of supertrend_ema200_trend@v3, index_orb@v2, tsmom_12m@v2,
  d1_breakout_55_h4, supertrend_h1_siblings, and supertrend_h4_diversified (none done yet); cells on the new
  symbols `held` until their downloads end.
- **xauusd_us_to_asia_continuation** (new 2026-10-07, XAUUSD and XAGUSD H1) → the Formationer's verdict; the 3 `_wide` formation retests (rate-limited) → rerun by themselves.

- **The 8 formations re-tested under study 4** (sent 2026-10-06 evening: the inverse measured, ties on M1):
  double_bottom_top (study 3: edge +0.07 R, q 0.002, trade -0.06R: a strategy with better exits if it holds),
  pwh_pwl_sweep_reversal_eurusd, nas100_turn_of_month, trend_crash_rebound, xtiusd_eia_day_last_half_hour (study 4
  preview: no edge either way: archive), btc_20d_momentum (its session fixed: 0 events before).
- **nas100_quiet_drift** (new, NAS100 M15, ~20 trades a year: 5Y/10Y decide) and **fx_ema_cross_daily_trend**
  (new, EURUSD and GBPUSD H1) → their backfill, 1Y to 10Y; their random-direction placebo once 3Y is in.
- **xauusd_london_continuation**, **tsmom_12m**'s 10Y, nas100_orb30_break's stress job → results/BACKFILL.md, results/jobs/.
- **The evolver's grid searches** (search.grid_points 5): every family → results/EVOLVER.md.
- Topics trend-detection-market-structure and pivot-levels-evidence → research/inbox/free/.

## Research plan

The Manager keeps the free agents' topics full (MANAGER.md task 5); the Inventor's own questions (`for: inventor`) go on top.
- **Now (2026-10-06):** strategy databases, the owner's preferred source: TradingView's public strategy scripts
  (indices and gold; FX, oil and bitcoin), the other platforms' libraries (MQL5, cTrader, ProRealCode,
  QuantConnect) and verified live track records; economics publications for effects with a reason and a size;
  the trend-detection and pivot-level topics for direction 1.
- **Next steps:** (1) each scan's coded candidates become strategies (at most 2 new families a run, the ones
  with exact rules, 100+ trades and costs) or formations; (2) a platform that yields a strategy surviving our
  backfill gets a deeper second scan; (3) the economics effects with an out-of-sample size above our costs become
  formations, each with its knowledge rule.
- **Waiting for:** tv-strategy-library-indices-gold, tv-slow-timeframe-strategies, broker-platform-strategy-libraries,
  live-track-record-strategies, economics-publications-intraday-edges, trend-detection-market-structure,
  pivot-levels-evidence → research/inbox/free/.

## Directions (the Inventor's: pick the top one that isn't waiting)

0. **GitHub repos for the technical side** (owner, 2026-10-05; 2026-10-06: strategies come first from the platforms' strategy databases, see Research plan). Public repos with code and published results
   (backtests, replications, validation tools) are our best source: their rules are exact and their numbers
   checkable. The free agents find repos (topics that ask for them); the Manager opens a specific repo itself for
   detail (README, the file its tests import, its results). Licence first (paid / "no AI" → describe, never copy);
   a repo's numbers are a lead, our backtest decides. · 2026-10-05: the first scan read (nq-intraday-breakout,
   zarattini-2023-orb-qqq, nas-orb-backtester → nas100_orb_retrace; LiquiditySweep → a formation candidate:
   NY sweeps the same day's London low, a 5-min break of structure, long to the London high); 4 topics sent.
   · 2026-10-06: github-session-open-repos read (5 repos, none with costs and enough trades: dropped; nothing new
   beyond nas100_orb_retrace); LiquiditySweep built as formation ny_sweep_london_range_reversal (both sides,
   NAS100/XAUUSD/EURUSD M5); 3 GitHub topics still queued.
   · 2026-10-06: 7 repo/GitHub results read (REPOS.md): taking purgedcv (A-28) and overfit-detector (A-27) and
   tsmom-backtest (xauusd_london_continuation); the rest methods only or dropped. 9 `repo-*` topics still queued.
   **Next task: the owner's 57-repo list** (2026-10-05, research/REPOS.md, the register). Piece by piece:
   the free agents scan every repo (16 `repo-*` topics: one per valuable repo, the small ones grouped, each
   answered in a fixed short form so the review stays cheap); each run the Manager reads the answers that came
   back, drops the `nothing` repos in one line, opens the `take` ones itself (only the files the answer names),
   and builds what they do better into our app (a TOOLS_AUDIT item, an improvement below, a formation or a
   strategy; task G sizes). ★ first: purged CV, backtest-overfit (PBO/DSR), backtest-audit, backtrader's and
   backtesting.py's fill rules, freqtrade's lookahead check. A repo whose part passed our tests becomes a
   **proven source** in REPOS.md. Done when every repo in REPOS.md is proven or dropped.
1. **Support and resistance levels, and the trend detectors** (owner, 2026-10-06: a level detector, a trend
   detector for small and big trends by timeframe, a strategy on them, and whether they make our other
   strategies better). Lead: Chung & Bellotti (arXiv 2101.07410): bounces rise with a level's touches and fade
   with its age (Osler's FX levels weaker; volume-profile levels on CFD tick volume are suspect). In stages:
   - **A · The detectors, v1 (done 2026-10-06):** `sr_levels` (swing pivots grouped into zones: support and
     resistance with touches and age) and `structure` (the market-structure trend: the last break of a swing
     point; the same detector on M15/H1 is the small trend, on H4/D1 the big one), built into the engine
     (STRATEGY_FORMAT.md §3.5): exactly mirror-symmetric, no lookahead, a finite memory.
   - **B · Do they hold at all?** Formations sr_multi_touch_bounce (a level touched 3+ times holds) and
     structure_bos_with_daily_trend (an H1 break in the daily trend continues) → the Formationer's verdicts.
     If levels don't beat random prices there, D gets no new versions until E brings a better detector.
   - **C · Do they make our families better?** Filter jobs levels-trend-filters-orb (index_orb,
     nas100_orb_retrace; 5Y and 10Y) and levels-trend-filters-others (the 6 other families; 5Y): the H4 trend
     agrees, the daily trend agrees, room to the next tested H1 level → results/jobs/. A filter whose `+` beats
     the base and whose `-` falls below it (100+ trades each, outside the intervals, 5Y and 10Y agree) becomes
     that family's next version (one real change, its reason in the lineage); a filter that helps nowhere is
     one line in knowledge/failed.md.
   - **D · The strategy:** sr_trend_bounce v1 (a bounce off a level tested twice, in the big trend's direction;
     M15 inside H4, H1 inside D1; all 7 symbols; stop beyond the level, 2R) → backfill 1Y to 10Y, then the
     evolver (touches, target, buffer; optional filters: the small trend agrees, room to the next level, a
     young level). Its learned context (touches, age, room) shows whether Chung & Bellotti's effect is there.
   - **E · Detectors v2 from research:** the 6 topics at the top of research/topics.yaml (detection
     algorithms, hold/break evidence, GitHub S/R backtests, trend detection, multi-timeframe alignment, levels
     as filters). Candidates: other level types (prior day and week high/low, round numbers), zone width,
     broken-level handling, a zigzag or efficiency-ratio trend. Each one tested as a new formation or filter
     job before it goes into a strategy.
   - Next: read B and C as they come back; D after its 3Y backfill; E as the topics return. · 2026-10-06: 3 topics
     back (T-56 holds them): first touches of structural levels and round numbers are no better than placebo
     levels (Krüger 2026, 15 markets); touch count and youth are the claim worth testing (Chung & Bellotti,
     Garzarelli); v2 candidates: a close-confirmed break, flip and expiry, a double-touch strength score.
2. **Fibonacci retracements and extensions.** Do 38.2 / 50 / 61.8% retracements of a measured swing hold more
   than other levels on our symbols? A formation first; worth a strategy only if it beats a random level.
   (The swing points can now come from `structure`'s last_high / last_low.)
3. **Market structure.** Higher highs and higher lows, breaks of structure, pullbacks within a trend on H1/H4,
   entries on M15. A cleaner trend filter than the EMA ones that failed. · 2026-10-06: the `structure`
   detector is built and tested as a trend filter on every family (direction 1, stages B and C).
4. **Make index_orb better and broader.** Its exits (target, time stop), a volatility filter, the same idea on
   other session opens (London for EURUSD/GBPUSD, the Tokyo open for USDJPY, the US open for XTIUSD and
   XAUUSD). Use research jobs (control/jobs/) for sweeps.
5. **Low-turnover designs.** Costs killed the textbook families: fewer, larger moves (daily and H4 swing
   setups, wider targets), and strategies that skip the expensive hours (rollover, news minutes). Owner,
   2026-10-06: **longer timeframes (H1, H4, D1, weekly, monthly) are acceptable and may bring new insights**:
   build them from the research (2026-10-06: utbot_stc_h1, supertrend_ema200_trend and
   macd_rsi_stoch_daily_breakout from the TradingView scan, beside tsmom_12m and fx_ema_cross_daily_trend).
6. **Read the new knowledge tests** as they come back (`tradelab knowledge check`): a confirmed rule moves to the compendium and is built on; a failed one leaves.
7. **Evolve the evolver.** Its first passes found nothing to keep (36 searches, ~2,600 backtests, best +0.14R
   under a +0.15R bar, then +0.10R). Find out why and make it useful: research how professionals search
   strategy variants (walk-forward optimisation, parameter-stability plateaus, combinatorial purged
   cross-validation, genetic or Bayesian search, regime-conditioned parameters), then **upgrade it directly**:
   no IDEAS.md proposal, it doesn't really work now and there is nothing to lose (owner, 2026-10-05; CLAUDE.md
   task G). Start with index_orb: which of its changes the evolver should try (exits, filters, sessions,
   symbols), and whether 60 months find more than 36 did. · 2026-10-05: the search-methods topic is back (rules
   in improvement 2); research jobs now take a cost stress.
8. **Evolve the winners.** index_orb (and every strategy that becomes proven) gets one improvement a week:
   through the evolver or a research-job sweep (control/jobs/), or by hand as a new version with its reason.

## Next improvements (task G, the Inventor's)

0. **Formations → strategies, first pass** (owner, 2026-10-06; MANAGER.md task 1 step 6). The Formationer is
   fixed (study 3, Done below), so every formation is re-tested by itself, now with an after-costs number each.
   Next run: read the new verdicts; build strategies on nas100_opex_pin_inverse (its plain trade +0.05R spans 0:
   exits), nas100_down_week_long and double_bottom_top if they still show an edge in R (double_bottom_top:
   built as double_bottom_measured, 2026-10-06); archive what
   `tradelab archive suggest` lists (rejected, and `watch_formations`: inconclusive on the full period) unless
   another symbol, timeframe or session is a specific fix. New: pwh_pwl_sweep_reversal_eurusd (EURUSD only).
1. **The evolver's search, scored for overfitting** (audit A-27 plateau and search on noise, A-28 CPCV; free inbox 2026-10-06): a plateau score on the
   finalist (the mean of its grid neighbours over its own result, ≥ 0.7; CyberTraderX/overfit-detector, MIT) and
   the in-sample/out-of-sample rank agreement of the whole grid (Spearman ≥ 0.5), then combinatorial purged
   cross-validation in place of the 3 walk-forward folds (eslazarev/purged-cross-validation, MIT). TODO T-58, T-59.
   (The random-direction placebo, A-26: built 2026-10-06, Done.)
2. **The evolver searches wider** (strategy-variant-search-methods read 2026-10-05): a coarse grid over every
   `tune` value (not ±1 step); pick the optimum of the smoothed surface (bandwidth ≈ 0.06 of the axis), not the
   raw best; judge by the stitched out-of-sample t-statistic (not walk-forward efficiency); at most 1 free
   parameter per 200 out-of-sample trades. Reference code: purgedcv (MIT). · 2026-10-06: **the coarse grid is
   built** (`search.grid_points: 5`, neighbours checked on both sides); left: the smoothed-surface optimum and the
   stitched OOS t-statistic (a gate change: check it doesn't loosen decide.evolver_oos), the 1-per-200 rule.
3. **index_orb's next version: filters** · 2026-10-06: the filter jobs answered: no structure trend, daily EMA, level room, easier open or yesterday's first-bar break passes; two lean the same way on 5Y and 10Y without clearing the intervals: **wide** CPR days (10Y +0.22 vs narrow +0.06) and an entry already beyond yesterday's high/low (+0.19 vs +0.13): candidates for the evolver as optional filters in index_orb's v2, not proof. · 2026-10-05: three more candidates for its optional filters: the bar
   closes in its own direction's half (`orb.close > orb.mid` for a long; TradingStats' "internal direction"),
   NAS100's 09:25-09:30 bar agrees (Zarattini replication: t 2.05, but 76% of it from 2022), and the OR/ATR band.
   A hand v2 with only new optional filters would trade the same signals beside v1 once proven: give v2 one
   real change (or retire v1 with it). **The opening-range size filter** (free inbox 2026-10-05): an optional filter `orb.size` between two
   multiples of the daily ATR, thresholds from our own 20th/80th percentiles; goes in with index_orb's next
   version (the evolver tries it; 2026-10-07: its 0.08 daily-ATR floor is index_orb@v2's one change). Distrust a gain that sits in one year. Untested idea (Wojtek0110's ES ORB repo,
   2026-10-06): trade only when the premarket (03:00-09:29 ET) trend agrees with the bar.
4. **A plain-MA control** beside every family's backfill (an untuned moving-average rule on the same track):
   a strategy that doesn't beat it has no edge of its own (free inbox; audit item when built).
5. **Families stuck in the backfill** (a 3Y interval that touches 0 from below never meets the archive rule):
   decide them by hand. · 2026-10-06: btc_night_drift and fx_post_fix_drift archived by hand; a rule for it
   (e.g. 3Y upper bound < +0.02R on 500+ trades) is left for the monthly meta-review (a statistics rule: owner).

## Knowledge rules and their tests

Every rule in knowledge/ has a test since 2026-10-06 (owner session): 6 new tests built (formations
pdh_pdl_break_continuation, btc_20d_momentum, trend_crash_rebound; strategies tsmom_12m, nas100_overnight_drift,
nas100_close_momentum), the tool facts tied to the unit test or audit item that applies them, 8 untestable rules
moved out (research/dropped.jsonl). `tradelab knowledge check` lists every rule under test with its tests' state;
a new rule gets its test in the same run (MANAGER.md task 2, step 5).

## Done

- 2026-10-07 · The backfill holds a symbol's cells while its M1 history downloads (no fetches through the Trader).
- 2026-10-06 · Formations: study 4 (owner-asked check of the verdicts): the inverse measured on its own, ties
  settled on M1; 16 formations archived whose rejection doesn't depend on the flaw; archived ones hidden on the panel.
- 2026-10-06 · The random-direction placebo answered: index_orb beats it (p 0.018 / 0.001); us_open_orb, xtiusd_pit_orb,
  london_breakout_au don't; xauusd_asia_drift does (p 0.006).
- 2026-10-06 · The random-direction placebo (audit A-26, owner session): `job: placebo` pairs each trade with the
  same signal traded the other way at the same distances and draws the direction at random (p ≤ 0.05 = beats
  a coin); jobs for every family sent.
- 2026-10-06 · The Formationer retries a test that errored (once a day, last), so new code reaches it without a hand reset.

- 2026-10-06 · Level and trend detectors (direction 1 A, owner): `sr_levels` and `structure` in the engine;
  the filter job kind (`job: filter`: +kept / -removed beside the base); sr_trend_bounce, 2 formations, 2 jobs;
  the harvester runs topics in topics.yaml's order (top first).
- 2026-10-06 · The Formationer fixed (study 3, owner): each event is the claim's trade in R against the same
  trade on random bars (a placebo), so the rejection rule can fire; the after-costs backtest runs for every
  formation (a screen; a sure loser is rejected); claim warnings; `archive suggest` lists the inconclusive ones;
  4 flat formations archived (turtle soup, Tokyo fix, PM auction, month-end fix).
- 2026-10-06 · The evolver's coarse grid (improvement 2, first half): each tune param tries 5 values over its range.
- 2026-10-05 · Cost stress for research jobs (audit A-25): `costs:` in a job file, never cheaper than the model.

- 2026-10-03 · Archived 9 failed families and 23 rejected formations; the knowledge folder split into
  compendium.md (proven), the topic files (under test) and failed.md (2026-10-05).
