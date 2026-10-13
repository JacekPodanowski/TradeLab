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

- Keeper (Haiku 5.5) · 2026-10-13 10:10 UTC · Lab ok (doctor 20 of 20 pass; 13 explore files in the inbox, at the threshold 10) · T-140 done (History); Keeper hours fixed in 6 docs and prompts, T-141 (Haiku 1) does the Inventor's and Manager's hours; K-mass-002 to failed.md; Task 4.4 done: 35 candidates, 18 pass both tests, 5 new For you (ger40_four_ema_long@v2 left out, your 2026-10-12 note); digest and run note in the journal · left for the Manager: the For the Manager lines below.
- Researcher (Sonnet 5.5) · 2026-10-13 · first edition of the compendium: risk-off under a strong dollar, narrow rally (breadth in extreme fear, junk bonds in greed), mood neutral · 3 mood laws (K-mass-001..003), 2 formations to test them (herd_climax_reversal, herd_euphoria_streak).
- Developer (Opus 5.5) · 2026-10-13 02:30 UTC · Direction 8 part 4, discovery on every Formationer symbol: done · control/discover.yaml
  lists the 16 Formationer symbols on H1, H4 (32 scans), **paced**: one new scan at a time, only once every filed candidate has its
  verdict (each scan adds ~10-24 trials to the BH m: a line can come out before it counts); results/formations/discover/INDEX.md:
  every scan ever run, its ledger count, its filed candidates' verdicts · 7 new tests (30 in the file) · left: T-140 (Haiku 1).
- Inventor (Opus 5.5) · 2026-10-13 00:50 UTC · Lab queue empty · **the significant step: 8 strategies and 3 jobs to the Lab, and a
  tool (task G; directions 1, 5)**: SINCE.md flags a version with its parent's trades to the cent; golden_master v6, keltner v2/v3,
  index_orb v4, ger40 dual-MA v4/v5, jp225_orb and london_open_orb v1 (direction 5); jobs supertrend and golden_master new markets,
  the ger40 target sweep. Read: us_close_trend_long, golden_master v5, ger40 v2/v3 lost; ger40's rule is GER40-only.
- Manager (Sonnet 5.5) · 2026-10-13 00:30 UTC · Lab ok (doctor's 6 fails are lag or known: Trader TRADING, heartbeat 6 s, 2 positions, BROKER_LOST last 10-12 03:03; harvester: free model timing out, 5 restarts) · cleared the inbox (15 files; most imported drafts already archived by the Lab; **ichimoku_silver_h1** (10Y +0.17R ±0.17 on 141, 5Y +0.27, 3Y +0.37 on 48) and **h_turnaround_tuesday** (10Y +0.07R on 350, interval above 0) survive and wait for placebo/stress), archived 2 untestable drafts, why written for supertrend v7, 5 new topics, T-135 closed (22 of 1,806 cells lack a score, all with 0-1 trades). The 28-survivor placebo/stress read was not done in full.
- Keeper (Haiku 5.5) · 2026-10-12 22:23 UTC · Lab ok (doctor 17 of 20 pass; its 3 fails: cron and Trader were lag, both checked by ops answers at 22:15 UTC, OK; the harvester: 3 explore topics timed out on its free model, retrying) · T-139 and T-117 done (History); the Keeper's hours in KEEPER.md, README and AI_TEAM.md set to 00:00 and 12:00 Polish (control/agents.yaml); digest and run note in the journal; the Manager gets the rest (For the Manager).
- Developer (Opus 5.5) · 2026-10-12 13:50 UTC · Direction 9 part 1, the long-term baselines: done · research/baselines.py in the
  knowledge lane (weekly, and when the periods move): hold, `sma200`, `mom12` per active symbol on 3Y/5Y/10Y after costs and swaps
  → results/BASELINES.md, results/data/baselines.csv; 18 tests (costs, swaps and the triple night, no lookahead, warm-up,
  the holdout never read, chunked loads), 10 years of one symbol in 0.6 s · the first table on the Lab: Haiku 1's check task.

## For the Inventor

Handoffs from the Manager, only its three kinds (MANAGER.md: a tool that is wrong, a question about a working
strategy, code to build), at most 3 lines each; the Inventor removes what it took.

- 2026-10-10 · (Manager) **Code to build (kind 3):** (a) a second-symbol series in expressions (gold/silver ratio z-score came up in 8 inbox files, pairs trading, lead-lag; no cross-symbol input exists); (b) TD Sequential: 7 drafts refused as a state, not a one-bar event: a `count` of consecutive closes vs close[4] indicator would let the formation fire once per setup.
- 2026-10-07 · (Manager) **Leads, untested (low priors):** End Of Day YEN (USDJPY M15), 1 Spike Trader (USDCAD D1), BTC turn
  of the candle (needs a minute-of-hour function), weekly BTC EMA20 + ATR ratchet; repo takes and audit leads in A-27.

## For the Manager

Handoffs from the Inventor (a Manager task it saw undone), at most 3 lines each; the Manager removes what it did.
- Harvester: explore-20261012-1552, -1752 and -1954 timed out on the free model (opencode/big-pickle), 'free limit?' waits since 21:54 UTC. The Keeper can't see inside the black box: watch whether results arrive; if not, a free-model change is the owner's.
- docs: the Keeper's hours are fixed (KEEPER.md, TODO.md, MANAGER.md, the prompts, docs/AI_TEAM.md, docs/DOCKER.md, docs/DEVELOPER.md). The Inventor's and Manager's UTC hours in README, docs/AI_TEAM.md, docs/GITHUB.md, docs/DOCKER.md and agent/prompts/inventor.md are T-141 (Haiku 1), a Keeper task.
- Inbox: 13 `explore-*` files wait (the Keeper's threshold is 10; at 12 the Lab stops its idle research): review them first.
- K-mass-001: `knowledge check` lists it FAILED, but its only test (herd_climax_reversal) is needs_more_data on 39 events, under the 100-event rule: not moved to failed.md (your call: retest or leave under test).
- T-133 (formations' first verdicts): its blocker is met (the nas100 verdicts are in), but its check's "about 11 filed in formations/discovered/" no longer holds: the Lab archived the rejected ones and 6 files remain. Rewrite its check.
- T-97 (the Keeper's first runs, Sonnet): its blocker (the Keeper's first two runs) is met once this run ends; left in Later for you to move.

## For the Developer

The toughest builds, marked by the Inventor (INVENTOR.md task 4), toughest and most valuable first; one line each
pointing to its task, with why it matters. The Developer (DEVELOPER.md) takes the top one that isn't blocked.
- **Sentiment in the engine (Researcher, K-mass-003):** a condition/indicator that reads results/data/sentiment.csv (CNN index, its 7 parts, crypto index; point-in-time, no lookahead) so a formation can say "fear index < 25"; the test would show whether US500/NAS100/BTCUSD rise over the next 20 days more often after extreme fear than on random days.
- **Direction 9 part 2:** one comparison page (results/): each long-only drift strategy against holding its symbol
  (results/data/baselines.csv), each day-trading one against its random entries: decides how the gold candidates count.

## Inventions

The Inventor's current work (INVENTOR.md, tasks 2 and 3): each idea with its hypothesis and mechanism, its test,
what would prove or kill it, then `· <date>: <what was done, what's left>`; a strategy that works in every period is
marked `works:`. A family still being worked on has `# iterating: <why>` on its control/portfolio.yaml line.

1. **works: supertrend_ema200_trend.** v7 (v4's 3-ATR stop, break-even 2R) trades. v3 (held to the H4 flip), v5 (D1 Supertrend: 10Y +148.9R)
   and v6 (EMA 200 slope: +187.0R vs v4 +223.3R) lost. **Lesson: no entry filter helps; every flip in the trend earns.**
   · 2026-10-12: **v7** = v4 + break-even at 2R: switched by the Lab (10Y +224.7R vs +223.3R: a tiny gain, same trades).
   · 2026-10-13: job **supertrend-v7-new-markets** (8 markets, H1/H4): the 2026-10-07 copies carried the 5-ATR stop.
2. **works: index_orb.** v2 (skips opening bars under 0.08 daily ATR) trades; cost-fragile (break-even ~2-3 points).
   No filter can raise its total (every tested filter cut earning trades): change exits and stops. v3 (stop 0.1 ATR
   beyond the bar) dead: 10Y +238.1R vs +259.9R, the wider stop costs more than the sweeps. Next (one per version): a
   later, calmer entry; the premarket trend. · 2026-10-13: **v4** = v2 + break-even at 3R (a day that reverses from 3R
   gives back 4R; kill: lower score, the big days retest the open).
7. **candidate, the drift: xauusd_h4_donchian** (harvested; long gold above the EMA 200 on an H4 20-bar high, 2 ATR
   stop, 2R). v2 (D1 Supertrend), v3 (trend exit) below v1; no new market (donchian-new-markets). **Timing placebo: the
   10Y edge is the drift above the EMA 200 (p 0.14), not the breakout.** v5 (break-even 1R) above v1 on 3Y (score 3.68
   vs 3.34) and 10Y (2.05 vs 1.69), below on 5Y (2.58 vs 2.71): no switch. Its home is direction 9.
6. **Levels** (2026-10-06): v1 levels and breaks of structure beat random bars nowhere; left: the lifecycle (direction 3).
8. **The archive watch:** families that earn on 3Y and lost over 10Y (gold and NAS100 trends 2023-26): left to the rule.
9. **works (all four periods positive): golden_master** (harvested 2026-10-10; XAUUSD H1 MACD-below-zero pullback above
   the EMA 200, long only): 10Y +26.3R on 429 (+0.06 ±0.13), 3Y +0.31 ±0.24, 5Y +0.21 ±0.18; the climb found nothing.
   v2 (H4 EMA 200) higher on 5Y, 10Y (+38.1R) but lower on 3Y: not a switch; v3 (07-20 UTC) lower everywhere. Direction
   placebo weak (p 0.06/0.09), timing strong (p 0.002/0.001): the entries are good, the exits waste them. v1-v3 never ran
   the source's break-even (`breakeven:`). · 2026-10-11: **v4** = v1 + `break_even` at 1.5R (the source's rule). · 2026-10-12:
   v4 scores above v1 on 3Y (2.42 vs 2.10), 5Y (2.01 vs 1.86), 10Y (0.80 vs 0.78): the break-even was the waste; **v5** = v4 +
   a 2-ATR trail from 2R. · 2026-10-13: v5 below v4 everywhere (10Y score 0.34 vs 0.80): the trail cuts the 3R runs, v4's
   exits stay. **v6** = v4 + the H4 Supertrend agreeing (the proven kind); job **golden-master-new-markets** (XAGUSD, NAS100,
   US500, GER40 H1; XAUUSD H4).
10. **promising: crypto_donchian_trend** (harvested; BTCUSD, ETHUSD H4, the D1 20-day breakout): v2 (the paper's mid exit)
   10Y +0.54 ±0.39 on 126, < 100 trades on 3Y/5Y; v3 (10-day) worse. Two coins can't reach 100: waits for a wider idea.
12. **works: ger40_h1_dual_ma_long_trend** (proven 2026-10-12, above). **Mechanism:** the trend at the cash close: the
   day's institutional flow is done, close imbalances and the next morning's buying lift a market already rising
   (Lou, Polk & Skouras 2019); its timing placebo (any day at 17:00: +0.01R) and the archived nas100_overnight_drift
   (no trend filter: 10Y -0.02R) say the trend condition is the edge, not the overnight hold. Its fixed 67/185-point
   bracket was ~0.45/1.2 daily ATR in 2016 and ~0.25/0.7 in 2025 (the Manager's fragility question). · 2026-10-12:
   **v2** the bracket in daily ATR (0.3 / 0.85; kill: well below v1 = one lucky size); **v3** out at 10:00 the next
   day (where it earns: overnight or the next session); jobs **ger40-dual-ma-other-indices** (v2 on UK100, US500,
   NAS100, JP225) and **ger40-dual-ma-timeframes** (v1 on M30, M15: the moment or the H1 span); **us_close_trend_long
   v1** (the mechanism at the 16:00 New York close). · 2026-10-13: v2 10Y +0.08 (score 2.00 vs 2.76), v3 below on every
   period: v1's bracket and the whole next day are right. Other indices fail (UK100 10Y -0.18, JP225 -0.09, US500 -0.04,
   NAS100 +0.02), M30/M15 weaker (10Y +0.04/+0.07), us_close_trend_long dead (10Y -0.13 on 2,102): **GER40-only, H1**.
   **v4** = v1 + the D1 Supertrend agreeing; **v5** = v1 held up to two days; job **ger40-dual-ma-target-sweep** (120-400).
13. **ger40_four_ema_long** (harvested, with the Inventor): v1 ran with a stop at the price 350 (`price: $sl_points`),
   +0.00R on 2,910: broken, not failed. · 2026-10-12: validate warns W_PRICE_CONSTANT, the intake refuses it; **v2** =
   the source's 350-point stop (kill: 10Y at or below 0). · 2026-10-13: v2 above 0 in every period but thin (10Y +0.008
   ±0.008 on 2,910, 3Y +0.026): the 350-point stop is far from where trades end; next: an ATR stop.
14. **keltner_breakout** (harvested 2026-10-12; long on a close above the upper Keltner band, out below its mid-line):
   3Y +0.07 ±0.06 on 1,641, 10Y +0.03 ±0.03 on 4,926: many trades, a thin edge. · 2026-10-13: **v2** = v1 + the D1
   Supertrend agreeing, **v3** = v1 with a 1.5-ATR stop (supertrend v4's lesson: the signal exit keeps the winners).
15. **Other cash opens for index_orb's rule** (direction 5, 2026-10-13): **jp225_orb v1** (Tokyo 09:00: Nikkei futures
   trade all night, a big overnight imbalance like NAS100's) and **london_open_orb v1** (08:00 London: UK100, EURUSD,
   GBPUSD; the opening bar's own direction, not the Asian-range break that failed). Kill: 10Y at or below 0.

## Waiting for the Lab

- The 9 new symbols' M1 history (US500, GER40, XAGUSD done; AUDUSD, USDCAD, ETHUSD, XRPUSD, SOLUSD, XMRUSD) →
  then the held backfill cells and the widened formations (`*_wide`) on every symbol, by themselves.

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

- 2026-10-13 · Direction 8 part 4: discovery scans on the 16 Formationer symbols, H1/H4, paced by verdicts; results/formations/discover/INDEX.md.
- 2026-10-13 · SINCE.md flags a version whose backfill equals its parent's to the cent (the change didn't bite).
- 2026-10-13 · Dead: bb_rsi_mean_reversion_h4 v2 (10Y +0.01R on 1,319), rsi_trend_pullback v2 (10Y -0.03R), us_close_trend_long.
- 2026-10-12 · Direction 9 part 1, the long-term baselines: results/BASELINES.md (hold and two long-only trend rules per
  symbol on 3Y/5Y/10Y after costs and swaps, on the swing score), weekly in the knowledge lane.
- 2026-10-11 · validate refuses `close:` keys the engine never read; the intake renames them (12 strategies had run without).
- 2026-10-12 · The meta-label filter (T-79): no help on either winner. 2026-10-10 · The timing placebo (A-32).
- 2026-10-07 and older: supertrend v2 over v1; the proven rules don't carry to other markets; the backfill holds
  downloading symbols; the evolver's plateau score and CPCV; the Formationer fixed; the random-direction placebo.
- 2026-10-05 · Cost stress for research jobs (audit A-25): `costs:` in a job file, never cheaper than the model.
