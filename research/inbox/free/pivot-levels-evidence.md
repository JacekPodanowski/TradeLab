# pivot-levels-evidence

Searched: GitHub (CPR screeners, PineScriptForge audits, freqtrade-pivot), QuantifiedStrategies, ThePatternSite (Bulkowski), SSRN academic papers, TradingView scripts. Result: 6 items. Blocked or empty sites: none.

## 1 · NOT-TO-TRADE · QuantifiedStrategies: 6 pivot-point strategies fail on indices & forex
**Rules:** Six distinct strategies using classic, Woodie, Camarilla, Fibonacci pivots on SPY, QQQ, RTY, USD/CHF (daily bars, entries at pivot touches/breaks, exits at next pivot or close). Exact rules in article.  
**Source:** Oddmund Groette, "6 Pivot Point Trading Strategies: Backtest, Definition, Formula, Analysis, and Performance", QuantifiedStrategies.com, 2026-06-01. URL: https://www.quantifiedstrategies.com/pivot-point-trading-strategy  
**Evidence:** Strategy 1 (best) on NQ: 172 trades, +0.16% avg gain/trade, 62% WR, equity curve "rather erratic". Strategy 6 on RTY: −0.1% avg gain. All six strategies lose or flat on SPY, QQQ, RTY, USD/CHF. No costs modelled. No placebo.  
**Critique:** Daily-bar backtest, not intraday M1–M15; no spread/commission/slippage; survival bias in symbol selection; no multiple-testing correction across six strategies.  
**Survives costs?** No — avg gains ~0.1–0.2% are below typical index CFD round-trip cost (0.1–0.3%).  
**Next step:** Do not test. Archive as negative result for classic pivot family on daily bars.

## 2 · FORMATION · Bulkowski: Standard pivots hold 51–60% on 1-min intraday; Fibonacci pivots fail
**Rules:** Standard floor pivots (P, R1/R2, S1/S2) from prior day H/L/C. Test: how often price finds support/resistance near a level, and how often price transits the band (pivot failure).  
**Source:** Thomas Bulkowski, "Pivot Points", ThePatternSite.com. URL: https://thepatternsite.com/PivotPoints.html  
**Evidence:** Intraday 1-min data, bull & bear markets. Standard pivots: 51–60% hit rate. Modified pivots (weighted close): up to 61%. Fibonacci pivots: 28–36% — worse than random. Sample sizes not stated; no trade PnL, only touch/transit counts. No costs.  
**Critique:** Hit-rate ≠ profitability. No stop/target, no position sizing, no cost model. "Transit the band" failure rate 40–49% means levels are frequently pierced.  
**Survives costs?** Unknown — no PnL simulation. Touch rates ~55% are too low for mean-reversion fade without large R:R.  
**Next step:** Replicate on TradeLab M1 futures (ES, NQ, GC) with fade-at-R1/S1, stop at R2/S2, target at P; measure expectancy after 0.5–1 tick slippage + commission.

## 3 · STRATEGY · PineScriptForge: Camarilla Breakout (H4/L4) — prop-firm audit with costs
**Rules:** Daily Camarilla levels (H1–H4, L1–L4) from prior H/L/C. Breakout: long on close > H4, stop at H3, trail 1.5×ATR(14); short on close < L4, stop at L3, trail 1.5×ATR. Mean-reversion: buy at L3 target H3, sell at H3 target L3. Time exit at session close. Timeframe 5m.  
**Source:** PineScriptForge / SMP Logic & Risk Engine. URLs: https://pinescriptforge.com/strategy/camarilla-breakout (64 symbols), https://pinescriptforge.com/6e/camarilla-breakout/backtest (6E), https://pinescriptforge.com/mcl/camarilla-breakout/backtest (MCL)  
**Evidence:** 64 CME/NYMEX futures, Jan 2023–Mar 2026 (38 months), 5m bars. Costs: $4.50 RT commission + 1 tick slippage per trade.  
Top markets:  
- 6E (Euro FX): 760 trades, 56.8% WR, PF 2.70, Sharpe 2.50, max DD 1.8%  
- MCL (Micro WTI): 722 trades, 54.3% WR, PF 2.04, Sharpe 2.50, max DD 2.3%  
- ES: 51.2% WR, PF 2.36, Sharpe 2.50  
- YM: 54.0% WR, PF 1.98, Sharpe 2.50  
- NQ: 35.7% WR, PF 0.60, Sharpe −0.06 (fails)  
- RTY: 38.8% WR, PF 0.86, Sharpe 0.30 (fails)  
- CL: 45.4% WR, PF 1.31, Sharpe 1.95  
- GC (Gold): not explicitly listed in summary table; individual GC page needed.  
**Critique:** Post-friction (commission+slippage) metrics. No multiple-testing correction across 64 symbols — selection bias likely. 38-month window spans one regime; no walk-forward or OOS split disclosed. "Logic Grade B" means strategy passes basic robustness but not stress-tested across volatility regimes.  
**Survives costs?** Yes for 6E, ES, YM, MCL, CL, ZF, FESX — PF > 1.5 after explicit $4.50 RT + 1 tick. No for NQ, RTY, HE, SXF.  
**Next step:** Replicate Camarilla H4/L4 breakout on TradeLab symbols (NAS100, XAUUSD, XTIUSD, EURUSD) with TradeLab cost model (spread + commission + slippage + swap). Test session filter (RTH only) and volatility filter (ADR percentile).

## 4 · FORMATION · DineshMv: CPR Narrow Range predicts next-day momentum ~59% on US stocks (daily)
**Rules:** CPR: P=(H+L+C)/3, BC=(H+L)/2, TC=P+(P−BC). Narrow CPR when 2×(P−BC) < 0.0015×Close. Claim: narrow CPR → trending day.  
**Source:** DineshMv, "CPR-based Stock Screener in Python", GitHub. URL: https://github.com/DineshMv/CPR-based-Stock-Screener-in-Python  
**Evidence:** Top 100 US stocks (2022-11-25), daily bars, yfinance data. Success = next-day momentum in predicted direction.  
- 2 yr (2020–2022): 58.59% success / 41.41% fail  
- 5 yr (2017–2022): 59.18% / 40.82%  
- 10 yr (2012–2022): 59.73% / 40.27%  
- 20 yr: 59.61% / 40.39%  
No trade simulation, no costs, no position sizing, daily resolution only. Apache 2.0 licence.  
**Critique:** Daily bars ≠ intraday. "Success" = directional match only, not PnL. No stop/loss, no target, no risk/reward. Survivorship bias (top 100 current stocks). No placebo/random-level control.  
**Survives costs?** Unknown — no trade model. 59% directional accuracy on daily bars is borderline; intraday fade/break would need >60% with R:R ≥ 1.5 after costs.  
**Next step:** Port narrow-CPR definition to TradeLab M1 data; test intraday breakout (long above TC, short below BC) with 1:2 target:stop on XAUUSD, NAS100, XTIUSD. Compare against random-width CPR control.

## 5 · LEAD · SSRN 2026: Pivot-Point Breaches on SPY — 3,690 events with news catalysts
**Rules:** Floor-trader pivots (P, R1, R2, S1, S2) from prior-day OHLC on SPY. "Fresh intraday breach" = first touch of a level each session. 3,690 breaches 2000–2023. Merged with LLM-curated news catalysts (geopolitics, politics, earnings).  
**Source:** J Wang, "Pivot-Point Breaches and News Catalysts", SSRN (2026). URL: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6726724  
**Evidence:** 3,690 breach events over 23 years. Finds geopolitics/politics/earnings dominate news-confirmed breaches. No PnL, no backtest, no costs — event study only.  
**Critique:** Descriptive, not a trading strategy. Breach frequency ~160/yr on SPY; intraday breach ≠ tradable signal (no entry/stop/exit rules). No random-level comparison.  
**Survives costs?** N/A — no trade rules.  
**Next step:** Use breach taxonomy (which level, which session, news vs no-news) to build a filter: e.g., "only fade R1/S1 breaches on non-news days". Test on TradeLab ES/NQ M1 data.

## 6 · RULE · cTrader CPR Pro: CPR Width Percentile as regime filter (narrow → trend, wide → range)
**Rules:** CPR width = TC − BC. Rank current width vs lookback (default 200 sessions). Narrow (bottom percentile, e.g. <10th) → expect breakout/trend day; wide (top percentile, e.g. >90th) → expect chop/range day. 2-day CPR relationship (Higher/Lower/Inside/Outside/Overlap Value) adds directional bias.  
**Source:** cTrader "Central Pivot Range Pro" indicator (Aug 2026). URL: https://ctrader.com/products/4993  
**Evidence:** Vendor claim only — "statistically precedes trend/breakout days". No published trade count, PnL, costs, or placebo. Implementation open (indicator source .algo).  
**Critique:** No backtest evidence provided. Percentile threshold arbitrary. No multiple-testing correction across percentile choices.  
**Survives costs?** Unknown — untested.  
**Next step:** Implement CPR width percentile on TradeLab M1 data (ES, NQ, GC, CL). Run regime-split backtest: strategy A (trend-following) only on narrow-CPR days, strategy B (mean-reversion) only on wide-CPR days. Compare combined vs unconditional.

## Good places for future searches
- https://pinescriptforge.com/strategy/camarilla-breakout — 64-symbol futures audit with explicit cost model ($4.50 RT + 1 tick), trade counts, PF, Sharpe, DD. Best single source for Camarilla breakout evidence.
- https://github.com/DineshMv/CPR-based-Stock-Screener-in-Python — CPR narrow-range backtest code (Apache 2.0), daily US equities, 59% directional hit rate over 20 yr. Portable to intraday.
- https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6726724 — SSRN 2026 paper: 3,690 floor-pivot breaches on SPY 2000–2023 with news tags. Raw event list usable for filter construction.
- https://ctrader.com/products/4993 — CPR Pro indicator: implements width percentile + 2-day relationship classification. Source code available (.algo) for porting.
- https://www.quantifiedstrategies.com/pivot-point-trading-strategy — Honest negative result on 6 pivot families across 4 markets. Use as falsification baseline.