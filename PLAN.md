# PLAN.md: the Inventor's plan

The Inventor's file (INVENTOR.md, owner 2026-10-06): where the app is going, what is being invented, researched
and built, and what waits for the Lab. The Manager writes only its Last runs line, Waiting for the Lab, the
Research plan and For the Inventor; the Keeper (KEEPER.md) its Last runs line, Research plan → Sent, the arrived
lines of Waiting for the Lab and For the Manager; the Developer (DEVELOPER.md) its Last runs line and its taken or
finished items in For the Developer. **At most 200 lines** (owner, 2026-10-07): a dead or finished item leaves as
one line in Done; a handoff is at most 3 lines.

**Goal:** strategies that make the most profit after costs, proven on our data (knowledge/README.md: Proven).
**Phase 4 target (owner, 2026-10-09): 10 proven profitable strategies, then live with real money
(the owner decides). Score: 3 of 10 (2026-10-12: ger40_h1_dual_ma_long_trend joins; the two gold breakouts are drift candidates, I-023)** (Proven = knowledge/README.md; the holdout
exam comes before real money):
- **index_orb@v2** (NAS100 opening-range breakout; replaced v1 2026-10-09): 10Y +0.16R ±0.09 on 1,676; placebo p
  0.001; cost-fragile: break-even ~2-3 points of slippage a fill (audit A-25); NAS100 only (6 other opens failed).
- **supertrend_ema200_trend@v4** (H1/H4 Supertrend flip, EMA 200, the H4 trend; BTCUSD, XAUUSD; a 3-ATR stop, replaced
  v2 2026-10-09): 3Y +0.21 ±0.14 on 471, 5Y +0.14 ±0.11, 10Y +0.17 ±0.09 on 1,312; placebo p 0.015/0.001; 3x slippage
  10Y +0.135. Trades on the demo.
- **ger40_h1_dual_ma_long_trend@v1** (harvested; long GER40 at the 17:00 Berlin H1 close above SMA 185 and SMA 16, 67/185-
  point bracket, held up to a day; proven 2026-10-12): 3Y +0.26 ±0.13 on 283, 5Y +0.15 ±0.10, 10Y +0.11 ±0.07 on 950;
  direction placebo p 0.001, **timing placebo p 0.012 / 0.002** (buying at 17:00 any day: +0.01R), 3x slippage 10Y +0.074.
- **xauusd_h4_donchian@v1** and **xauusd_h4_breakout_ema@v1** (harvested 2026-10-09; one MQL5 rule twice: long gold on
  an H4 close above the 20-bar high, above the EMA 200, 2R): 3Y +0.51 ±0.24 on 103 / +0.38 ±0.22 on 114, 5Y above 0,
  10Y +0.14 ±0.14 / +0.10 ±0.13 (touching 0); direction placebo p 0.002. **Long only in a decade of rising gold:**
  the timing placebo (2026-10-11) says **the drift earns, not the breakout** (10Y p 0.14 / 0.29 against any moment above
  the EMA 200): the owner approved IDEAS I-023 (2026-10-12): a one-sided version counts as proven only if it beats
  the timing placebo; these two become "candidates: the drift" (T-128 recounts the score; direction 9 is their home).

**Where we stand (2026-10-12):** three proven (index_orb, supertrend, ger40_h1_dual_ma_long_trend: the first on GER40) plus two gold drift candidates, two on the demo (index_orb v2, supertrend
v4). The Lab imports the free agents' drafts by itself: two of ~60 survived (the gold H4 breakouts), the rest are
archived or with the Inventor. Gold and NAS100 trends carry nearly every result of 2023-26; the 10Y decides.
Every improvement that worked is in knowledge/worked.md → Improvements that worked.

## Last runs

- Manager (Sonnet 5.5) · 2026-10-13 00:30 UTC · Lab ok (doctor's 6 fails are lag or known: Trader TRADING, heartbeat 6 s, 2 positions, BROKER_LOST last 10-12 03:03; harvester: free model timing out, 5 restarts) · cleared the inbox (15 files; most imported drafts already archived by the Lab; **ichimoku_silver_h1** (10Y +0.17R ±0.17 on 141, 5Y +0.27, 3Y +0.37 on 48) and **h_turnaround_tuesday** (10Y +0.07R on 350, interval above 0) survive and wait for placebo/stress), archived 2 untestable drafts, why written for supertrend v7, 5 new topics, T-135 closed (22 of 1,806 cells lack a score, all with 0-1 trades). The 28-survivor placebo/stress read was not done in full.
- Keeper (Haiku 5.5) · 2026-10-12 22:23 UTC · Lab ok (doctor 17 of 20 pass; its 3 fails: cron and Trader were lag, both checked by ops answers at 22:15 UTC, OK; the harvester: 3 explore topics timed out on its free model, retrying) · T-139 and T-117 done (History); the Keeper's hours in KEEPER.md, README and AI_TEAM.md set to 00:00 and 12:00 Polish (control/agents.yaml); digest and run note in the journal; the Manager gets the rest (For the Manager).
- Developer (Opus 5.5) · 2026-10-12 13:50 UTC · Direction 9 part 1, the long-term baselines: done · research/baselines.py in the
  knowledge lane (weekly, and when the periods move): hold, `sma200`, `mom12` per active symbol on 3Y/5Y/10Y after costs and swaps
  → results/BASELINES.md, results/data/baselines.csv; 18 tests (costs, swaps and the triple night, no lookahead, warm-up,
  the holdout never read, chunked loads), 10 years of one symbol in 0.6 s · the first table on the Lab: Haiku 1's check task.
- Inventor (Opus 5.5) · 2026-10-12 13:10 UTC · Lab queue empty · **the significant step: 7 versions and 2 jobs to the Lab, and a
  tool that was wrong fixed (directions 1, 5; task G)**: ger40_h1_dual_ma_long_trend counted proven (3 of 10); its v2 (daily-ATR
  bracket), v3 (out at 10:00), jobs other-indices and timeframes; us_close_trend_long v1 (the rule at the US close);
  supertrend v7 (break-even 2R), golden_master v5 (trail from 2R); validate's W_PRICE_CONSTANT (a stop at a fixed price
  level: ger40_four_ema_long v1's +0.00R), the intake refuses it; ger40_four_ema_long v2 (the 350-point stop).
- Developer (Opus 5.5) · 2026-10-12 11:49 UTC · Log Pepperstone EU and IC Markets spreads for two weeks (T-136): done (the code) · 10 tests on the fake cTrader server (both brokers, read only, own token pair, a broker down, swaps, New York hours across the clock change), 230 reached tests passed · the VPS service is IDEAS I-025 PROPOSED; T-137 (start it) and T-138 (the answer) in Later. The meta-label line below is dead (job metalabel-winners: no help on either winner): the Inventor's to remove.
- Manager (Sonnet 5.5) · 2026-10-12 11:30 UTC · Lab ok (doctor's 4 fails are lag: Trader TRADING, heartbeat 7 s, positions 0; BROKER_LOST last 10-11 19:31) · cleared the inbox (18 files, drafts checked, most already archived by the Lab), ger40_h1_dual_ma_long_trend@v1 survived all tests -> For you, 5 new topics; 3 invalid drafts (never fire: sr_levels misuse) dropped, not rewritten.
- Manager (Sonnet 5.5) · 2026-10-12 00:15 UTC · Lab ok (restarts are planned code exits; lab commit 22:54, Trader healthy) · cleared the inbox (13 files, all drafts checked: 8 already archived by the Lab, bb_rsi/gold_pullback/nas100_macd under test), archived 3 untestable seasonal calendar longs, 5 new topics; **xauusd_h4_donchian@v5 passes placebo + stress: For you task**; no tools run (venv install stalled), so knowledge check and doctor not run.
- Inventor (Opus 5.5) · 2026-10-11 21:30 UTC · Lab queue empty · **the significant step: a tool that was wrong, fixed (direction 1,
  CLAUDE.md task G)**: `close:` keys the engine never read (`breakeven`, `exit`, `target`) ran 12 strategies without their exits; validate
  refuses them, the intake renames them; 6 versions test the rules as written; IDEAS I-023 (the timing placebo for "proven").

## For the Inventor

Handoffs from the Manager, only its three kinds (MANAGER.md: a tool that is wrong, a question about a working
strategy, code to build), at most 3 lines each; the Inventor removes what it took.

- 2026-10-10 · (Manager) **Code to build (kind 3):** (a) a second-symbol series in expressions (gold/silver ratio z-score came up in 8 inbox files, pairs trading, lead-lag; no cross-symbol input exists); (b) TD Sequential: 7 drafts refused as a state, not a one-bar event: a `count` of consecutive closes vs close[4] indicator would let the formation fire once per setup.
- 2026-10-07 · (Manager) **Leads, untested (low priors):** End Of Day YEN (USDJPY M15), 1 Spike Trader (USDCAD D1), BTC turn
  of the candle (needs a minute-of-hour function), weekly BTC EMA20 + ATR ratchet; repo takes and audit leads in A-27.

## For the Manager

Handoffs from the Inventor (a Manager task it saw undone), at most 3 lines each; the Manager removes what it did.
- Harvester: explore-20261012-1552, -1752 and -1954 timed out on the free model (opencode/big-pickle), 'free limit?' waits since 21:54 UTC. The Keeper can't see inside the black box: watch whether results arrive; if not, a free-model change is the owner's.
- Task 4.4 not done by the Keeper: 28 versions with both placebo and 3x-slippage answers (SINCE.md, e.g. bb_rsi_mean_reversion_h4@v1/v2, ger40_four_ema_long@v1) need the placebo p and the stressed totals read: the Manager's.
- docs: README's routine table and docs/AI_TEAM.md still give the Inventor's and the Manager's hours in UTC as 00:00, 17:00 and 23:00 (control/agents.yaml: Inventor 02:00 and 14:00 Polish, Manager 01:00 and 13:00 Polish). The Keeper fixed only its own hours; the rest of the table is a docs pass.

## For the Developer

The toughest builds, marked by the Inventor (INVENTOR.md task 4), toughest and most valuable first; one line each
pointing to its task, with why it matters. The Developer (DEVELOPER.md) takes the top one that isn't blocked.
- (Developer) **Direction 8 part 4:** the discovery scan on every symbol the Formationer uses, each scan counted.

## Inventions

The Inventor's current work (INVENTOR.md, tasks 2 and 3): each idea with its hypothesis and mechanism, its test,
what would prove or kill it, then `· <date>: <what was done, what's left>`; a strategy that works in every period is
marked `works:`. A family still being worked on has `# iterating: <why>` on its control/portfolio.yaml line.

1. **works: supertrend_ema200_trend.** v4 (3-ATR stop) trades. v3 (held to the H4 flip), v5 (D1 Supertrend: 10Y +148.9R)
   and v6 (EMA 200 slope: +187.0R vs v4 +223.3R) lost. **Lesson: no entry filter helps; every flip in the trend earns.**
   · 2026-10-12: **v7** = v4 + break-even at 2R (the trades that run +2R and ride back to -1R before the flip).
2. **works: index_orb.** v2 (skips opening bars under 0.08 daily ATR) trades; cost-fragile (break-even ~2-3 points).
   No filter can raise its total (every tested filter cut earning trades): change exits and stops. v3 (stop 0.1 ATR
   beyond the bar) dead: 10Y +238.1R vs +259.9R, the wider stop costs more than the sweeps. Next (one per version): a
   later, calmer entry; the premarket trend.
7. **works (by the letter): xauusd_h4_donchian** (harvested; long gold above the EMA 200 on an H4 break of the 20-bar
   high, 2 ATR stop, 2R). v2 (D1 Supertrend, 10Y +26.7R) and v3 (trend exit, +33.6R) both below v1 (+40.7R): v1's
   entry and 2R are right. donchian-new-markets: no market above 0 on 5Y and 10Y (USDJPY 5Y +0.20 ±0.19, 10Y touches
   0): no new family. v4 wrote `breakeven:` (never read): v1's trades to the cent. **Timing placebo: the 10Y edge is the
   drift above the EMA 200 (p 0.14), not the breakout.** · 2026-10-11: **v5** = v1 + `break_even` at 1R, v4 done right.
6. **Levels** (2026-10-06): v1 levels and breaks of structure beat random bars nowhere; left: the lifecycle (direction 3).
8. **The archive watch:** families that earn on 3Y and lost over 10Y (gold and NAS100 trends 2023-26): left to the rule.
9. **works (all four periods positive): golden_master** (harvested 2026-10-10; XAUUSD H1 MACD-below-zero pullback above
   the EMA 200, long only): 10Y +26.3R on 429 (+0.06 ±0.13), 3Y +0.31 ±0.24, 5Y +0.21 ±0.18; the climb found nothing.
   v2 (H4 EMA 200) higher on 5Y, 10Y (+38.1R) but lower on 3Y: not a switch; v3 (07-20 UTC) lower everywhere. Direction
   placebo weak (p 0.06/0.09), timing strong (p 0.002/0.001): the entries are good, the exits waste them. v1-v3 never ran
   the source's break-even (`breakeven:`). · 2026-10-11: **v4** = v1 + `break_even` at 1.5R (the source's rule). · 2026-10-12:
   v4 scores above v1 on 3Y (2.42 vs 2.10), 5Y (2.01 vs 1.86), 10Y (0.80 vs 0.78): the break-even was the waste; **v5** = v4 +
   a 2-ATR trail from 2R (the next waste: 2-2.9R runs back to entry).
10. **promising: crypto_donchian_trend** (harvested; BTCUSD, ETHUSD H4 on the D1 20-day breakout, out at the channel's
   middle): 10Y +0.62 ±0.46 on 119, under 100 trades on 3Y and 5Y; timing placebo strong (anytime -0.16R on 10Y). **v1
   never ran its mid exit** (`exit:`): it held to a 4 ATR stop or 30 days. New markets: +0.20 ±0.26 on 317, none alone.
   · 2026-10-11: **v2** = v1 + the paper's exit below the channel middle; **v3** = v1 with a 10-day channel (the trades).
   · 2026-10-12: v2 10Y +0.54 ±0.39 on 126 (score 2.20 vs 2.14, 5Y lower), still < 100 trades on 3Y/5Y; v3 (10-day) worse
   everywhere (10Y +0.18 on 174): the 20-day channel is right; two coins can't reach 100 trades: waits for a wider idea.
11. **The source's rules as written** (2026-10-11): bb_rsi_mean_reversion_h4 v2 (its 150-pip target; v1 10Y +0.00R on
   1,302 had none) and rsi_trend_pullback v2 (its RSI < 40 exit; v1 10Y -0.03R on 4,713). Kill: still ~0 over 10Y.

12. **works: ger40_h1_dual_ma_long_trend** (proven 2026-10-12, above). **Mechanism:** the trend at the cash close: the
   day's institutional flow is done, close imbalances and the next morning's buying lift a market already rising
   (Lou, Polk & Skouras 2019); its timing placebo (any day at 17:00: +0.01R) and the archived nas100_overnight_drift
   (no trend filter: 10Y -0.02R) say the trend condition is the edge, not the overnight hold. Its fixed 67/185-point
   bracket was ~0.45/1.2 daily ATR in 2016 and ~0.25/0.7 in 2025 (the Manager's fragility question). · 2026-10-12:
   **v2** the bracket in daily ATR (0.3 / 0.85; kill: well below v1 = one lucky size); **v3** out at 10:00 the next
   day (where it earns: overnight or the next session); jobs **ger40-dual-ma-other-indices** (v2 on UK100, US500,
   NAS100, JP225) and **ger40-dual-ma-timeframes** (v1 on M30, M15: the moment or the H1 span); **us_close_trend_long
   v1** (the mechanism at the 16:00 New York close, US500 and NAS100, v2's bracket; kill: 10Y at or below 0).
13. **ger40_four_ema_long** (harvested, with the Inventor): v1 ran with a stop at the price 350 (`price: $sl_points`),
   +0.00R on 2,910: broken, not failed. · 2026-10-12: validate warns W_PRICE_CONSTANT, the intake refuses it; **v2** =
   the source's 350-point stop (kill: 10Y at or below 0).

## Waiting for the Lab

- The 9 new symbols' M1 history (US500, GER40, XAGUSD done; AUDUSD, USDCAD, ETHUSD, XRPUSD, SOLUSD, XMRUSD) →
  then the held backfill cells and the widened formations (`*_wide`) on every symbol, by themselves.
- xauusd_us_to_asia_continuation (XAUUSD, XAGUSD H1) → the Formationer's verdict.
- The evolver's climb (T-69, replaced the search 2026-10-09) → results/EVOLUTIONS.md, results/EVOLVER.md.

## Research plan

The Manager and the Keeper keep the free agents' topics full (MANAGER.md task 5, KEEPER.md task 3: topics chosen from this plan's directions and builds); the Inventor's own questions (`for: inventor`)
go on top; the owner's (`for: owner`) are saved in TODO.md → For you.
- **Now:** the strategy databases (TradingView, MQL5, cTrader, ProRealCode, QuantConnect; ProRealCode gave the first
  proven harvest, ger40_h1_dual_ma_long_trend: scan it deeper for index rules), economics effects with a reason and a size.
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
   - **Part 1, the scan** (done 2026-10-12, T-129): `formations/discover.py`, run by the knowledge lane per scan in
     `control/discover.yaml` (NAS100 H1 first); every candidate a ledger trial (pool `formations`). First look: trend and
     range shapes that tell **that** a big move may come more than **which way** (judge both sides).
   - **Part 2, the candidates** (done 2026-10-12, T-130): the `shape` indicator and the filer: a candidate with ≥ 100
     members becomes `formations/discovered/<id>.yaml` + `results/charts/<id>_shape.svg` (11 of 14 on NAS100 H1).
     First verdict: disc_nas100_h1_252699_up06 needs_more_data (edge +0.15 R, q 0.008; its strategy 10Y +0.01R on 840).
   - **Part 3, the test:** each candidate goes through the Formationer like any formation (the event study against
     random bars, then the mini-backtest). A failed one is archived with one line in `knowledge/failed.md`; the
     Manager keeps a passing one (AI_TEAM.md). Done: every candidate has a verdict.
   - **Part 4, the rest:** the other symbols and timeframes, each scan counted; tests in
     `tests/unit/test_formation_discover.py`; docs in docs/AI_TEAM.md (the Formationer's part 2) and
     formations/README.md. Done: the scan covers every symbol the Formationer uses.
   **Files:** src/tradelab/formations/discover.py, formations/discovered/, results/charts/, tests/unit/test_formation_discover.py.
   **Docs:** docs/AI_TEAM.md, formations/README.md. Big: one part per run.

9. **Long-term investing: its own research section** (owner, 2026-10-12): if holding gold long is among the best
   investments of the decade, do it, don't discard it as "drift". Drift strategies (gold breakouts, buy-and-hold,
   slow long-only trend rules) get their own track, compared with the day-trading ones on one yardstick (swing score
   + worst drawdown, I-024). Parts: (1) baselines: buy-and-hold and simple long-only trend rules per symbol, 3Y/5Y/10Y
   after swaps and costs, a table in results/ (**done 2026-10-12**: research/baselines.py, weekly → results/BASELINES.md,
   results/data/baselines.csv: hold, `sma200`, `mom12`; total %, swing score, drawdown in days of swing, worst 12 months); (2) one comparison page: a drift strategy against holding its symbol,
   a day-trading one against random entries; (3) risks: drift bets fail together when the trend turns, so size
   them as one bet and test the years the trend fell; (4) the verdict for the owner: does a long-term book beat the
   day-trading book per unit of swing, in what share to hold both. Not counted in the 10 proven (I-023) until
   the owner says how the two books are scored.

## Next improvements (task G, the Inventor's)

1. **The climb's first chains** (direction 6): do the MFE hints point where the steps went? (results/EVOLUTIONS.md)
2. **A "the change didn't bite" flag** in results/SINCE.md: a new version whose backfill equals its parent's to the cent
   (xauusd_h4_donchian v4) is a broken change, not a result; it would have caught the dead `close:` keys a day sooner.

## Knowledge rules and their tests

Every rule in knowledge/ names its test (since 2026-10-06); `tradelab knowledge check` lists their state; a new
rule gets its test in the same run (CLAUDE.md, Rules of work 11).

## Done

- 2026-10-12 · Direction 9 part 1, the long-term baselines: results/BASELINES.md (hold and two long-only trend rules per
  symbol on 3Y/5Y/10Y after costs and swaps, on the swing score), weekly in the knowledge lane.
- 2026-10-11 · `close:` keys the engine never read are refused by validate (E_SCHEMA) and renamed by the intake: 12
  strategies had run without a break-even, an exit or a target they wrote.
- 2026-10-12 · The meta-label filter (T-79): job metalabel-winners says no help on either winner; part 2 dropped.
- 2026-10-10 · The random-moment placebo (audit A-32): `timing: true` in a placebo job; the auto placebo jobs carry it.
- 2026-10-07 and older: supertrend v2 over v1; the proven rules don't carry to other markets; the backfill holds
  downloading symbols; the evolver's plateau score and CPCV; the Formationer fixed; the random-direction placebo.
- 2026-10-05 · Cost stress for research jobs (audit A-25): `costs:` in a job file, never cheaper than the model.
