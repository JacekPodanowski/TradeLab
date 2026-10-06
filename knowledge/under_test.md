# Under test: the loose rules, waiting for their tests

Every rule here waits for its test (its `**Tested by:**` line: a formation, a strategy, or, for a fact our tools
are built on, the unit test or tools-audit item that applies it). **Nothing here is proven: don't build on it as
if it were** (that is [compendium.md](compendium.md)). When the test answers, the rule leaves this file:
**confirmed → its full text moves to compendium.md's Proven; failed → one line in [failed.md](failed.md)**.
`tradelab knowledge check` lists every rule here with its tests' state and says which one must move. A new rule
comes in only with its test (knowledge/README.md).

## Trends

### K-trends-001 · 1-12-month moves tend to continue (time-series momentum)
**Rule:** A market that rose (fell) over the past 1-12 months tends to keep rising (falling) over the next months; the effect partly reverses beyond about a year.
**Applies to:** equity indices, FX, commodities and bonds (58 futures, 1965-2009); days to months, so a context filter for us, not an intraday signal.
**Source:** Moskowitz, T.J., Ooi, Y.H. & Pedersen, L.H. (2012), Time Series Momentum, Journal of Financial Economics 104(2). For BTC: K-crypto-002.
**Evidence:** paper (widely replicated; the basis of CTA returns, K-algo-006).
**Tested by:** strategy tsmom_12m (built 2026-10-06; backfill pending)
**Result (strategy tsmom_12m, 2026-10-06):** v1 1Y +0.194 ±0.185R/tr, 66 trades n<100; 3Y +0.065 ±0.109R/tr, 207 trades; 5Y +0.080 ±0.084R/tr, 348 trades; 10Y -0.005 ±0.059R/tr, 665 trades → results/BACKFILL.md
**Use:** optional filter for donchian_trend, supertrend_adx and ema_pullback: trade only in the direction of the sign of the last ~3-month return.

### K-trends-004 · Short horizons reverse, medium horizons continue
**Rule:** Over a week to a month, past winners tend to underperform past losers (reversal); over 3-12 months they keep outperforming (momentum, K-trends-001).
**Applies to:** documented mainly on equities, internationally; the horizon split is the standard view across asset classes.
**Source:** Jegadeesh, N. (1990), Journal of Finance 45(3); Lehmann, B. (1990), Quarterly Journal of Economics 105(1); Jegadeesh, Luo, Subrahmanyam & Titman, Short-Term Reversals and Longer-Term Momentum Around the World, SSRN 4069575.
**Evidence:** paper.
**Tested by:** formation nas100_down_week_long (the short-horizon reversal) and strategy tsmom_12m (the medium-horizon continuation)
**Result (strategy tsmom_12m, 2026-10-06):** v1 1Y +0.194 ±0.185R/tr, 66 trades n<100; 3Y +0.065 ±0.109R/tr, 207 trades; 5Y +0.080 ±0.084R/tr, 348 trades; 10Y -0.005 ±0.059R/tr, 665 trades → results/BACKFILL.md
**Result (formation nas100_down_week_long, 2026-10-06):** rejected: no edge: excess -0.07 R, 90% CI top +0.02 < 0.1; as a trade -0.09R after costs on 183 → results/formations/nas100_down_week_long.md
**Use:** why our reversal family (rsi2_reversion, vwap_reversion, pdh_pdl_sweep) and trend family (donchian_trend, supertrend_adx, ema_pullback) must be judged on their own horizons. No change to any file.

### K-trends-005 · Trend following crashes after a fall plus a volatility spike
**Rule:** Momentum strategies earn well on average but suffer rare, sharp drawdowns in "panic" states: after a market decline, with high volatility, when the market rebounds hard against the trend-follower. Scaling down in those states roughly doubled the Sharpe ratio in-sample.
**Applies to:** equity and multi-asset momentum; our trend family on NAS100 most of all.
**Source:** Daniel, K. & Moskowitz, T.J. (2016), Momentum Crashes, Journal of Financial Economics 122(2).
**Evidence:** paper.
**Tested by:** formation trend_crash_rebound (built 2026-10-06; untested)
**Result (formation trend_crash_rebound, 2026-10-06):** needs_more_data: 70 events < 100 → results/formations/trend_crash_rebound.md
**Use:** optional veto for donchian_trend, supertrend_adx and ema_pullback: no new trend entries after a large drawdown combined with a high ATR percentile.

### K-trends-007 · A break of structure in the higher timeframe's trend continues
**Rule:** When the daily market structure is up (its last close beyond a swing point was upward), an H1 close above the last H1 swing high continues further than a random moment does; mirrored in a downtrend.
**Applies to:** all our symbols, H1 inside D1 (the same detector on M15 inside H4 for faster strategies).
**Source:** practitioner (Dow theory, market-structure trading; Elder's triple screen, 1985); no published out-of-sample evidence on our markets yet (research topics trend-detection-market-structure, multi-timeframe-trend-alignment-evidence).
**Evidence:** practitioner.
**Tested by:** formation structure_bos_with_daily_trend (untested); as a filter on our families: control/jobs/levels-trend-filters-*.yaml
**Result (job levels-trend-filters-others, 2026-10-06):** us_open_orb@v1 base 5Y: -0.141 ±0.084R/tr, 1773 trades; us_open_orb@v1 +trend_h4 5Y: -0.176 ±0.118R/tr, 885 trades; us_open_orb@v1 -trend_h4 5Y: -0.106 ±0.120R/tr, 888 trades; us_open_orb@v1 +trend_d1 5Y: -0.156 ±0.119R/tr, 880 trades; us_open_orb@v1 -trend_d1 5Y: -0.127 ±0.119R/tr, 894 trades; us_open_orb@v1 +room_h1 5Y: -0.108 ±0.148R/tr, 660 trades; … 22 more → results/jobs/levels-trend-filters-others.md
**Result (job levels-trend-filters-orb, 2026-10-06):** index_orb@v1 base 5Y: +0.144 ±0.122R/tr, 868 trades screen ✓; index_orb@v1 base 10Y: +0.150 ±0.090R/tr, 1687 trades screen ✓; index_orb@v1 +trend_h4 5Y: +0.123 ±0.170R/tr, 436 trades screen ✓; index_orb@v1 +trend_h4 10Y: +0.146 ±0.127R/tr, 824 trades screen ✓; index_orb@v1 -trend_h4 5Y: +0.166 ±0.175R/tr, 432 trades screen ✓; index_orb@v1 -trend_h4 10Y: +0.153 ±0.128R/tr, 863 trades screen ✓; … 22 more → results/jobs/levels-trend-filters-orb.md
**Result (formation structure_bos_with_daily_trend, 2026-10-06):** rejected: no edge: excess -0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.13R after costs on 13938 → results/formations/structure_bos_with_daily_trend.md
**Use:** the structure detector as the trend filter that replaces the EMA filters that failed (PLAN direction 3).

## Indices (NAS100)

### K-indices-001 · Trend profits come overnight, reversal profits intraday
**Rule:** Across well-known US equity strategies, momentum earns its return overnight (close to open), while reversal and most other anomalies earn theirs intraday (open to close), often with the opposite sign in the other window.
**Applies to:** US stocks in the source; NAS100 as an index is our extension (not confirmed).
**Source:** Lou, D., Polk, C. & Skouras, S. (2019), A Tug of War: Overnight versus Intraday Expected Returns, Journal of Financial Economics 134(1).
**Evidence:** paper (single stocks, large sample).
**Tested by:** strategy nas100_overnight_drift (built 2026-10-06: its overnight half; backfill pending)
**Result (strategy nas100_overnight_drift, 2026-10-06):** v1 1Y +0.013 ±0.038R/tr, 248 trades; 3Y +0.017 ±0.023R/tr, 743 trades; 5Y +0.003 ±0.018R/tr, 1230 trades; 10Y -0.020 ±0.012R/tr, 2468 trades → results/BACKFILL.md
**Use:** a reason to test holding the trend family (ema_pullback, supertrend_adx) through the night on NAS100 and to keep reversal trades intraday; check whether index_orb's edge sits in one window.

### K-indices-003 · The turn of the month is when stocks rise
**Rule:** Index returns concentrate in the window from the last trading day of a month to the first three trading days of the next (pension and payroll inflows, rebalancing).
**Applies to:** NAS100, daily bias.
**Source:** Lakonishok, J. & Smidt, S. (1988), Are Seasonal Anomalies Real? A Ninety-Year Perspective, Review of Financial Studies 1(4); McConnell, J.J. & Xu, W. (2008), Equity Returns at the Turn of the Month, Financial Analysts Journal 64(2).
**Evidence:** paper (replicated over decades and markets).
**Tested by:** formation nas100_turn_of_month (needs_more_data)
**Result (formation nas100_turn_of_month, 2026-10-06):** needs_more_data: inconclusive: excess +0.06 R, q 0.661; as a trade +0.04R after costs on 109 → results/formations/nas100_turn_of_month.md
**Use:** a long-bias filter to test on NAS100 strategies; `trading_days_to_month_end() == 0` selects the last day; first test: formations/nas100_turn_of_month.yaml.

### K-indices-004 · A quiet rise outside the home session keeps drifting
**Rule:** An index future that leans up on low volume for its time of day, outside its home cash session, keeps drifting up for the next few hours; a rise on loud volume is a reaction that fades.
**Applies to:** NAS100 in the European morning (04:00-09:30 New York), M15.
**Source:** the JPN225 Quiet Drift EA (mql5.com/en/code/78027, open code, 2026-10-04; rules checked 2026-10-06): Nikkei M15 in the same European hours, 2021-2026, 309 long trades, PF 1.68, costs not stated (free inbox nerd-forum-strategies-scan, marked important by the owner).
**Evidence:** practitioner backtest.
**Tested by:** strategy nas100_quiet_drift (built 2026-10-06; backfill pending)
**Result (strategy nas100_quiet_drift, 2026-10-06):** v1 1Y -0.065 ±0.339R/tr, 12 trades n<100; 3Y -0.100 ±0.147R/tr, 67 trades n<100; 5Y -0.112 ±0.100R/tr, 138 trades; 10Y -0.095 ±0.050R/tr, 464 trades → results/BACKFILL.md
**Use:** if it holds, the quiet-volume gate (`volume < 0.6 * tod_mean`) is a filter to test on other families' calm-hour entries.

## Gold (XAUUSD)

### K-gold-003 · Gold's New York opening-range breakout has no direction edge
**Rule:** Trading XAUUSD in the direction of a break of its first New York half hour (13:30-14:00 UTC, stop at the range's other side, 2R) does no better than the same trades in a random direction: the breakout's timing catches volatility, its direction carries nothing.
**Applies to:** XAUUSD, M5, the New York cash open.
**Source:** Validated Research Team (2026-06-19), Opening Range Breakout (XAUUSD) Backtest: 2/11 Gates, validatedstrategies.com/strategy/ORB (Dukascopy M5 2017-2026, 2,390 trades, PF 0.934 at $0.40 round trip; real PF below the 95th percentile of 200 random-direction runs: 11.5% of them beat it; retired); walkforwardhq.com/orb (47.5M ORB variants, 7 markets incl. gold: none beats a coin-flip placebo after multiple-testing correction; not read by us). Free inbox 2026-10-06, the first source checked.
**Evidence:** practitioner
**Tested by:** strategy us_open_orb (its XAUUSD track, backfill) and its random-direction placebo, control/jobs/placebo-others.yaml
**Result (strategy us_open_orb, 2026-10-06):** v1 1Y -0.109 ±0.201R/tr, 365 trades; 3Y -0.134 ±0.111R/tr, 1103 trades; 5Y -0.141 ±0.084R/tr, 1773 trades; 10Y -0.196 ±0.064R/tr, 2883 trades → results/BACKFILL.md
**Result (job placebo-others, 2026-10-06):** us_open_orb@v1 5Y: no better than a random direction (p 0.734, 1773 signals); xtiusd_pit_orb@v1 5Y: no better than a random direction (p 0.255, 721 signals); london_breakout_au@v1 5Y: no better than a random direction (p 0.841, 1057 signals); xauusd_asia_drift@v1 5Y: beats the placebo (p 0.006, 1286 signals) → results/jobs/placebo-others.md
**Use:** what not to trade: no filter or sweep rescues an archetype that fails its placebo (the source's pre-registered rule); index_orb on NAS100 faces the same test (control/jobs/placebo-orb.yaml).

### K-gold-004 · Gold's London session continues the move since the previous London close
**Rule:** At the London open (08:00 UTC), gold tends to keep going in the direction it moved since the previous day's London close (16:00 UTC) until the London close; the same rule loses in the Asian and US sessions.
**Applies to:** XAUUSD (also BTCUSD), M1-M5, 08:00-16:00 UTC.
**Source:** JuliusScheuerer/tsmom-backtest (GitHub, MIT, a Univ. Cologne course project; read by the free agent 2026-10-06, the repo checked): M1 2020-2024, a fee near our round trip: XAUUSD London +27% (Sharpe 0.36 on daily returns, 1,860 trades, max DD 32%), BTCUSD London +27%, but XAUUSD Asian -29% and US -11%. Fills at the signal bar's close; the session split may be chosen after the fact; no data committed, so not reproducible.
**Evidence:** practitioner
**Tested by:** strategy xauusd_london_continuation (backfill)
**Result (strategy xauusd_london_continuation, 2026-10-06):** v1 1Y -0.035 ±0.069R/tr, 519 trades; 3Y -0.011 ±0.038R/tr, 1552 trades; 5Y -0.036 ±0.029R/tr, 2590 trades; 10Y -0.146 ±0.021R/tr, 4787 trades → results/BACKFILL.md
**Use:** a low-cost session strategy (a 0.5% stop is ~$20 on gold, so the round trip is a few % of R); if its direction fails the placebo, the session's volatility is all there is.

## Energy (XTIUSD)

### K-energy-001 · The Wednesday EIA report is a scheduled oil shock
**Rule:** The EIA Weekly Petroleum Status Report comes out at 10:30 New York, most Wednesdays (moved by US holidays); WTI jumps on the surprise against expectations (a build when a draw was expected is bearish, whatever the size).
**Applies to:** XTIUSD, M5-M15, Wednesday 10:30-11:00 New York.
**Source:** US EIA, Weekly Petroleum Status Report schedule (eia.gov/petroleum/supply/weekly/schedule.php). The size of the reaction: practitioner reports only.
**Evidence:** practitioner (the schedule is fact) → formations/xtiusd_eia_reaction_continuation.yaml (untested)
**Tested by:** formation xtiusd_eia_reaction_continuation (needs_more_data)
**Result (formation xtiusd_eia_reaction_continuation, 2026-10-06):** rejected: no edge: excess -0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.24R after costs on 373 → results/formations/xtiusd_eia_reaction_continuation.md
**Use:** no entries into 10:30 New York on Wednesdays for the XTIUSD tracks of donchian_trend, squeeze_breakout, ema_pullback and supertrend_adx (an optional filter: `not (weekday_in(wed) and time_in("10:15", "11:00"))`); test whether the first reaction continues.

## Crypto (BTCUSD)

### K-crypto-002 · Bitcoin trends over 1-4 weeks
**Rule:** Cryptocurrency returns show strong time-series momentum at 1-4 week horizons, stronger than in stocks; investor attention (search volume) also predicts 1-2 week returns.
**Applies to:** BTCUSD; days to weeks.
**Source:** Liu, Y. & Tsyvinski, A. (2021), Risks and Returns of Cryptocurrency, Review of Financial Studies 34(6) (NBER WP 24877).
**Evidence:** paper.
**Tested by:** formation btc_20d_momentum (built 2026-10-06; untested)
**Result (formation btc_20d_momentum, 2026-10-06):** needs_more_data: inconclusive: excess +0.08 R, q 0.451; as a trade -0.08R after costs on 365 → results/formations/btc_20d_momentum.md
**Use:** supports trend following on BTC (donchian_trend, supertrend_adx): let winners run with a wide trail rather than taking profit early. No change proposed.

## Sessions and time

### K-sessions-002 · The FX day ends at 17:00 New York
**Rule:** Brokers roll positions and charge swap at 17:00 New York (the FX daily candle boundary, a 5-day week); spreads widen for some minutes around it (K-costs-003).
**Applies to:** FX and gold; anything held over 17:00 New York.
**Source:** broker mechanics, e.g. Pepperstone, FX Swap Trading: How Do Forex Swaps Work? (pepperstone.com).
**Evidence:** practitioner (mechanics, undisputed).
**Tested by:** test test_the_trading_day_leaves_no_sunday_stub_and_yesterday_on_monday_is_friday (I-003)
**Use:** daily levels for FX and gold use `prev_day` with rollover "17:00" America/New_York, never the UTC day (TOOLS_AUDIT A-06). No entries in the minutes around 17:00 New York.

### K-sessions-003 · For two to three weeks a year, London and New York are one hour closer
**Rule:** The US moves its clocks on the second Sunday of March and the first Sunday of November, Europe on the last Sundays of March and October, so for about three weeks in March and one in October-November the London-New York gap is 4 hours instead of 5, and US releases (08:30 New York) come an hour earlier in London time.
**Applies to:** everything with a session window; most of all strategies anchored in London time that react to New York events.
**Source:** the official daylight-saving rules of the US and the EU (calendar fact). We also saw it in data: HistData's timestamps follow the European switch (research/DATA_SOURCES.md).
**Evidence:** practitioner (calendar fact, checked in data).
**Tested by:** test test_dst_switch_keeps_local_wall_clock (session times are local, so the DST weeks shift by themselves)
**Use:** define every window in the market's own time zone (`session.timezone`), never as a fixed UTC offset; our engine does this. A result that changes in those weeks is a time-zone effect, not an edge.

## Liquidity and stops

### K-liquidity-002 · The previous day's high and low attract stops like round numbers
*Doubt (free inbox 2026-10-06):* Krüger (2026, kruegeralgorithms.com: 15 CFD markets, M1 2015-2026, placebo levels shifted by a quarter step) finds prior-day highs and lows touched no more than placebo levels (|t| < 2 in 30 tests) and the follow-through after a first touch negative after costs (US prior-day high/low, 15 min: -1.54 bps net, t -3.3). Our formation decides; a sweep strategy needs more than the level.
**Rule:** Traders commonly place stops just beyond the previous day's (and week's) high and low, so these levels behave like the round-number clusters: swept, then either reversed or cascaded.
**Applies to:** FX majors, XAUUSD, NAS100; M5-M15.
**Source:** our extension of Osler (2003/2005) to prior highs and lows (the papers study round numbers and technical levels generally); practitioner convention.
**Evidence:** practitioner (extrapolated) → formations/pdh_sweep_reversal.yaml, formations/pwh_pwl_sweep_reversal.yaml (untested)
**Tested by:** formation pwh_pwl_sweep_reversal (needs_more_data)
**Result (formation pwh_pwl_sweep_reversal, 2026-10-06):** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.10R after costs on 4648 → results/formations/pwh_pwl_sweep_reversal.md
**Use:** the basis of pdh_pdl_sweep. A sweep of a previous-day high/low that is also a round number should be the stronger case: an optional filter to test.

### K-liquidity-004 · A level touched more often holds more often; an old one less
**Rule:** Price turns at a support or resistance level more often than at a random price, and the more times the level was touched before, the likelier the next touch holds; the effect fades with the level's age.
**Applies to:** all our symbols, M15-H1 (levels from swing pivots of the last ~300 bars).
**Source:** Chung, D. & Bellotti, A. (2021), Evidence and Behaviour of Support and Resistance Levels in Financial Time Series, arXiv 2101.07410 (EURUSD, LLOY, Brent M1 2018: the bounce probability rises with prior bounces, above a shuffled baseline; a 1-bounce level decays to a coin by ~350 minutes, a 4-bounce one by ~900); Garzarelli et al. (2014), Memory effects in stock price dynamics, Scientific Reports 4, 4487 (9 LSE stocks, tick data 2002: the same rise with prior bounces at 45-90 s scales, gone at 180 s); Osler, C. (2000), FRBNY Economic Policy Review 6(2) (FX 1996-98: published levels bounce 60.8% vs 56.2% for arbitrary ones, 15 minutes). Against it: Krüger, T. (2026), Gaps, Shocks, Levels (kruegeralgorithms.com, 15 CFD markets M1 2015-2026 with a holdout): first touches of prior-day highs and lows, prior closes and weekly opens are touched no more than placebo levels, and their follow-through loses after costs; it never tested touch counts or age, which is this rule's claim (free inbox 2026-10-06, sources checked).
**Evidence:** paper.
**Tested by:** formation sr_multi_touch_bounce (untested), strategy sr_trend_bounce (backfill)
**Result (strategy sr_trend_bounce, 2026-10-06):** v1 1Y -0.198 ±0.031R/tr, 4536 trades; 3Y -0.208 ±0.018R/tr, 13472 trades; 5Y -0.215 ±0.014R/tr, 22579 trades; 10Y -0.259 ±0.010R/tr, 43171 trades → results/BACKFILL.md
**Result (formation sr_multi_touch_bounce, 2026-10-06):** rejected: no edge: excess +0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.23R after costs on 154612 → results/formations/sr_multi_touch_bounce.md
**Use:** the sr_levels detector (touches, age) and sr_trend_bounce; levels as filters for the other families (control/jobs/levels-trend-filters-*.yaml). A level's single first touch is no edge (Krüger): only the count and the youth may be; a level type of its own (round numbers, prior-day high/low) needs its own test against a placebo level first.

### K-liquidity-005 · Camarilla pivot levels: H3 / L3 turn price, H4 / L4 breaks run
**Rule:** Levels derived from yesterday's high, low and close (H3/L3 = close ± 0.275 × range, H4/L4 = close ± 0.55 × range) are watched by enough traders that price turns at the first touch of H3/L3 and runs on after a close beyond H4/L4.
**Applies to:** every symbol, intraday (M15).
**Source:** Camarilla pivot points (Nick Scott, 1989); HPotter's open Camarilla backtest on TradingView (free inbox tv-strategies-scan, 2026-10-06); no published trade counts.
**Evidence:** practitioner.
**Tested by:** formation camarilla_h3_l3_fade, formation camarilla_h4_l4_breakout (both untested)
**Result (formation camarilla_h4_l4_breakout, 2026-10-06):** rejected: no edge: excess -0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.22R after costs on 14379 → results/formations/camarilla_h4_l4_breakout.md
**Result (formation camarilla_h3_l3_fade, 2026-10-06):** rejected: no edge: excess -0.00 R, 90% CI top +0.00 < 0.1; as a trade -0.24R after costs on 64275 → results/formations/camarilla_h3_l3_fade.md
**Use:** a level type of its own (K-liquidity-004's Use: it must beat placebo levels first); if one holds, a strategy and a filter for the ORB families.

## Algo footprints

### K-algo-001 · Execution algorithms trade the open and the close hardest
**Rule:** VWAP/TWAP algorithms slice big orders along the day's volume curve, which is U-shaped (heavy at the open and close, thin at midday), so the open and the close carry the most liquidity and the most algorithmic flow.
**Applies to:** NAS100 (the cash session) and FX around the London and New York opens; M5-M30.
**Source:** Admati, A. & Pfleiderer, P. (1988), A Theory of Intraday Patterns: Volume and Price Variability, Review of Financial Studies 1(1).
**Evidence:** paper (the standard reference, widely replicated).
**Tested by:** strategy us_open_orb and strategy xtiusd_pit_orb (backfill pending: does index_orb's open edge carry to gold, oil and bitcoin at the US open, and to oil's own 09:00 open?)
**Result (strategy xtiusd_pit_orb, 2026-10-06):** v1 1Y -0.244 ±0.265R/tr, 136 trades; 3Y -0.209 ±0.158R/tr, 417 trades; 5Y -0.232 ±0.119R/tr, 721 trades; 10Y -0.151 ±0.095R/tr, 1252 trades → results/BACKFILL.md
**Result (strategy us_open_orb, 2026-10-06):** v1 1Y -0.109 ±0.201R/tr, 365 trades; 3Y -0.134 ±0.111R/tr, 1103 trades; 5Y -0.141 ±0.084R/tr, 1773 trades; 10Y -0.196 ±0.064R/tr, 2883 trades → results/BACKFILL.md
**Use:** don't assume one slippage figure for the whole day: midday fills are thinner. Supports keeping index_orb and intraday_momentum at the edges of the session; vwap_reversion should test an hour filter.

### K-algo-003 · Closing auctions and leveraged ETFs push in the direction of the day into the close
**Rule:** The US closing auction has grown to roughly 10% of daily volume, and leveraged and inverse ETFs must rebalance near the close, buying on up days and selling on down days, so a large intraday move tends to extend into the last 30 minutes.
**Applies to:** NAS100, last 30 minutes of the cash session.
**Source:** Cheng, M. & Madhavan, A. (2009), The Dynamics of Leveraged and Inverse Exchange-Traded Funds, SSRN 1539120; NYSE Data Insights (closing-auction share ~3% of volume in 2010, ~9-10% in 2024). The same late-day direction is K-trends-002.
**Evidence:** paper plus exchange data.
**Tested by:** strategy nas100_close_momentum (built 2026-10-06; backfill pending)
**Result (strategy nas100_close_momentum, 2026-10-06):** v1 1Y -0.067 ±0.057R/tr, 156 trades; 3Y -0.058 ±0.037R/tr, 465 trades; 5Y -0.032 ±0.028R/tr, 802 trades; 10Y -0.034 ±0.023R/tr, 1488 trades → results/BACKFILL.md
**Use:** don't fade NAS100 into the close on big trend days (vwap_reversion); supports intraday_momentum's timing.

### K-algo-004 · Dealer gamma hedging drives the last half hour of index futures
**Rule:** When options dealers are short gamma, their hedging buys into rises and sells into falls, and the market's intraday momentum (the first part of the day predicting the last half hour) is stronger; when they are long gamma it is weaker.
**Applies to:** NAS100 (and index futures generally), last 30 minutes.
**Source:** Baltussen, G., Da, Z., Lammers, S. & Martens, M. (2021), Hedging demand and market intraday momentum, Journal of Financial Economics 142(1): 60+ futures markets, 1974-2020.
**Evidence:** paper.
**Tested by:** formation nas100_opex_pin_inverse (needs_more_data; the original nas100_opex_pin was rejected: the move went the other way)
**Result (formation nas100_opex_pin_inverse, 2026-10-06):** rejected: retired: nas100_opex_pin no longer moves the other way (tested 2026-10-06) → results/formations/nas100_opex_pin_inverse.md
**Use:** we have no options data; the monthly and quarterly option expiries (third Friday, `nth_weekday(3, fri)`) are the only proxy we can use: formations/nas100_opex_pin.yaml. Until then, context for intraday_momentum.

### K-algo-005 · Triggered stops cascade: breaks through stop clusters run further than normal moves
**Rule:** When price reaches a cluster of stop-loss orders, the following move is faster and lasts longer than after a take-profit cluster: the stops execute automatically and feed the move (a positive-feedback cascade), sometimes in waves.
**Applies to:** FX majors on all timeframes; very likely every liquid market with visible levels.
**Source:** Osler, C.L. (2005), Stop-loss orders and price cascades in currency markets, Journal of International Money and Finance 24(2); order data from a large FX dealing bank.
**Evidence:** paper (real order-flow data).
**Tested by:** formation pdh_pdl_break_continuation (built 2026-10-06; untested)
**Result (formation pdh_pdl_break_continuation, 2026-10-06):** rejected: moves the other way: excess -0.02 R (q 0.039); the inverse pdh_pdl_break_continuation_inverse: rejected → results/formations/pdh_pdl_break_continuation.md
**Use:** a sweep that closes back inside (pdh_pdl_sweep) can be the start of a real cascade: require the reversal bar, don't fade the first bar of a break. The same mechanism is why breakouts can run (donchian_trend, squeeze_breakout). Where stops sit: knowledge/the Liquidity and stops section.

### K-algo-006 · Managed-futures (CTA) returns are mostly 1-12-month trend following
**Rule:** The returns of managed-futures funds and CTAs are largely explained by simple time-series momentum over 1-, 3- and 12-month lookbacks, so their collective flows follow multi-month trends and change slowly.
**Applies to:** every liquid futures market: indices, FX, gold, oil; days to months.
**Source:** Hurst, B., Ooi, Y.H. & Pedersen, L.H. (2013), Demystifying Managed Futures, Journal of Investment Management 11(3); the momentum itself: K-trends-001.
**Evidence:** paper.
**Tested by:** strategy tsmom_12m (built 2026-10-06: 12-month momentum on all 7 symbols, the CTA core signal; backfill pending)
**Result (strategy tsmom_12m, 2026-10-06):** v1 1Y +0.194 ±0.185R/tr, 66 trades n<100; 3Y +0.065 ±0.109R/tr, 207 trades; 5Y +0.080 ±0.084R/tr, 348 trades; 10Y -0.005 ±0.059R/tr, 665 trades → results/BACKFILL.md
**Use:** CTA flow is a slow tailwind for H1-H4 trend trades in the direction of the multi-month trend (optional filter for donchian_trend, supertrend_adx, ema_pullback), not an intraday signal.

## Costs and execution (facts our tools are built on)

### K-costs-001 · The fill is the next price, not the signal bar's close
**Rule:** A signal computed on a closed bar can only be filled after that bar: at the next bar's open plus the spread and slippage. Filling at the signal bar's own close is a small lookahead that flatters every short-horizon strategy.
**Applies to:** every strategy and backtest.
**Source:** standard practice in backtesting engines, e.g. backtrader executes market orders at the next bar's open by default (backtrader documentation, Order execution logic, backtrader.com/docu/order-creation-execution/order-creation-execution/).
**Evidence:** practitioner (industry standard).
**Tested by:** test test_the_signal_bar_close_never_fills (the backtester fills at the next bar's open, A-01)
**Use:** the backtester must fill at the next open plus costs (TOOLS_AUDIT A-01, high risk).

### K-costs-002 · Published raw spreads are a floor, not an average
**Rule:** Raw-spread accounts advertise spreads near 0.0-0.1 pip on EURUSD, GBPUSD and USDJPY, a few tenths on gold, plus a commission of about 3.5 USD per lot per side on FX and gold; indices and BTC are spread-only. These are minimums or averages over liquid hours: spreads are wider outside them.
**Applies to:** all our symbols, IC Markets Raw and Pepperstone Razor (our brokers).
**Source:** IC Markets, Raw Spread account page; Pepperstone, Trading spreads, swap rates and commissions page (both read 2026-09-29).
**Evidence:** practitioner (broker-published).
**Tested by:** audit A-02 (the Trader's recorded spreads against the cost model: SUMMARY.md COSTS)
**Use:** a lower bound only. The cost model uses the spreads the Trader records, per hour (TOOLS_AUDIT A-02); until then assume 1.5-2x the published figure.

### K-costs-003 · Spreads and slippage jump exactly when breakouts fire
**Rule:** Spreads widen and stop or market orders slip at the daily rollover (17:00 New York), at session opens (above all the Sunday open) and at scheduled releases (K-sessions-004): the moments breakout and sweep strategies are built to trade.
**Applies to:** stop and market entries on all our symbols in those windows.
**Source:** broker documentation of rollover and weekend-open spreads; practitioner reports on NFP and FOMC spreads (magnitudes not verified). The Trader's own spread records will measure it for us.
**Evidence:** practitioner (the direction is undisputed, the size is not verified).
**Tested by:** audit A-25 (the Trader's slippage and drift at index_orb's open entries; T-60)
**Use:** costs by hour and a slippage premium on breakout bars in the cost model (TOOLS_AUDIT A-02); affects london_breakout, index_orb, pdh_pdl_sweep, squeeze_breakout, donchian_trend, supertrend_adx.

### K-costs-005 · Holding overnight costs swap, three times on Wednesdays
**Rule:** Positions open at 17:00 New York pay (rarely earn) a financing charge: the rate differential plus the broker's markup for FX and gold, a financing rate for index and crypto CFDs (usually a cost on both sides for crypto). Wednesday's charge is tripled to cover the weekend.
**Applies to:** donchian_trend, ema_pullback, supertrend_adx (hold up to 48 h); not the flat-by-evening strategies.
**Source:** Pepperstone, FX Swap Trading: How Do Forex Swaps Work?; EBC Financial Group, Triple swap Wednesday (ebc.com). Per-symbol rates: the broker's symbol data.
**Evidence:** practitioner (broker mechanics).
**Tested by:** test test_a_position_held_over_the_rollover_pays_its_swap (swaps per rollover, the triple day: A-24)
**Use:** the cost model needs a swap term per symbol and side, tripled on Wednesdays, for every trade held over 17:00 New York.
