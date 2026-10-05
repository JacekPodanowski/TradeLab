# Volatility: clustering, compression and expansion

### K-volatility-001 · Volatility clusters and changes slowly
**Rule:** Today's volatility strongly predicts tomorrow's: in GARCH(1,1) fits the persistence (alpha + beta) is typically 0.95-0.99, so a quiet or a wild market tends to stay that way for a while.
**Applies to:** every market and timeframe we trade.
**Source:** Engle, R.F. (1982), Econometrica 50(4); Bollerslev, T. (1986), Journal of Econometrics 31(3).
**Evidence:** paper (textbook).
**Tested by:** nothing yet: test being built (PLAN.md, Build tests for the knowledge rules)
**Use:** size stops and targets from a recent ATR window (14-20 bars), as our strategies do. Results from a calm and a wild period must not be pooled: compare within one regime (docs/EVOLUTION.md, TOOLS_AUDIT A-12).

### K-volatility-002 · Intraday volatility is U-shaped
**Rule:** Volatility, volume and spreads are highest near a session's open and close and lowest at midday.
**Applies to:** NAS100 (the cash session); FX around the Tokyo, London and New York opens (Ito & Hashimoto 2006, K-sessions-001).
**Source:** Andersen, T.G. & Bollerslev, T. (1997), Intraday periodicity and volatility persistence in financial markets, Journal of Empirical Finance 4(2-3); Admati & Pfleiderer (1988), K-algo-001. Caveat: Barardehi & Bernhardt, Revisiting the U-shaped patterns in volatility and price impacts, SSRN 3202021: part of the U is a measurement effect. Tokyo has a second dip at its lunch break (Ito, T. & Hashimoto, Y. (2006), Intraday seasonality in activity, quotations and trades in the foreign exchange market, Journal of the Japanese and International Economies 20(4)), so USDJPY's curve is W-shaped in Asian hours.
**Evidence:** paper.
**Tested by:** nothing yet: test being built (PLAN.md, Build tests for the knowledge rules)
**Use:** an ATR measured over the whole day understates the open and overstates midday: session-open strategies (london_breakout, index_orb, pdh_pdl_sweep) should use stops sized from their own window, and the cost model needs costs by hour (TOOLS_AUDIT A-02).

### K-volatility-004 · Index volatility rises after falls; gold's after rises
**Rule:** In equity indices a down move raises the next volatility more than an up move of the same size (the leverage effect). Gold shows the opposite, an up move raising volatility more (its safe-haven role). Bitcoin's evidence is mixed.
**Applies to:** NAS100 (well established); XAUUSD (one main study); BTCUSD (unclear).
**Source:** Black, F. (1976), Studies of stock price volatility changes; French, K.R., Schwert, G.W. & Stambaugh, R.F. (1987), Expected stock returns and volatility, Journal of Financial Economics 19(1); gold: Baur, D.G. (2012), Asymmetric volatility in the gold market, Journal of Alternative Investments 14(4) (not re-read by us).
**Evidence:** paper (indices); paper, single source (gold).
**Tested by:** nothing yet: test being built (PLAN.md, Build tests for the knowledge rules)
**Use:** on NAS100 expect wider ranges and more stop-outs after a big red day; for gold, after a big up day. A test for the ATR-stop families, not a rule to apply yet.
