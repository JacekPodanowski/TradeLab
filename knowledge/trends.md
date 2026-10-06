# Trends: how they start, persist and end

### K-trends-001 · 1-12-month moves tend to continue (time-series momentum)
**Rule:** A market that rose (fell) over the past 1-12 months tends to keep rising (falling) over the next months; the effect partly reverses beyond about a year.
**Applies to:** equity indices, FX, commodities and bonds (58 futures, 1965-2009); days to months, so a context filter for us, not an intraday signal.
**Source:** Moskowitz, T.J., Ooi, Y.H. & Pedersen, L.H. (2012), Time Series Momentum, Journal of Financial Economics 104(2). For BTC: K-crypto-002.
**Evidence:** paper (widely replicated; the basis of CTA returns, K-algo-006).
**Tested by:** nothing yet: test being built (PLAN.md, Build tests for the knowledge rules)
**Use:** optional filter for donchian_trend, supertrend_adx and ema_pullback: trade only in the direction of the sign of the last ~3-month return.

### K-trends-004 · Short horizons reverse, medium horizons continue
**Rule:** Over a week to a month, past winners tend to underperform past losers (reversal); over 3-12 months they keep outperforming (momentum, K-trends-001).
**Applies to:** documented mainly on equities, internationally; the horizon split is the standard view across asset classes.
**Source:** Jegadeesh, N. (1990), Journal of Finance 45(3); Lehmann, B. (1990), Quarterly Journal of Economics 105(1); Jegadeesh, Luo, Subrahmanyam & Titman, Short-Term Reversals and Longer-Term Momentum Around the World, SSRN 4069575.
**Evidence:** paper.
**Tested by:** nothing yet: test being built (PLAN.md, Build tests for the knowledge rules)
**Use:** why our reversal family (rsi2_reversion, vwap_reversion, pdh_pdl_sweep) and trend family (donchian_trend, supertrend_adx, ema_pullback) must be judged on their own horizons. No change to any file.

### K-trends-005 · Trend following crashes after a fall plus a volatility spike
**Rule:** Momentum strategies earn well on average but suffer rare, sharp drawdowns in "panic" states: after a market decline, with high volatility, when the market rebounds hard against the trend-follower. Scaling down in those states roughly doubled the Sharpe ratio in-sample.
**Applies to:** equity and multi-asset momentum; our trend family on NAS100 most of all.
**Source:** Daniel, K. & Moskowitz, T.J. (2016), Momentum Crashes, Journal of Financial Economics 122(2).
**Evidence:** paper.
**Tested by:** nothing yet: test being built (PLAN.md, Build tests for the knowledge rules)
**Use:** optional veto for donchian_trend, supertrend_adx and ema_pullback: no new trend entries after a large drawdown combined with a high ATR percentile.

### K-trends-007 · A break of structure in the higher timeframe's trend continues
**Rule:** When the daily market structure is up (its last close beyond a swing point was upward), an H1 close above the last H1 swing high continues further than a random moment does; mirrored in a downtrend.
**Applies to:** all our symbols, H1 inside D1 (the same detector on M15 inside H4 for faster strategies).
**Source:** practitioner (Dow theory, market-structure trading; Elder's triple screen, 1985); no published out-of-sample evidence on our markets yet (research topics trend-detection-market-structure, multi-timeframe-trend-alignment-evidence).
**Evidence:** practitioner.
**Tested by:** formation structure_bos_with_daily_trend (untested); as a filter on our families: control/jobs/levels-trend-filters-*.yaml
**Use:** the structure detector as the trend filter that replaces the EMA filters that failed (PLAN direction 3).
