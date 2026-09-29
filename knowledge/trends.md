# Trends: how they start, persist and end

### K-trends-001 · 1-12-month moves tend to continue (time-series momentum)
**Rule:** A market that rose (fell) over the past 1-12 months tends to keep rising (falling) over the next months; the effect partly reverses beyond about a year.
**Applies to:** equity indices, FX, commodities and bonds (58 futures, 1965-2009); days to months, so a context filter for us, not an intraday signal.
**Source:** Moskowitz, T.J., Ooi, Y.H. & Pedersen, L.H. (2012), Time Series Momentum, Journal of Financial Economics 104(2). For BTC: K-crypto-002.
**Evidence:** paper (widely replicated; the basis of CTA returns, K-algo-006).
**Use:** optional filter for donchian_trend, supertrend_adx and ema_pullback: trade only in the direction of the sign of the last ~3-month return.

### K-trends-002 · The first half hour predicts the last half hour
**Rule:** The index return from the previous close to 10:00 New York predicts the return of the last 30 minutes (15:30-16:00), more strongly on volatile, high-volume and news days. The R² is small (about 2%): real, but a modest edge per trade.
**Applies to:** NAS100 (the paper: SPY and 10 other ETFs, 1993-2013; confirmed in 60+ futures markets by Baltussen et al. 2021, K-algo-004).
**Source:** Gao, L., Han, Y., Li, S.Z. & Zhou, G. (2018), Market intraday momentum, Journal of Financial Economics 129(2).
**Evidence:** paper → formations/nas100_last_half_hour_momentum.yaml (untested)
**Use:** the basis of intraday_momentum. Test an optional filter for above-median volatility days.

### K-trends-003 · The 5-minute opening-range breakout is real on US index ETFs, but thin after costs
**Rule:** Trading in the direction of the first 5-minute bar at the New York open, stop at its other end, target 10R, earned large returns on QQQ; an independent replication found it falls to about break-even at 2 cents per share of slippage, and one filter's gain came mostly from a single year (2022).
**Applies to:** NAS100 at the New York open, M5.
**Source:** Zarattini, C. & Aziz, A. (2023), Can Day Trading Really Be Profitable?, SSRN 4416622; replication with a cost test: github.com/giovannibrusco/zarattini-2023-orb-qqq (practitioner, not reviewed by us).
**Evidence:** paper plus practitioner replication → formations/nas100_orb_breakout.yaml (untested)
**Use:** the basis of index_orb. Trust none of its backtest until the cost model (TOOLS_AUDIT A-02) is built; distrust any filter whose gain sits in one year.

### K-trends-004 · Short horizons reverse, medium horizons continue
**Rule:** Over a week to a month, past winners tend to underperform past losers (reversal); over 3-12 months they keep outperforming (momentum, K-trends-001).
**Applies to:** documented mainly on equities, internationally; the horizon split is the standard view across asset classes.
**Source:** Jegadeesh, N. (1990), Journal of Finance 45(3); Lehmann, B. (1990), Quarterly Journal of Economics 105(1); Jegadeesh, Luo, Subrahmanyam & Titman, Short-Term Reversals and Longer-Term Momentum Around the World, SSRN 4069575.
**Evidence:** paper.
**Use:** why our reversal family (rsi2_reversion, vwap_reversion, pdh_pdl_sweep) and trend family (donchian_trend, supertrend_adx, ema_pullback) must be judged on their own horizons. No change to any file.

### K-trends-005 · Trend following crashes after a fall plus a volatility spike
**Rule:** Momentum strategies earn well on average but suffer rare, sharp drawdowns in "panic" states: after a market decline, with high volatility, when the market rebounds hard against the trend-follower. Scaling down in those states roughly doubled the Sharpe ratio in-sample.
**Applies to:** equity and multi-asset momentum; our trend family on NAS100 most of all.
**Source:** Daniel, K. & Moskowitz, T.J. (2016), Momentum Crashes, Journal of Financial Economics 122(2).
**Evidence:** paper.
**Use:** optional veto for donchian_trend, supertrend_adx and ema_pullback: no new trend entries after a large drawdown combined with a high ATR percentile.
