# Algo footprints: what the bots leave in the price

Most volume is automated. Three kinds of bots leave patterns we can see in bars: execution algorithms, stops (triggered automatically), and trend-following / volatility-targeting funds.

## Execution footprints

### K-algo-001 · Execution algorithms trade the open and the close hardest
**Rule:** VWAP/TWAP algorithms slice big orders along the day's volume curve, which is U-shaped (heavy at the open and close, thin at midday), so the open and the close carry the most liquidity and the most algorithmic flow.
**Applies to:** NAS100 (the cash session) and FX around the London and New York opens; M5-M30.
**Source:** Admati, A. & Pfleiderer, P. (1988), A Theory of Intraday Patterns: Volume and Price Variability, Review of Financial Studies 1(1). The U-shape itself: K-volatility-002.
**Evidence:** paper (the standard reference, widely replicated).
**Use:** don't assume one slippage figure for the whole day: midday fills are thinner. Supports keeping index_orb and intraday_momentum at the edges of the session; vwap_reversion should test an hour filter.

### K-algo-002 · The London 4 pm WM/R fix: pressure before, reversal after, strongest at month end
**Rule:** FX volume and volatility spike in the minutes around the 16:00 London fix, as asset managers execute benchmarked orders; the price tends to move in the direction of the net fix flow before 16:00 and partly reverse after it. The effect is largest at month end, when equity-hedging flows concentrate.
**Applies to:** EURUSD, GBPUSD, USDJPY (and gold, quoted against the dollar); M1-M5 around 16:00 London.
**Source:** Evans, M.D.D. (2018), Forex trading and the WMR Fix, Journal of Banking & Finance 87 (tick data 2012-2014); Melvin, M. & Prins, J. (2015), Equity hedging and exchange rates at the London 4 p.m. fix, Journal of Financial Markets 22 (month-end hedging flows). The 2015 widening of the fix window reduced but did not remove the spike (NBER WP 23327, "Did the reform fix the London fix problem?").
**Evidence:** paper (several independent studies).
**Use:** no new intraday entries and no tight stops in the minute around 16:00 London; test the post-fix reversal (formations/london_fix_reversal.yaml). The month-end version: formations/month_end_fix_reversal.yaml (`trading_days_to_month_end() == 0`).md).

### K-algo-003 · Closing auctions and leveraged ETFs push in the direction of the day into the close
**Rule:** The US closing auction has grown to roughly 10% of daily volume, and leveraged and inverse ETFs must rebalance near the close, buying on up days and selling on down days, so a large intraday move tends to extend into the last 30 minutes.
**Applies to:** NAS100, last 30 minutes of the cash session.
**Source:** Cheng, M. & Madhavan, A. (2009), The Dynamics of Leveraged and Inverse Exchange-Traded Funds, SSRN 1539120; NYSE Data Insights (closing-auction share ~3% of volume in 2010, ~9-10% in 2024). The same late-day direction is K-trends-002.
**Evidence:** paper plus exchange data.
**Use:** don't fade NAS100 into the close on big trend days (vwap_reversion); supports intraday_momentum's timing.

### K-algo-004 · Dealer gamma hedging drives the last half hour of index futures
**Rule:** When options dealers are short gamma, their hedging buys into rises and sells into falls, and the market's intraday momentum (the first part of the day predicting the last half hour) is stronger; when they are long gamma it is weaker.
**Applies to:** NAS100 (and index futures generally), last 30 minutes.
**Source:** Baltussen, G., Da, Z., Lammers, S. & Martens, M. (2021), Hedging demand and market intraday momentum, Journal of Financial Economics 142(1): 60+ futures markets, 1974-2020.
**Evidence:** paper.
**Use:** we have no options data; the monthly and quarterly option expiries (third Friday, `nth_weekday(3, fri)`) are the only proxy we can use: formations/nas100_opex_pin.yaml. Until then, context for intraday_momentum.

## Stops and liquidity

### K-algo-005 · Triggered stops cascade: breaks through stop clusters run further than normal moves
**Rule:** When price reaches a cluster of stop-loss orders, the following move is faster and lasts longer than after a take-profit cluster: the stops execute automatically and feed the move (a positive-feedback cascade), sometimes in waves.
**Applies to:** FX majors on all timeframes; very likely every liquid market with visible levels.
**Source:** Osler, C.L. (2005), Stop-loss orders and price cascades in currency markets, Journal of International Money and Finance 24(2); order data from a large FX dealing bank.
**Evidence:** paper (real order-flow data).
**Use:** a sweep that closes back inside (pdh_pdl_sweep) can be the start of a real cascade: require the reversal bar, don't fade the first bar of a break. The same mechanism is why breakouts can run (donchian_trend, squeeze_breakout). Where stops sit: knowledge/liquidity_and_stops.md.

## Trend-following and volatility-targeting funds

### K-algo-006 · Managed-futures (CTA) returns are mostly 1-12-month trend following
**Rule:** The returns of managed-futures funds and CTAs are largely explained by simple time-series momentum over 1-, 3- and 12-month lookbacks, so their collective flows follow multi-month trends and change slowly.
**Applies to:** every liquid futures market: indices, FX, gold, oil; days to months.
**Source:** Hurst, B., Ooi, Y.H. & Pedersen, L.H. (2013), Demystifying Managed Futures, Journal of Investment Management 11(3); the momentum itself: K-trends-001.
**Evidence:** paper.
**Use:** CTA flow is a slow tailwind for H1-H4 trend trades in the direction of the multi-month trend (optional filter for donchian_trend, supertrend_adx, ema_pullback), not an intraday signal.

### K-algo-007 · Volatility-targeting funds cut equity exposure after volatility spikes
**Rule:** Volatility-targeting and risk-parity portfolios scale positions down as realized volatility rises; this reduces extreme returns for equity indices and credit, but has little effect in FX and commodities.
**Applies to:** NAS100 over the days after a volatility spike; not FX.
**Source:** Harvey, C.R., Hoyle, E., Korgaonkar, R., Rattray, S., Sargaison, M. & Van Hemert, O. (2018), The Impact of Volatility Targeting, Journal of Portfolio Management 45(1).
**Evidence:** paper (multi-asset, decades).
**Use:** after a NAS100 volatility spike expect de-risking flow over the next days, not a clean V; a post-spike filter is testable (formations/atr_spike_mean_reversion.yaml). No effect expected on our FX pairs.
