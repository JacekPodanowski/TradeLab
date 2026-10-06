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
**Result (formation nas100_down_week_long, 2026-10-06):** rejected (archived): no edge: excess -0.07 R, 90% CI top +0.02 < 0.1; as a trade -0.09R after costs on 183 → results/formations/nas100_down_week_long.md
**Use:** why our reversal family (rsi2_reversion, vwap_reversion, pdh_pdl_sweep) and trend family (donchian_trend, supertrend_adx, ema_pullback) must be judged on their own horizons. No change to any file.

### K-trends-005 · Trend following crashes after a fall plus a volatility spike
**Rule:** Momentum strategies earn well on average but suffer rare, sharp drawdowns in "panic" states: after a market decline, with high volatility, when the market rebounds hard against the trend-follower. Scaling down in those states roughly doubled the Sharpe ratio in-sample.
**Applies to:** equity and multi-asset momentum; our trend family on NAS100 most of all.
**Source:** Daniel, K. & Moskowitz, T.J. (2016), Momentum Crashes, Journal of Financial Economics 122(2).
**Evidence:** paper.
**Tested by:** formation trend_crash_rebound (built 2026-10-06; untested)
**Result (formation trend_crash_rebound, 2026-10-06):** needs_more_data: 70 events < 100 → results/formations/trend_crash_rebound.md
**Use:** optional veto for donchian_trend, supertrend_adx and ema_pullback: no new trend entries after a large drawdown combined with a high ATR percentile.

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

### K-gold-004 · Gold's London session continues the move since the previous London close
**Rule:** At the London open (08:00 UTC), gold tends to keep going in the direction it moved since the previous day's London close (16:00 UTC) until the London close; the same rule loses in the Asian and US sessions.
**Applies to:** XAUUSD (also BTCUSD), M1-M5, 08:00-16:00 UTC.
**Source:** JuliusScheuerer/tsmom-backtest (GitHub, MIT, a Univ. Cologne course project; read by the free agent 2026-10-06, the repo checked): M1 2020-2024, a fee near our round trip: XAUUSD London +27% (Sharpe 0.36 on daily returns, 1,860 trades, max DD 32%), BTCUSD London +27%, but XAUUSD Asian -29% and US -11%. Fills at the signal bar's close; the session split may be chosen after the fact; no data committed, so not reproducible.
**Evidence:** practitioner
**Tested by:** strategy xauusd_london_continuation (backfill)
**Result (strategy xauusd_london_continuation, 2026-10-06):** v1 1Y -0.035 ±0.069R/tr, 519 trades; 3Y -0.011 ±0.038R/tr, 1552 trades; 5Y -0.036 ±0.029R/tr, 2590 trades; 10Y -0.146 ±0.021R/tr, 4787 trades → results/BACKFILL.md
**Use:** a low-cost session strategy (a 0.5% stop is ~$20 on gold, so the round trip is a few % of R); if its direction fails the placebo, the session's volatility is all there is.

## Energy (XTIUSD)

## Crypto (BTCUSD)

### K-crypto-002 · Bitcoin trends over 1-4 weeks
**Rule:** Cryptocurrency returns show strong time-series momentum at 1-4 week horizons, stronger than in stocks; investor attention (search volume) also predicts 1-2 week returns.
**Applies to:** BTCUSD; days to weeks.
**Source:** Liu, Y. & Tsyvinski, A. (2021), Risks and Returns of Cryptocurrency, Review of Financial Studies 34(6) (NBER WP 24877).
**Evidence:** paper.
**Tested by:** formation btc_20d_momentum (built 2026-10-06; untested)
**Result (formation btc_20d_momentum, 2026-10-06):** needs_more_data: inconclusive: excess +0.08 R, q 0.450; as a trade -0.08R after costs on 365 → results/formations/btc_20d_momentum.md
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

## Algo footprints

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
