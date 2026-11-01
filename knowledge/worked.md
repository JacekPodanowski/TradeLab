# Worked: what our tests proved

**Read this first whenever you work on strategies** (CLAUDE.md). It holds **only what our own tests proved after
costs** (the rule: knowledge/README.md), so everything here can be built on: the improvements that worked, then the
proven rules. Nothing else belongs here: the rules still under test wait in [under_test.md](under_test.md)
(`tradelab knowledge check` lists their tests' state), and what failed is one line each in [failed.md](failed.md):
read it before you try an idea, so nothing is tried twice without a new reason. (Until 2026-10-12 this file was
compendium.md; the compendium is now the Researcher's report, "The Nature of Money", built on this file.)

## Improvements that worked

Every time a better version replaced the older one (CLAUDE.md task F: better on 3Y, 5Y and 10Y, its placebo and
3× slippage tests passed), one entry: what changed, the numbers before and after (the analyzer's), and **why it
worked**: the mechanism, so the next improvement builds on it (owner, 2026-10-07). Newest first. The Executor writes
the entry when it switches versions; the Inventor reads this section before it evolves any strategy.

#### keltner_d1_trend v7 over v2 · 2026-11-01
- **What changed:** close.stop_loss: price: kc_d.mid (the daily mid-line) -> price: close - $sl_datr * atr_d (1.0 daily ATR)
- **Before -> after (R a trade, after costs):** 3Y +0.31 -> +0.59 [+0.16] on 207; 5Y +0.29 -> +0.50 [+0.18] on 319; 10Y +0.12 [-0.01] on 539 -> +0.26 [+0.05] on 602. Placebo p 0.002 / 0.001, timing p 0.001 / 0.001; 3x slippage 10Y +0.226; 6 months +13.2R on 29 (pass); gate keep.
- **The rule's numbers (swing score, T-120):** 3Y 1.82 -> 2.23, 5Y 2.22 -> 2.53, 10Y 1.48 -> 2.06
- **Why it worked:** a daily band break that falls back a full daily ATR has failed; waiting for the mid-line (about 1.5 ATR away) cost a third more on each such loser, while the winners run far past the mid-line and still exit there. The stop only cuts the failed breaks, the trend exit is unchanged. Same kind of change as supertrend v4 (stop 5 -> 3 ATR, trend exit unchanged).
- **Lesson:** (second time) a tighter stop with the trend exit unchanged works on a slow breakout. The 1.0 ATR was chosen once (ledger): its neighbours are tested by control/jobs/keltner-d1-v7-stop-sweep.yaml. Dropping the losing index tracks (10Y NAS100 -0.08, GER40 -0.11, US500 -0.16) would be selection: refused.
- **Built by:** lab (Inventor, 2026-10-31); read by the Executor, 2026-11-01.

#### ger40_four_ema_long v2 over v1 · 2026-10-26
- **What changed:** close.stop_loss: price: $sl_points (a fixed price level) → pips: $sl_points (350 points)
- **Before → after (R a trade, after costs):** 3Y +0.00 ±0.00 → +0.03 ±0.01; 5Y +0.00 ±0.00 → +0.02 ±0.01; 10Y +0.00 ±0.00 on 2,910 trades → +0.01 ±0.01 on 2,910 (10Y total +0.4R → +24.3R). Placebo p 0.001 (5Y) / 0.001 (10Y); at 3× slippage 5Y +18.4R, 10Y +7.6R.
- **The rule's numbers (swing score, T-120):** 3Y score 2.80→2.77, 5Y score 2.23→2.33, 10Y score 1.03→1.71, 10Y gain +1.53 se
- **Why it worked:** v1's stop was read as a price level, so its risk unit (1R) was a few price units and every trade came out near 0.000R (10Y +0.0001R/tr on 2,910); the entries were not the problem. Giving the stop as 350 points made 1R the real GER40 risk, and the same 2,910 trades now show their true size: 10Y +0.008R/tr, 3Y +0.026 and 1Y +0.046 (the analyzer's cells). The score gain on 10Y (1.03 to 1.71) is the R scale becoming real, not a better filter; 3Y is flat (2.80 vs 2.77). Still thin: +0.01R/tr is far under the round trip's break-even margin.
- **Lesson:** a stop given as a price level instead of points or ATR makes R meaningless. Read an R a trade near 0.000 on thousands of trades as a units error before a verdict on the rule. The family stays under test; one change with one cause would be a different stop distance or a filter, not more of this.
- **Built by:** lab; switched by the Lab, by the rule (CLAUDE.md task F), 2026-10-26.

#### tokyo_fix_gotobi v5 over v1 · 2026-10-20
- **What changed:** params.stop_pips: 20 → 30
- **Before → after (R a trade, after costs):** 3Y +0.179 ±0.051 → +0.130 ±0.034; 5Y +0.166 ±0.036 → +0.116 ±0.024; 10Y +0.078 ±0.023 → +0.059 ±0.015 on 1,629 trades (R is in units of the stop, so a wider stop shows fewer R a trade). Direction placebo p 0.001 (5Y) / 0.001 (10Y); at 3× slippage 5Y +66.4R, 10Y +40.5R. The timing placebo is empty by design (p 1.000: the calendar and the fix time are the timing, v5 trades the same 1,629 moments as the anytime entry).
- **The rule's numbers (swing score, T-120):** 3Y score 3.33→3.63, 5Y score 4.41→4.60, 10Y score 3.35→3.79 (the 10Y paired gain was not read here: the daily series stay on the VPS)
- **Why it worked:** a 20-pip stop sat inside the noise of the fix's first minutes (the stop sweep, results/jobs/tokyo-fix-stop-sweep.md: 10Y +0.116 at 10 pips to +0.067 at 25, the stop catching spikes the price then reversed); 30 pips is still well under the 25-minute range, so the loser stays a loser but fewer winners are stopped, and the daily swing falls more than the total. **Lesson:** the edge is the first minutes of a flow trade; give it room to breathe before tuning anything else (the stop sweep ends here: wider stops add fewer trades' worth). Pinned by the Executor on the demo, 2026-10-20 (day plan bet 1), after the Lab had left it waiting since 10-16 on the empty timing test.
- **Built by:** lab; pinned by the Executor, 2026-10-20.

#### xauusd_h4_donchian v8 over v6 · 2026-10-19
- **What changed:** params.target_r: 2.0 → 1.5
- **Before → after (R a trade, after costs):** 3Y +0.51 ±0.24 → +0.51 ±0.19; 5Y +0.40 ±0.21 → +0.51 ±0.18; 10Y +0.19 ±0.16 on 215 trades → +0.34 ±0.15 on 189 (10Y total +41.8R → +64.7R). Placebo p 0.001 (5Y) / 0.001 (10Y); at 3× slippage 5Y +58.2R, 10Y +62.7R.
- **The rule's numbers (swing score, T-120):** 3Y score 3.34→4.25, 5Y score 3.07→4.26, 10Y score 2.00→3.74, 10Y gain +1.72 se
- **Why it worked:** in a strong gold year the legs come fast and often stall at 1.5-2R: a 1.5R target banks them before the fall-back, so more trades finish as wins (10Y total +41.8R → +64.7R, R a trade +0.19 → +0.34) while the swing falls less than the total rises (10Y score 2.00 → 3.74; the same sweep scored 4.25 / 4.26 / 3.74 against 2.0R's 3.61 / 3.40 / 2.69). The trade count fell (215 → 189) because v7's year-strength gate came with the chain. **Lesson:** gold's break is a timing entry in a year that moved; after the gate, the exit is where the next gain was (it matched breakout_ema v4's 1.5R); the next one is the entry or the market, not a further target.
- **Built by:** lab; switched by the Lab, by the rule (CLAUDE.md task F), 2026-10-19.

#### supertrend_ema200_trend v7 over v4 · 2026-10-12
- **What changed:** close.break_even: none → at_r: $be_at_r (2.0), lock 0.05R
- **Before → after (R a trade, after costs):** 3Y +0.21 ±0.14 → +0.21 ±0.14; 5Y +0.14 ±0.11 → +0.14 ±0.11; 10Y +0.17 ±0.09 on 1,312 trades → +0.17 ±0.09 on 1,312 (10Y total +223.3R → +224.7R). Placebo p 0.015 (5Y) / 0.001 (10Y); at 3× slippage 5Y +91.8R, 10Y +178.6R.
- **The rule's numbers (swing score, T-120):** 3Y score 2.55→2.57, 5Y score 2.12→2.13, 10Y score 2.86→2.87, 10Y gain +3.01 se
- **Why it worked:** a break-even at 2R (locking 0.05R) touches only the rare trades that run 2R and then fall back to entry: the trade count stays 1,312 and the 10Y total moves +223.3R → +224.7R (+1.4R), so it removed a few full-stop losses after a big open profit and changed nothing else. It wins the swing score by a small margin (+3.01 se on 10Y), not by new edge. **Lesson:** v4's 3-ATR stop already did the work; further exit tweaks on this family are near noise, the next gain must come from the entry or a filter (which trades are taken), not from the exit.
- **Built by:** lab; switched by the Lab, by the rule (CLAUDE.md task F), 2026-10-12.

#### supertrend_ema200_trend v4 over v3 · 2026-10-09
- **What changed:** params.sl_atr: 5.0 → 3.0
- **Before → after (R a trade, after costs):** 3Y +0.11 ±0.14 → +0.21 ±0.14; 5Y +0.10 ±0.12 → +0.14 ±0.11; 10Y +0.07 ±0.09 on 882 trades → +0.17 ±0.09 on 1,312 (10Y total +65.0R → +223.3R). Placebo p 0.015 (5Y) / 0.001 (10Y); at 3× slippage 5Y +91.1R, 10Y +177.1R.
- **Why it worked:** a 3 ATR stop instead of 5 cuts the loss on every failed flip by 40% while the winners (trend rides, exited by the Supertrend flip) are unchanged, so the same signals pay more per trade; the analyzer shows trades rising 882 → 1,312 on 10Y (a closer stop frees the track to re-enter sooner) and the 10Y total +65R → +223R, with the interval still above 0 at 3× slippage (+0.135 ±0.090). **Lesson:** on a trend-flip strategy the stop is the first parameter to tighten, and a tighter stop is paid for only where the trend exit does the profit-taking; test it with the placebo and 3× slippage as here.
- **Built by:** evolver; switched by the Lab, by the rule (CLAUDE.md task F), 2026-10-09.

#### index_orb v2 over v1 · 2026-10-09
- **What changed:** filters.orb_range: none → orb.size >= $min_range_atr * atr_d (0.08)
- **Before → after (R a trade, after costs):** 3Y +0.12 ±0.16 → +0.13 ±0.16; 5Y +0.14 ±0.12 → +0.15 ±0.12; 10Y +0.15 ±0.09 on 1,687 trades → +0.16 ±0.09 on 1,676 (10Y total +252.5R → +260.6R). Placebo p 0.012 (5Y) / 0.001 (10Y); at 3× slippage 5Y +89.9R, 10Y +109.3R.
- **Why it worked:** the filter removes the narrowest opening ranges (under 0.08 of the day's ATR), where a breakout is most often noise and slippage costs the most (the Inventor's reading, review.md 2026-10-07). The analyzer's totals show what it cut: the 10Y total rose by 8.1R (+252.5R → +260.6R) with 11 trades fewer. **Lesson:** a minimum-size filter on the opening range helps index_orb; the next filter must pass the same placebo and 3× slippage tests.
- **Built by:** lab; switched by the Lab, by the rule (CLAUDE.md task F), 2026-10-09.

#### supertrend_ema200_trend v2 over v1 · 2026-10-07
- **What changed (one change):** an H1 Supertrend flip is taken only when the H4 Supertrend points the same way
  (`... and st.dir@H4 == 1`, the mirror for shorts); the H4 track unchanged; no symbol or track dropped.
- **Before → after (R a trade, after costs):** 3Y +0.09 ±0.07 → +0.11 ±0.08; 5Y +0.04 ±0.05 → +0.08 ±0.07; 10Y
  +0.04 ±0.05 on 1,754 trades → +0.09 ±0.06 on 1,312 (10Y total +69.6R → +114.7R). v2's interval stays above 0
  from 3Y on; v1's never did. Placebo p 0.011 (5Y) / 0.001 (10Y); at 3× slippage 10Y +0.054R.
- **Why it worked:** the direction was already real (v1's flipped trades lost −0.13R a trade on 10Y), but on H1
  most flips against the H4 trend are counter-trend wiggles that flip back within hours, so they pay the round
  trip for nothing. Requiring the higher timeframe to agree removed ~440 trades that lost on balance (the 10Y
  totals: −45R between them) and kept the starts of real legs. **Lesson:** a trend signal on a low timeframe gets
  better when the next timeframe up must agree; fewer, larger trades also make the strategy less cost-sensitive.
- **Built by:** the Inventor (its hypothesis in the version's `lineage.evidence`); switched by the owner's
  decision, 2026-10-07.

## Proven

### K-trends-003 · The 5-minute opening-range breakout is real on US index ETFs, but thin after costs
**Rule:** Trading in the direction of the first 5-minute bar at the New York open, stop at its other end, target 10R, earned large returns on QQQ; an independent replication found it falls to about break-even at 2 cents per share of slippage, and one filter's gain came mostly from a single year (2022).
**Applies to:** NAS100 at the New York open, M5.
**Source:** Zarattini, C. & Aziz, A. (2023), Can Day Trading Really Be Profitable?, SSRN 4416622; replication with a cost test: github.com/giovannibrusco/zarattini-2023-orb-qqq (practitioner, not reviewed by us).
**Evidence:** paper plus practitioner replication; proven by us (below)
**Use:** index_orb trades it. Distrust any filter whose gain sits in one year. NAS100 only: the same rule on gold, oil, bitcoin, US500 and GER40 opens failed (us500_orb and ger40_orb 10Y −0.08R and −0.02R; us_open_orb on XAUUSD/XTIUSD/BTCUSD).
**Tested by:** strategy index_orb (NAS100 M15 opening-range breakout): 5Y +0.14R a trade ±0.12 on 868 trades, 10Y +0.15R ±0.09 on 1,687, after costs v2 (results/BACKFILL.md, 2026-10-02). The event study of nas100_orb_breakout (1-ATR stop, M5) was rejected: the edge needs index_orb's exits. Holdout exam not run yet. **Cost risk (audit A-25, 2026-10-06):** at 7 points of NAS100 slippage a fill (the model's 0.5) it loses: 5Y −0.13R ±0.105 on 868, 10Y −0.29R ±0.07 on 1,687 (results/jobs/index-orb-slippage-7.md); jobs at 2, 3 and 5 points find its break-even. **Placebo (audit A-26, 2026-10-06):** does its direction beat a random direction at the same moments? control/jobs/placebo-orb.yaml (5Y, 10Y); a gold NY ORB failed exactly this test (K-gold-003). **Passed 2026-10-06:** p 0.018 on 5Y, p 0.001 on 10Y (results/jobs/placebo-orb.md): its direction beats a coin, so the edge is the first bar's direction, not only the open's timing. **Break-even (2026-10-06 06:07):** 10Y +0.02R ±0.085 at 2 points, −0.06R at 3, −0.18R at 5: proven only below ~1-2 points a fill; the Trader's real fills decide (T-53).
**Result (strategy index_orb, 2026-10-27):** v1 1Y +0.104 ±0.245R/tr, 172 trades; 3Y +0.118 ±0.156R/tr, 514 trades; 5Y +0.144 ±0.122R/tr, 868 trades; 10Y +0.149 ±0.090R/tr, 1687 trades · v2 1Y +0.117 ±0.247R/tr, 170 trades; 3Y +0.130 ±0.157R/tr, 508 trades; 5Y +0.154 ±0.123R/tr, 860 trades; 10Y +0.155 ±0.091R/tr, 1676 trades · v3 1Y +0.146 ±0.249R/tr, 170 trades; 3Y +0.131 ±0.153R/tr, 508 trades; 5Y +0.143 ±0.119R/tr, 860 trades; 10Y +0.142 ±0.088R/tr, 1675 trades · v4 1Y +0.085 ±0.229R/tr, 170 trades; 3Y +0.112 ±0.152R/tr, 508 trades; 5Y +0.150 ±0.120R/tr, 860 trades; 10Y +0.153 ±0.089R/tr, 1676 trades · v5 1Y +0.077 ±0.263R/tr, 132 trades; 3Y +0.155 ±0.171R/tr, 428 trades; 5Y +0.192 ±0.143R/tr, 628 trades; 10Y +0.222 ±0.114R/tr, 1116 trades · v6 1Y +0.477 ±0.407R/tr, 76 trades n<100; 3Y +0.349 ±0.234R/tr, 257 trades; 5Y +0.319 ±0.184R/tr, 400 trades; 10Y +0.325 ±0.146R/tr, 706 trades · v7 1Y +0.828 ±0.540R/tr, 50 trades n<100; 3Y +0.686 ±0.328R/tr, 160 trades; 5Y +0.602 ±0.254R/tr, 261 trades; 10Y +0.458 ±0.190R/tr, 464 trades → results/BACKFILL.md
**Result (job placebo-orb, 2026-10-06):** index_orb@v1 5Y: beats the placebo (p 0.018, 866 signals); index_orb@v1 10Y: beats the placebo (p 0.001, 1683 signals); nas100_orb_retrace@v1 5Y: no better than a random direction (p 0.203, 308 signals); nas100_orb_retrace@v1 10Y: no better than a random direction (p 0.722, 518 signals) → results/jobs/placebo-orb.md

### K-indices-005 · The DAX in an H1 uptrend rises from its cash close
**Rule:** Long GER40 at the H1 close of 17:00 Berlin (the Xetra close auction) when the close is above SMA 185 and SMA 16 on H1, a 67-point stop and 185-point target, held up to a day; one trade a day.
**Applies to:** ger40_h1_dual_ma_long_trend (GER40 H1); other indices and the US close under test (control/jobs/ger40-dual-ma-other-indices.yaml, us_close_trend_long).
**Source:** ProRealCode, "DAX40 H1 Long Trend System" (harvested 2026-10-11); the mechanism (trend profits come overnight) Lou, Polk & Skouras 2019.
**Evidence:** our backfill, placebo and stress tests; proven by us (below). The overnight hold alone is no edge (K-indices-001: nas100_overnight_drift; this rule's own timing placebo: any day at 17:00 earns +0.01R): the uptrend condition is.
**Use:** the third proven strategy (2026-10-12); the owner decides the demo (TODO.md → For you). Its fixed-point bracket was ~0.45 daily ATR in 2016 and ~0.25 in 2025: v2 (in daily ATR) tests whether the edge needs that size.
**Tested by:** strategy ger40_h1_dual_ma_long_trend (results/BACKFILL.md; results/jobs/auto-placebo-ger40_h1_dual_ma_long_trend-v1.md, auto-stress-…).
**Result (strategy ger40_h1_dual_ma_long_trend, 2026-10-26):** v1 1Y +0.153 ±0.262R/tr, 89 trades n<100; 3Y +0.256 ±0.132R/tr, 283 trades; 5Y +0.150 ±0.098R/tr, 477 trades; 10Y +0.108 ±0.066R/tr, 950 trades · v2 1Y +0.131 ±0.224R/tr, 89 trades n<100; 3Y +0.248 ±0.131R/tr, 283 trades; 5Y +0.151 ±0.098R/tr, 477 trades; 10Y +0.081 ±0.068R/tr, 950 trades · v3 1Y +0.174 ±0.238R/tr, 89 trades n<100; 3Y +0.173 ±0.110R/tr, 283 trades; 5Y +0.100 ±0.081R/tr, 477 trades; 10Y +0.085 ±0.055R/tr, 950 trades · v4 1Y +0.066 ±0.370R/tr, 42 trades n<100; 3Y +0.185 ±0.161R/tr, 173 trades; 5Y +0.054 ±0.123R/tr, 271 trades; 10Y +0.077 ±0.080R/tr, 577 trades · v5 1Y +0.212 ±0.288R/tr, 83 trades n<100; 3Y +0.317 ±0.163R/tr, 241 trades; 5Y +0.184 ±0.120R/tr, 405 trades; 10Y +0.117 ±0.083R/tr, 790 trades · v6 1Y +0.250 ±0.301R/tr, 89 trades n<100; 3Y +0.312 ±0.147R/tr, 283 trades; 5Y +0.192 ±0.108R/tr, 477 trades; 10Y +0.126 ±0.071R/tr, 950 trades · v7 1Y +0.250 ±0.301R/tr, 89 trades n<100; 3Y +0.312 ±0.147R/tr, 283 trades; 5Y +0.284 ±0.142R/tr, 300 trades; 10Y +0.144 ±0.085R/tr, 642 trades → results/BACKFILL.md
**Result (strategy ger40_h1_dual_ma_long_trend v1, 2026-10-12, Inventor):** 3Y +0.26 ±0.13R/tr on 283 trades; 5Y +0.15 ±0.10 on 477; 10Y +0.11 ±0.07 on 950 (every 90% interval above 0, after costs). Direction placebo p 0.001 (5Y, 10Y); timing placebo p 0.012 (5Y) / 0.002 (10Y); 3× slippage 5Y +0.116, 10Y +0.074: proven under knowledge/README.md (one-sided, so the timing placebo is required: passed).

### K-gold-003 · Gold's New York opening-range breakout has no direction edge
**Kind:** negative (what not to trade: the test failing proves it)
**Rule:** Trading XAUUSD in the direction of a break of its first New York half hour (13:30-14:00 UTC, stop at the range's other side, 2R) does no better than the same trades in a random direction: the breakout's timing catches volatility, its direction carries nothing.
**Applies to:** XAUUSD, M5, the New York cash open.
**Source:** Validated Research Team (2026-06-19), Opening Range Breakout (XAUUSD) Backtest: 2/11 Gates, validatedstrategies.com/strategy/ORB (Dukascopy M5 2017-2026, 2,390 trades, PF 0.934 at $0.40 round trip; real PF below the 95th percentile of 200 random-direction runs: 11.5% of them beat it; retired); walkforwardhq.com/orb (47.5M ORB variants, 7 markets incl. gold: none beats a coin-flip placebo after multiple-testing correction; not read by us). Free inbox 2026-10-06, the first source checked.
**Evidence:** practitioner
**Tested by:** strategy us_open_orb (its XAUUSD track, backfill) and its random-direction placebo, control/jobs/placebo-others.yaml
**Result (strategy us_open_orb, 2026-10-06):** v1 1Y -0.109 ±0.201R/tr, 365 trades; 3Y -0.134 ±0.111R/tr, 1103 trades; 5Y -0.141 ±0.084R/tr, 1773 trades; 10Y -0.196 ±0.064R/tr, 2883 trades → results/BACKFILL.md
**Result (job placebo-others, 2026-10-06):** us_open_orb@v1 5Y: no better than a random direction (p 0.734, 1773 signals); xtiusd_pit_orb@v1 5Y: no better than a random direction (p 0.255, 721 signals); london_breakout_au@v1 5Y: no better than a random direction (p 0.841, 1057 signals); xauusd_asia_drift@v1 5Y: beats the placebo (p 0.006, 1286 signals) → results/jobs/placebo-others.md
**Use:** what not to trade: no filter or sweep rescues an archetype that fails its placebo (the source's pre-registered rule); index_orb on NAS100 faces the same test (control/jobs/placebo-orb.yaml).
**Confirmed (2026-10-06):** our us_open_orb (index_orb's rules on XAUUSD, XTIUSD, BTCUSD) lost (5Y -0.14R/tr ±0.08 on 1,773) and was no better than a random direction (placebo p 0.73); archived. Only NAS100's open carries a direction (K-trends-003).

### K-fx-001 · Selling JPY pairs into the Tokyo 09:55 fix on gotobi days earns, thinly
**Rule:** Short USDJPY, EURJPY, GBPJPY at the 09:55 JST Tokyo fix on gotobi days (5th/10th/15th/20th/25th, rolled back to the previous business day, and the last business day of the month), exit 25 minutes later; 20-pip stop, no target.
**Applies to:** tokyo_fix_gotobi (M5); GBPJPY loses on 10Y (-0.028R/tr), USDJPY and EURJPY carry it.
**Source:** 1kpips kurosawa-trading-systems, TokyoFix (harvested 2026-10-13); the mechanism: importers' dollar buying for settlement at the fix.
**Evidence:** our backfill, placebo and stress tests (below).
**Use:** the fifth proven strategy (Manager, 2026-10-15); on the demo. Thin: 10Y +0.078R a trade, 3x slippage 10Y +0.026 ±0.023 (the edge is the first minutes of a 25-minute hold, so slippage eats it fast). The timing placebo is empty by design (the calendar filters are the timing).
**Tested by:** strategy tokyo_fix_gotobi (results/BACKFILL.md; results/jobs/auto-placebo-tokyo_fix_gotobi-v1.md, auto-stress-…).
**Result (strategy tokyo_fix_gotobi, 2026-10-27):** v1 1Y +0.259 ±0.090R/tr, 162 trades; 3Y +0.179 ±0.051R/tr, 492 trades; 5Y +0.166 ±0.036R/tr, 813 trades; 10Y +0.078 ±0.023R/tr, 1629 trades · v2 1Y +0.098 ±0.080R/tr, 213 trades; 3Y +0.132 ±0.045R/tr, 639 trades; 5Y +0.140 ±0.033R/tr, 1071 trades; 10Y +0.137 ±0.105R/tr, 2139 trades · v3 1Y +0.262 ±0.084R/tr, 174 trades; 3Y +0.177 ±0.048R/tr, 531 trades; 5Y +0.159 ±0.035R/tr, 873 trades; 10Y +0.077 ±0.022R/tr, 1755 trades · v4 1Y +0.127 ±0.090R/tr, 162 trades; 3Y +0.137 ±0.058R/tr, 492 trades; 5Y +0.127 ±0.042R/tr, 813 trades; 10Y +0.066 ±0.027R/tr, 1629 trades · v5 1Y +0.178 ±0.060R/tr, 162 trades; 3Y +0.130 ±0.034R/tr, 492 trades; 5Y +0.116 ±0.024R/tr, 813 trades; 10Y +0.059 ±0.015R/tr, 1629 trades → results/BACKFILL.md
**2026-10-22:** the other weekdays lose (v7: 10Y -0.04R/tr ±0.01 on 6,141; every weekday, v6: -0.02 on 7,770): the gotobi settlement is the edge, not the daily fix.
**Result (strategy tokyo_fix_gotobi v1, 2026-10-15, Manager):** 3Y +0.26 ±0.09R/tr on 162 trades; 5Y +0.17 ±0.04 on 813; 10Y +0.08 ±0.02 on 1,629 (every 90% interval above 0 after costs). Direction placebo p 0.001 (5Y, 10Y); flipped -0.29R/tr on 10Y; 3x slippage 5Y +0.112, 10Y +0.026: proven under knowledge/README.md.

### K-gold-004 · Gold's Thursday-close long beats the other weekdays
**Rule:** Go long gold at the Thursday US close and hold about 24 hours (gold_friday_calendar_long v3: an expanding-volatility week is skipped).
**Applies to:** gold_friday_calendar_long v3 (XAUUSD). **One bet** with the gold breakouts in the Book; its marginal test is +0.06 (fail), so it counts but stays off the demo.
**Source:** harvested gold-session-and-calendar-rules-after-costs#1 (2026-10-13).
**Evidence:** v3 3Y +0.16 ±0.12 on 108, 5Y +0.11 ±0.09 on 184, 10Y +0.09 ±0.06 on 358; placebo p 0.018 / 0.001; 3x slippage 10Y +0.075; gate keep. The weekday control (v4, the same hold from Monday to Wednesday): 3Y +0.083 on 301, 5Y +0.039 on 502, 10Y -0.001 [-0.036, +0.034] on 999.
**Use:** the eighth working strategy (Inventor's count, 2026-10-31; Executor, 2026-10-31). The day matters: the same hold on other weekdays earns nothing, so the edge is the Thursday-to-Friday move and not gold's drift.
**Tested by:** strategy gold_friday_calendar_long v3 and v4 (results/BACKFILL.md, results/jobs/auto-placebo-gold_friday_calendar_long-v3.md).
**Result (strategy gold_friday_calendar_long, 2026-10-29):** v1 1Y +0.096 ±0.161R/tr, 49 trades n<100; 3Y +0.085 ±0.098R/tr, 151 trades; 5Y +0.061 ±0.074R/tr, 254 trades; 10Y +0.058 ±0.051R/tr, 507 trades · v2 1Y +0.096 ±0.161R/tr, 49 trades n<100; 3Y +0.097 ±0.110R/tr, 130 trades; 5Y +0.086 ±0.105R/tr, 138 trades; 10Y +0.058 ±0.074R/tr, 234 trades · v3 1Y +0.198 ±0.183R/tr, 36 trades n<100; 3Y +0.160 ±0.123R/tr, 108 trades; 5Y +0.109 ±0.093R/tr, 184 trades; 10Y +0.087 ±0.062R/tr, 358 trades → results/BACKFILL.md

### K-trends-016 - A slow daily Keltner breakout with a 1-daily-ATR stop is a working strategy
**Rule:** Buy an H4 close above the daily Keltner band (20, 2 ATR), stop 1 daily ATR below, out at the daily mid-line (keltner_d1_trend v7).
**Applies to:** keltner_d1_trend v7 on BTCUSD, ETHUSD, XAUUSD, XAGUSD, USDJPY carry it; the three indices lose over 10Y (kept: dropping them is selection). Its own cluster in the Book, marginal +0.41 se: off the demo, counted.
**Source:** invented by the Inventor (direction 2, 2026-10-15); the trend funds' daily systems.
**Evidence:** 3Y +0.59 [+0.16] on 207, 5Y +0.50 [+0.18] on 319, 10Y +0.26 [+0.05] on 602; placebo p 0.002 / 0.001, timing p 0.001 / 0.001; 3x slippage 10Y +0.226; 6 months +13.2R on 29; gate keep.
**Use:** the ninth working strategy (Inventor's count, 2026-11-01). Build slow breakouts the same way: tighter stop, trend exit unchanged.
**Tested by:** strategy keltner_d1_trend v7 (results/BACKFILL.md, results/jobs/auto-placebo-keltner_d1_trend-v7.md, auto-stress-keltner_d1_trend-v7.md); stop neighbours: job keltner-d1-v7-stop-sweep.

### K-trends-015 · A breakout needs a year that moved: the Keltner band break and the gold H4 breakouts
**Rule:** Go long on a close above the upper Keltner band (out when price falls below its mid-line, a 1.5-ATR stop; keltner_breakout v3: BTCUSD, XAUUSD, NAS100, XTIUSD, GER40 on H1/H4); and long gold on an H4 close above the 20-bar high and the EMA 200, only in a year up more than 10% (xauusd_h4_breakout_ema v3, xauusd_h4_donchian v8 with a 1.5R target).
**Applies to:** keltner_breakout, xauusd_h4_breakout_ema, xauusd_h4_donchian. **One bet:** the two gold breakouts move together, and the Book's marginal test says the second adds nothing (donchian v8 beside breakout_ema v4: -0.33 se); keltner's v9 with the 12-month gate is the strongest of the three.
**Source:** harvested drafts (platform strategy databases) and our own year-strength jobs (K-trends-011); no external proof, the evidence is ours.
**Evidence:** keltner v3: 3Y +0.11 ±0.07 on 1,748, 5Y +0.07 ±0.05, 10Y +0.05 ±0.04 on 5,209, direction and timing placebo p 0.001 / 0.001 (proven 2026-10-13; v9 with the gate 10Y +0.12 ±0.06 on 2,205). breakout_ema v3: 3Y +0.46 ±0.23 on 106, 5Y +0.42 ±0.22, 10Y +0.27 ±0.17 on 178, timing p 0.005 / 0.038 (proven 2026-10-18). donchian v8: 3Y +0.51 ±0.19 on 112, 5Y +0.51 ±0.18, 10Y +0.34 ±0.15 on 189, timing p 0.001 / 0.001 (proven 2026-10-19).
**Use:** all three trade or may trade on the demo; the gold pair counts as one bet in the Book (results/BOOK.md). Thin: the gold gates (10%) were chosen on these data and the 3Y has about 110 trades.
**Tested by:** strategy keltner_breakout, xauusd_h4_breakout_ema, xauusd_h4_donchian (results/BACKFILL.md; results/jobs/auto-placebo-*, auto-stress-*).
**Result (strategy keltner_breakout, 2026-10-27):** v1 1Y -0.002 ±0.074R/tr, 554 trades; 3Y +0.066 ±0.047R/tr, 1641 trades; 5Y +0.040 ±0.035R/tr, 2660 trades; 10Y +0.027 ±0.026R/tr, 4926 trades · v10 1Y +0.161 ±0.144R/tr, 370 trades; 3Y +0.181 ±0.087R/tr, 1129 trades; 5Y +0.092 ±0.066R/tr, 1728 trades; 10Y +0.074 ±0.048R/tr, 3139 trades · v11 5Y +0.277 ±0.121R/tr, 617 trades; 10Y +0.217 ±0.086R/tr, 1145 trades · v12 1Y +0.251 ±0.201R/tr, 206 trades; 3Y +0.276 ±0.115R/tr, 711 trades; 5Y +0.212 ±0.099R/tr, 877 trades; 10Y +0.156 ±0.069R/tr, 1620 trades · v13 3Y +0.225 ±0.104R/tr, 837 trades; 5Y +0.207 ±0.096R/tr, 937 trades; 10Y +0.185 ±0.069R/tr, 1721 trades · v14 3Y +0.233 ±0.105R/tr, 824 trades; 5Y +0.210 ±0.091R/tr, 1009 trades; 10Y +0.194 ±0.070R/tr, 1695 trades · v2 1Y +0.050 ±0.112R/tr, 259 trades; 3Y +0.085 ±0.065R/tr, 957 trades; 5Y +0.033 ±0.048R/tr, 1464 trades; 10Y +0.022 ±0.035R/tr, 2927 trades · v3 1Y +0.028 ±0.109R/tr, 583 trades; 3Y +0.111 ±0.069R/tr, 1748 trades; 5Y +0.072 ±0.050R/tr, 2831 trades; 10Y +0.049 ±0.037R/tr, 5209 trades · v4 1Y +0.025 ±0.108R/tr, 585 trades; 3Y +0.113 ±0.068R/tr, 1753 trades; 5Y +0.074 ±0.050R/tr, 2837 trades; 10Y +0.053 ±0.037R/tr, 5220 trades · v5 1Y +0.071 ±0.134R/tr, 632 trades; 3Y +0.131 ±0.083R/tr, 1919 trades; 5Y +0.088 ±0.061R/tr, 3093 trades; 10Y +0.066 ±0.045R/tr, 5674 trades · v6 1Y +0.066 ±0.134R/tr, 373 trades; 3Y +0.141 ±0.083R/tr, 1180 trades; 5Y +0.095 ±0.062R/tr, 1860 trades; 10Y +0.073 ±0.046R/tr, 3454 trades · v7 1Y +0.040 ±0.097R/tr, 734 trades; 3Y +0.062 ±0.059R/tr, 2246 trades; 5Y +0.040 ±0.044R/tr, 3667 trades; 10Y +0.015 ±0.032R/tr, 6812 trades · v9 1Y +0.154 ±0.161R/tr, 285 trades; 3Y +0.205 ±0.095R/tr, 981 trades; 5Y +0.150 ±0.082R/tr, 1212 trades; 10Y +0.122 ±0.059R/tr, 2205 trades → results/BACKFILL.md

### K-trends-008 · A short-term trend signal gets better when the next timeframe up agrees
**Rule:** A Supertrend flip on H1 is taken only when the close is on the same side of the EMA 200 and the H4 Supertrend points the same way (the trade is the flip's direction); on BTCUSD and XAUUSD.
**Applies to:** supertrend_ema200_trend, H1 entries with the H4 context, BTCUSD and XAUUSD.
**Source:** the Inventor's own hypothesis from our trade data (PLAN.md → Inventions 1, 2026-10-06/07): the v1 flips against the H4 trend were counter-trend wiggles. Not from a published source.
**Evidence:** our backfill and placebo tests; proven by us (below).
**Use:** supertrend_ema200_trend trades it on the demo (v2). Two symbols only: its out-of-sample copies on US500, GER40, XAGUSD and ETHUSD failed (supertrend_h4_diversified 10Y −0.03R, supertrend_h1_siblings 10Y −0.07R).
**Tested by:** strategy supertrend_ema200_trend (v2 over v1, BACKFILL and the auto placebo and stress jobs), results/BACKFILL.md and results/jobs/auto-*.
**Result (strategy supertrend_ema200_trend, 2026-10-27):** v1 1Y +0.120 ±0.123R/tr, 223 trades; 3Y +0.093 ±0.074R/tr, 639 trades; 5Y +0.040 ±0.055R/tr, 1004 trades; 10Y +0.048 ±0.046R/tr, 1754 trades · v10 1Y +0.250 ±0.188R/tr, 212 trades; 3Y +0.256 ±0.121R/tr, 579 trades; 5Y +0.184 ±0.092R/tr, 915 trades; 10Y +0.137 ±0.072R/tr, 1635 trades · v11 1Y +0.250 ±0.261R/tr, 91 trades n<100; 3Y +0.318 ±0.206R/tr, 247 trades; 5Y +0.234 ±0.147R/tr, 381 trades; 10Y +0.203 ±0.113R/tr, 707 trades · v12 1Y +0.365 ±0.187R/tr, 176 trades; 3Y +0.247 ±0.121R/tr, 468 trades; 5Y +0.170 ±0.094R/tr, 672 trades; 10Y +0.182 ±0.083R/tr, 1114 trades · v13 1Y +0.413 ±0.194R/tr, 167 trades; 3Y +0.298 ±0.127R/tr, 436 trades; 5Y +0.273 ±0.116R/tr, 512 trades; 10Y +0.271 ±0.105R/tr, 815 trades · v14 1Y +0.419 ±0.218R/tr, 133 trades; 3Y +0.295 ±0.134R/tr, 398 trades; 5Y +0.275 ±0.125R/tr, 438 trades; 10Y +0.267 ±0.112R/tr, 717 trades · v15 1Y +0.596 ±0.274R/tr, 88 trades n<100; 3Y +0.513 ±0.194R/tr, 231 trades; 5Y +0.425 ±0.165R/tr, 297 trades; 10Y +0.453 ±0.162R/tr, 440 trades · v2 1Y +0.172 ±0.146R/tr, 169 trades; 3Y +0.112 ±0.085R/tr, 471 trades; 5Y +0.081 ±0.069R/tr, 755 trades; 10Y +0.096 ±0.058R/tr, 1312 trades · v3 1Y +0.222 ±0.263R/tr, 108 trades; 3Y +0.112 ±0.144R/tr, 313 trades; 5Y +0.095 ±0.120R/tr, 493 trades; 10Y +0.074 ±0.092R/tr, 882 trades · v4 1Y +0.334 ±0.238R/tr, 169 trades; 3Y +0.210 ±0.137R/tr, 471 trades; 5Y +0.139 ±0.110R/tr, 755 trades; 10Y +0.170 ±0.093R/tr, 1312 trades · v5 1Y +0.346 ±0.272R/tr, 94 trades n<100; 3Y +0.198 ±0.176R/tr, 274 trades; 5Y +0.093 ±0.121R/tr, 479 trades; 10Y +0.176 ±0.118R/tr, 845 trades · v6 1Y +0.434 ±0.283R/tr, 129 trades; 3Y +0.264 ±0.159R/tr, 368 trades; 5Y +0.160 ±0.127R/tr, 596 trades; 10Y +0.181 ±0.108R/tr, 1033 trades · v7 1Y +0.333 ±0.238R/tr, 169 trades; 3Y +0.211 ±0.137R/tr, 471 trades; 5Y +0.140 ±0.110R/tr, 755 trades; 10Y +0.171 ±0.093R/tr, 1312 trades · v8 1Y +0.324 ±0.262R/tr, 169 trades; 3Y +0.242 ±0.157R/tr, 471 trades; 5Y +0.159 ±0.126R/tr, 755 trades; 10Y +0.182 ±0.107R/tr, 1312 trades · v9 1Y +0.267 ±0.139R/tr, 276 trades; 3Y +0.174 ±0.091R/tr, 765 trades; 5Y +0.123 ±0.066R/tr, 1202 trades; 10Y +0.110 ±0.055R/tr, 2135 trades → results/BACKFILL.md
**Result (strategy supertrend_ema200_trend v2, 2026-10-07):** 3Y +0.11 ±0.08R/tr on ~500 trades; 5Y +0.08 ±0.07R/tr; 10Y +0.09 ±0.06R/tr on 1,312 trades (v1's 10Y was +0.04 ±0.05 on 1,754) → results/BACKFILL.md. Placebo p 0.011 (5Y) / 0.001 (10Y); at 3× slippage 10Y +0.054R a trade → results/jobs/auto-*.
**Confirmed (2026-10-09, Manager):** the interval is above 0 on 3Y, 5Y and 10Y after costs on ≥ 100 trades each, and the placebo beats a random direction: proven under knowledge/README.md's definition. Its v3 (the H4 flip back as the exit) is under test beside it.

## Failed

40 entries in [failed.md](failed.md): one short line each.
