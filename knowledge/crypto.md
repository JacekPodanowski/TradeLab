# Crypto: BTCUSD

### K-crypto-001 · Bitcoin is thinnest and quietest at weekends
**Rule:** BTC's volume, liquidity and volatility are highest when the European and US markets are open and lowest at weekends.
**Applies to:** BTCUSD, intraday; weekends.
**Source:** Eross, A., McGroarty, F., Urquhart, A. & Wolfe, S. (2019), The intraday dynamics of bitcoin, Research in International Business and Finance 49 (5-minute data, 2014-2017); Quantpedia, Intraday seasonality in Bitcoin (practitioner).
**Evidence:** paper plus practitioner → formations/btc_weekend_monday_fade.yaml (untested)
**Use:** weekend breakouts are less reliable and CFD spreads wider: test a weekend filter on donchian_trend, supertrend_adx, squeeze_breakout and ema_pullback for BTCUSD. Our data is the broker's BTCUSD CFD, not an exchange.

### K-crypto-002 · Bitcoin trends over 1-4 weeks
**Rule:** Cryptocurrency returns show strong time-series momentum at 1-4 week horizons, stronger than in stocks; investor attention (search volume) also predicts 1-2 week returns.
**Applies to:** BTCUSD; days to weeks.
**Source:** Liu, Y. & Tsyvinski, A. (2021), Risks and Returns of Cryptocurrency, Review of Financial Studies 34(6) (NBER WP 24877).
**Evidence:** paper.
**Use:** supports trend following on BTC (donchian_trend, supertrend_adx): let winners run with a wide trail rather than taking profit early. No change proposed.
