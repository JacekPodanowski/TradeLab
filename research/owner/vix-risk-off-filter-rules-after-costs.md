# vix-risk-off-filter-rules-after-costs
Searched: web search + direct reads (Connors/TradingMarkets, StockCharts ChartSchool, GitHub backtest repos, StatOasis, options.cafe, JPMorgan/Vix-Backtest, BIS, CME). Result: 5 items. Blocked or empty sites: quantifiedstrategies.com (reCAPTCHA — snippet numbers only), macrosynergy.com (403 on the VIX-term-structure piece), SSRN, ScienceDirect.

No draft files: every rule below needs a **VIX / VIX-futures daily series**, which the engine cannot see (the symbols are the 24 CFDs in costs.md; VIX is not one). Rules are therefore given in words. A separate queue topic, `market-data-apis-for-indicators-and-vix.md`, owns supplying that series (Cboe VIX_History.csv, FRED VIXCLS, Yahoo ^VIX are already listed as used sources in known.md).

## 1 · RULE · CVR3 / CVR1 VIX-stretch timing of the S&P 500 (Connors & Landry)
**Rules (CVR3, daily):** symbol = S&P 500 (source: E-mini S&P futures, SPY). Long: (1) the VIX low is above its 10-day moving average (the whole bar above), (2) the VIX closes ≥10% above its 10-day MA, (3) buy US500 on the close. Short: (1) VIX high below its 10-day MA, (2) VIX closes ≥10% below its 10-day MA, (3) sell on the close. Exit: on the close the day the VIX trades intraday back through *yesterday's* 10-day MA, or after 2-4 days. CVR1 (simpler, same family): buy when the VIX makes a 5-day high and closes below its open; sell when it makes a 5-day low and closes above its open.
**Source:** Larry Connors, "Market Timing Using The VIX", TradingMarkets, 2002-01-11, https://www.tradingmarkets.com/recent/market_timing_using_the_vix-665086 ; restated at StockCharts ChartSchool, https://chartschool.stockcharts.com/table-of-contents/trading-strategies-and-models/trading-strategies/cvr3-vix-market-timing
**Evidence:** ~9 years of S&P futures/SPY (≈1993-2002, in-sample). Correct 2-3 day direction: CVR3 ~68%, CVR1 ~59%, all ten CVR signals ~65%. CVR3 fires ~once every 2.5 weeks. One E-mini contract on every signal since 1993 ≈ $1.8M claimed. No trade counts, no costs, no out-of-sample.
**Critique:** in-sample, no costs, close-only entries, discretionary protective stops (author's own choice, not mechanical); a directional hit-rate, not net P&L; written by a vendor selling the book/service.
**Survives costs?** Unknown — never cost-adjusted. On US500 a round trip is ~0.5 spread + 0.3 slippage ≈ 0.8 pts (~1 bp) plus ~1/point-swap a night long; a real multi-day index reversal could clear that, but 65-68% direction is not 65-68% net. Needs its own test.
**Next step:** once a VIX series exists, code on US500 daily (D1 context), measure gross vs net, and test the 20-day-MA variant.
**Missing:** a VIX daily history (no VIX symbol in costs.md).

## 2 · RULE · JPMorgan VIX-spike long (index, long horizon)
**Rules:** symbol = S&P 500 index. Buy when the VIX close is >50% above its 30-day rolling average; ignore any new signal within 30 days of the previous one; hold 6 months; long only; no stop or target stated.
**Source:** JPMorgan, described and coded at https://raw.githubusercontent.com/Shifinance2001/Backtesting-JPMorgan-VIX-Based-Strategy/main/README.md (data: yfinance).
**Evidence:** 1990-2022, 21 signals; mean ≈ +7.9% per 6-month hold (excl. the last two), worst 2008 ≈ −32.7%, described as ~100% win rate outside recessions. No transaction costs.
**Critique:** <1 signal a year for 32 years — far too few to establish an edge; "100% outside recessions" is a small-sample slogan; the rule fails precisely in recessions; no stop.
**Survives costs?** The +7.9% move dwarfs a ~1 bp round trip and 6 months of swap, but with 21 trades in 32 years it can never reach the 100 trades needed and it is regime-dependent. Not tradeable as a standalone.
**Next step:** treat as a recession/regime overlay, not a strategy; not worth a 10-year test.
**Missing:** a VIX daily history.

## 3 · RULE · VIX percentile-rank risk-off filter (options.cafe)
**Rules:** a filter for entries that already exist: compute the VIX Rank = percentile of today's VIX within the past 365 days; take the long entry only when VIX Rank ≤ 70 (skip when fear is in the top 30% of the last year). Original system is a stock momentum + RSI-dip (from an r/algotrading post); the filter itself is symbol-agnostic. Daily bars.
**Source:** Spicer Matthews, options.cafe, "Momentum RSI Strategy Backtest Results", 2026-01-19, https://options.cafe/blog/momentum-rsi-strategy-backtest-results
**Evidence:** stock universe, Jan 2024-Jan 2026 (~2y). The filter cut trades 165→91; win rate 80.0%→81.3%; profit factor 1.64→2.52; max drawdown 12.9%→8.7%. No per-trade cost model given.
**Critique:** only ~2 years, US stocks not our CFDs; removing trades mechanically lowers drawdown; no costs; universe likely chosen after the fact.
**Survives costs?** As an overlay it removes trades (cheaper), so the cost question is second-order; but there is zero evidence on our symbols. Plausible, unproven.
**Next step:** test as a filter (VIX Rank ≤ 70) on existing US500/NAS100/GER40 long entries once a VIX series exists.
**Missing:** a VIX daily history.

## 4 · RULE · Gold intraday regime on yesterday's VIX (GitHub)
**Rules:** symbol = XAUUSD (source: GC=F daily via yfinance). `x = log(VIX_t / VIX_{t-1})[1]` (prior day's VIX log-return); `Expected = 0.0008179 − 0.0133197·x`; long gold at the open if Expected > 0 (VIX fell), else short; if prior-day VIX ≥ 20, force long. Exit intraday (same close) by first touch: normal regime (VIX<20) take-profit +2.5% / stop −0.1%; high-vol regime (VIX≥20) +1.5% / −0.5%; if both are touched in the bar the trade is booked as a stop-loss. Cost: 0.0002 one-way slippage only (0.04% round trip); no spread, commission or swap.
**Source:** GitHub ricardoagomes2005-dot/Vix-Backtest, `vix_back_test.py`, https://raw.githubusercontent.com/ricardoagomes2005-dot/Vix-Backtest/main/vix_back_test.py
**Evidence:** from 2020-01-01, GC=F daily, 1,551 trades, one-sample t-test p≈0.0000 (in-sample); regime breakdown over VIX buckets reported. Both regression coefficients look fitted in-sample.
**Critique:** the constants are read straight off an in-sample regression → overfit; a 0.1% stop on daily gold means frequent stop-outs and gaps are ignored by the OHLC first-touch; ambiguous bars conservatively booked as stops is fine; no spread/commission.
**Survives costs?** Gold round trip with our costs ≈ 0.15 spread + 0.07 comm + 0.1 slippage ≈ 0.32 pts (~1.5-2 bp), far inside the ~2-4 pt 0.1% stop — costs are not the problem; overfitting and the tight stop are. Unproven.
**Next step:** re-estimate the VIX-return → gold-return relation out of sample first; only then code on XAUUSD daily.
**Missing:** a VIX daily history.

## 5 · NOT-TO-TRADE · VIX/vol-futures timing rules add little (StatOasis)
**Rules:** the tested family times long/short VIX-futures positions on VIX level bands and signals. Not our symbols (needs VIX futures).
**Source:** StatOasis, "Master Volatility Futures: VIX Trading Strategies", https://statoasis.com/overfit/research/master-volatility-futures-vix-trading-strategies
**Evidence:** 4,924 daily bars 2007-01-04 → 2026-07-02, frictionless and in-sample; the best VIX-timing rule earned only 34.6% of simply staying short VIX futures; the VIX level band (20-30) dominated signal choice.
**Critique:** frictionless; VIX futures are not our CFDs; a "master" compilation that may be the site's own aggregation.
**Survives costs?** No. The useful finding is negative for VIX *timing signals* and positive for a coarse VIX *level band* as regime context.
**Next step:** do not test VIX-timing; instead use a coarse VIX band (<20 risk-on, 20-30 mixed, >30 risk-off) as context on index/gold rules.
**Missing:** a VIX daily history (and VIX futures for the original).

## Good places for future searches
- https://www.macrosynergy.com/research/vix-term-structure-as-a-trading-signal/ : VIX term structure (contango/backwardation) as a risk-on/off filter — a whole uncovered angle; returned 403.
- https://pinescriptforge.com/gc/vix-term-structure/backtest : gold/VIX term-structure backtest with cost-inclusive stats, but the page reads as AI-generated marketing (contradictory symbols, boilerplate) — treat its numbers as unverified, not evidence.
- StockCharts ChartSchool CVR pages: the full CVR family (10 variants) beyond CVR1/CVR3.
- https://github.com/topics/vix-backtest : more VIX-regime repos with code and runnable configs.
