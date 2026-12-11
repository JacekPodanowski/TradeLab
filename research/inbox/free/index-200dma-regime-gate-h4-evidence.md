# index-200dma-regime-gate-h4-evidence
Searched: QuantPedia, Krüger Algorithms, TradingWithDYR (Connors), EdgeLab, Better System Trader. Result: 5 items. Blocked or empty sites: none new.

## 1 · STRATEGY · MA200 + N-day pullback mean reversion (multi-asset daily ETFs incl. gold)
**Rules:** entry when ETF close > 200-day SMA and N consecutive down days (N=2 best min-Sharpe; N=3 recommended), buy close, hold 1 day, equal-weight all simultaneous signals, no leverage; volatility-targeted variant scales size = 10% / 21-day realised vol, capped at 100% exposure. Timeframe D1; symbols SPY, EEM, IEF, FXE, GLD, DBC. Source: Beluská, QuantPedia, https://quantpedia.com/testing-an-ai-assisted-research-workflow-for-multi-asset-pullback-strategy-discovery/
**Evidence:** 2006-02 to 2025-12 (≈20y). N=2: Sharpe 0.95, annual 8.96%, max DD -25.11%, vol-targeted Sharpe 0.98 / DD -17.12%. N=3: Sharpe 0.78, annual 5.36%, max DD -13.69%, win rate 58.5%, invested 21% of days. Sub-period Sharpe positive in all four 5y windows; 2021-2025 best at 1.25. MA length: 150 best Sharpe 0.97, 200 0.95, 50 best Calmar 0.54. Hold 1 day best Sharpe 0.95 vs 7-day 0.54. RSI<20 variant: Calmar 0.63, DD -11.06%.
**Critique:** no transaction costs modelled (gross, daily ETF); AI-generated analysis; 20y is one sample; ETF proxies not futures; daily bars only.
**Survives costs?** likely yes on daily ETFs if costs are a few bp, but unverified; the 1-day hold and low turnover help. Edge is concentrated in first day after entry.
**Next step:** test on our H4 index/gold series with a 200-bar (or D1 200-day) gate and 1-3 bar hold; model our CFD costs; check if the 2-day trigger survives slippage.
**File:** none (daily ETF rules; no price stop specified; D1 is context only in our engine)

## 2 · NOT-TO-TRADE · RSI(2) pullback above the 200-day MA on indices (not generalisable)
**Rules:** buy at the close when RSI(2) < 10 and close > 200-day SMA; exit at first close above the 5-day SMA; max 20 days; long only. Tested with and without the 200-day filter on 15 indices. Source: Krüger, https://kruegeralgorithms.com/en/research/rsi2-pullbacks-15-markets-search-passed-holdout-0-of-23
**Evidence:** search 2000-2018: pooled 9 indices +22.35 bps/tr after costs (1,066 trades, t 2.27; gross +30.9 bps); 35/240 cells t≥2 vs ≈6 expected; random entries +0.3 bps, 95th pct +10 bps. Holdout 2019-2026: +6.49 bps (t 0.34); CFD 2023-2026: -5.2 bps; q 0.22 after 110 holdout tests. Next-open entry in holdout -6.95 bps. Only the three US indices carry the effect.
**Critique:** entry depends on the closing auction (not available on our CFDs); effect decayed after 2015; multiple testing; small holdout cells; Yahoo daily data not broker-verified.
**Survives costs?** no as a general index rule; US-only and borderline after costs; our CFD close is ≈4-8 bps worse than the auction.
**Next step:** do not deploy globally; if tested at all, limit to US500/NAS100 with next-open execution and our costs, and require a forward test.

## 3 · RULE · 200-day MA filter on short-term pullback entries (stocks)
**Rules:** buy pullbacks only when price > 200-day SMA; avoid longs below it; RSI(2) short setups below the 200-day MA lose. Source: Connors/Alvarez as compiled at https://tradingwithdyr.com/the-importance-of-200-dma/
**Evidence:** 13+ years, ≈1,640 NSE stocks. Buy pullback, no filter: +0.28% avg 5-day return, 54.1% win, -18.7% max DD. Above 200-day MA: +0.49%, 58.3%, -9.2%. Below 200-day MA: +0.06%, 50.4%, -31.5%. Short below 200-day MA with RSI(2) > 85/90/95/99: negative in all variants (-0.40 to -0.61% per trade). Costs: commissions and slippage not fully deducted.
**Critique:** stock universe, not our symbols; survivorship bias; gross-ish results; 200-day MA is slow and whipsaws in chop.
**Survives costs?** the filter's +0.21pp lift and DD halving likely survive modest costs; the below-MA long edge does not.
**Next step:** use as a hard long-only gate in any pullback/reversion system on our indices; test short-side below-MA rules separately with our costs.

## 4 · RULE · 200-day SMA hold-or-cash filter is asset-dependent (gold is an exception)
**Rules:** hold the asset when close > 200-day SMA, else cash; switch costs 0.05%. Source: EdgeLab, https://edgelabtrading.com/blog/200-day-moving-average/
**Evidence:** 660,005 simulations, 903 assets, realistic costs, M1-H4/D/W. On SPY: CAGR 10.8% → 8.3%, Sharpe 0.64 → 0.72, worst DD -55% → -29%. NAS100 and BTC similar. On gold: DD -46% → -35% but Sharpe 0.67 → 0.58 (filter hurt, because gold's best runs start below the 200-day line). On long bonds (TLT): +3.1% → -0.2% a year, DD barely changed.
**Critique:** hold-or-cash is not an entry rule; no trade count; benchmark is buy-and-hold; costs are modelled but generic.
**Survives costs?** yes on trending, crash-prone assets (indices, BTC); no on gold and choppy assets. Do not apply a 200-day gate to gold longs blindly.
**Next step:** keep 200-day gates for index trend systems; for gold, test the gate on short-horizon entries only and measure the missed-run cost.

## 5 · LEAD · 200-day MA as a coarse regime filter for mean-reversion systems
**Rules:** trade mean-reversion longs only when the index close is above its 200-day MA (and/or 126-day ROC positive, or 252-day percent rank in top half). Source: Alvarez via Better System Trader, https://bettersystemtrader.com/165-effective-market-regime-techniques-cesar-alvarez-video/
**Evidence:** S&P 500 mean-reversion systems: 200-day MA filter CAGR 26.8%, worst DD 31.7%; 126-day ROC 26.1% / 27.1%; 252-day percent rank similar. Filters out 30-40% of calendar time (bear/high-vol regimes). Whipsaw is the main cost; parameter tuning of the MA length is discouraged.
**Critique:** no trade counts, periods, or costs; vendor content; coarse filter; risk of curve-fitting if tuned.
**Survives costs?** plausible but unverified; the filter removes the worst regimes, which should improve net expectancy, but switching costs and missed early recoveries are real.
**Next step:** implement as a fixed, non-optimised gate (200-day MA or 126-day ROC) on our mean-reversion candidates and measure drawdown/expectancy with and without it.

## Good places for future searches
- https://quantpedia.com/testing-an-ai-assisted-research-workflow-for-multi-asset-pullback-strategy-discovery/ : full tables (MA length, hold period, down days, sub-periods, RSI variants) for the 200-day pullback gate.
- https://kruegeralgorithms.com/en/research/rsi2-pullbacks-15-markets-search-passed-holdout-0-of-23 : strongest with/without-gate test on indices; entry-execution caveat.
- https://edgelabtrading.com/blog/200-day-moving-average/ : asset-by-asset 200-day gate results incl. gold failure.
- https://tradingwithdyr.com/the-importance-of-200-dma/ : Connors pullback with/without 200-day MA and short-side null.
- https://ripbacktest.com/posts/trend-following-vs-mean-reversion/ : cross-style comparison; 200-day MA (SPY, daily) had 2 of 2 versions positive after costs but beat no random control.
