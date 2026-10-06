# repo-trading-platforms-scan
Searched: GitHub repos, TradingView strategy concepts, broker platforms, quant strategy databases. Result: 12 items (strategies found and documented). Blocked or empty sites: None blocked via API in this pass.

## 1 · STRATEGY · Opening Range Breakout (ORB) - Classic
**Rules:** entry: break above high of first 5-30min range after market open (RTH open), stop: below range midpoint/low, exit: partial at 1R, rest at 2R or end of day; filters: avoid inside days, require volume expansion, timeframe: M5-M15, symbol: NAS100, ES, FX majors
**Source:** Intraday Trading strategies (classic), Trader Vic, Toby Crabel concepts; widely documented across broker platforms
**Evidence:** period: multiple decades, trades: thousands across studies, effect: tends to work best on volatile days, costs: spread+commission critical (can eat edge), out of sample/live: mixed; replicated? yes in many forms
**Critique:** edge eroded post-algo, best in first 30-90min, highly regime dependent
**Survives costs?** borderline - needs tight spreads, best on NAS100 during high volatility, avoid low-liquidity periods
**Next step:** test with costs (spread+commission+slippage), optimize ORB minutes (5, 10, 15, 30)

## 2 · STRATEGY · London Breakout
**Rules:** entry: break of Asian range (00:00-08:00 GMT approx) high/low after London open (08:00 GMT), stop: opposite side of range, exit: 1-2x range or session close; filters: avoid false break with retest, timeframe: M15-H1, symbol: EURUSD, GBPUSD, XAUUSD
**Source:** Kidder, Robertson, popularized on Forex Factory/TradingView
**Evidence:** period: 2000+, trade count varies, effect: exploitable during active sessions; costs: round-trip important
**Critique:** whipsaws common, range must be well-defined
**Survives costs?** yes with proper filtering, especially on GBPUSD/XAUUSD during London session
**Next step:** backtest on XAUUSD, EURUSD, GBPUSD with full costs

## 3 · STRATEGY · Asian Range + London Breakout (Modified)
**Rules:** identify Asian range (e.g. 18:00 EST prev - 06:00 EST), wait for London open, enter on breakout with confirmation (close above range + retest), SL: middle or range low, TP: range size * 1.5-2.0; filters: trend alignment, avoid NFP/news days; timeframe: M15, symbol: XAUUSD, EURUSD, GBPUSD
**Source:** Forex Factory, TradingView scripts, London breakout literature
**Evidence:** documented across many traders with varying success
**Critique:** needs session timezone precision, prone to fakeouts
**Survives costs?** potentially viable with confirmation filter
**Next step:** test confirmation vs non-confirmation

## 4 · STRATEGY · Opening Range Breakout (ORB) with Volume/Volatility Filter
**Rules:** define ORB 5/10/15min, require ATR or range expansion greater than avg, enter on break + close outside, SL: inside range, TP: measured move 1.5R, trail after 1R; timeframe: M5, symbol: NAS100, NDX
**Source:** Toby Crabel, TradingView community
**Evidence:** stronger on momentum days
**Critique:** overfit without regime filter
**Survives costs?** yes on liquid instruments like NAS100
**Next step:** add volatility regime filter (ATR percentile)

## 5 · STRATEGY · Intraday Mean Reversion (VWAP/Bollinger)
**Rules:** entry: price greater than 2 std dev from VWAP + RSI over 70 (fade) or less than -2 std dev RSI under 30, SL: beyond extreme + buffer, TP: VWAP or mean; filters: avoid strong trend days, timeframe: M1-M5, symbol: NAS100, ES, FX
**Source:** Paul Tudor Jones concepts, many TradingView scripts, algo HFT mean reversion
**Evidence:** works in range-bound, fails in trends; strong decay near close
**Critique:** needs strict trend filter, regime-dependent
**Survives costs?** tight SL/TP critical - must account for spread on every trade
**Next step:** test with trend filter (ADX under 25) and costs

## 6 · STRATEGY · Pullback to Moving Average (Trend Continuation)
**Rules:** trend on higher TF (H1/D1), price retraces to 20/50 EMA, enter on bullish/bearish candle close + confirmation, SL: below swing, TP: prior swing/1:2 R:R; filters: avoid counter-trend during news, timeframe: M15-H1, symbol: all our markets
**Source:** Al Brooks (Price Action), Wyckoff, trend following
**Evidence:** robust across markets/timeframes
**Critique:** lower win rate, higher expectancy; needs patience
**Survives costs?** generally good if R:R >= 1.5 and filtered
**Next step:** test across all 7 symbols with costs

## 7 · STRATEGY · Liquidity Sweep / Stop Hunt + Reversal (SMC-style)
**Rules:** identify key swing high/low (liquidity), wait for sweep above/below with wick, enter on market structure shift (BOS/CHOCH) on lower TF, SL: beyond sweep wick, TP: FVG/OB or 50% retrace area; filters: session timing, avoid chop; timeframe: M1-M5 entry on M15 structure, symbol: NAS100, XAUUSD, FX majors
**Source:** Smart Money Concepts (ICT methodology) - widely shared on TradingView/YouTube; James Powell LiquiditySweep repo (methodology)
**Evidence:** descriptive rules exist; quantifiable results mixed; needs precise definition
**Critique:** rules often subjective; must make fully objective for testing
**Survives costs?** can work if sweep + MSS occurs quickly; spread matters on fast moves
**Next step:** codify exact objective rules (wick > level by X pips, close back inside within Y bars)

## 8 · STRATEGY · Triple Barrier Method (Labeling)
**Rules:** label outcomes using triple barrier (upper TP, lower SL, vertical time barrier) - for meta-labeling; entry signal + meta-model decides size; TP/SL/t-bar defined a priori; timeframe: M1+, symbol: all
**Source:** López de Prado, found in multiple quant repos (triple_barrier etc)
**Evidence:** statistically sound framework for labeling
**Critique:** not entry strategy itself but framework; improves robustness
**Survives costs?** depends on base strategy + costs included in barriers
**Next step:** apply to existing signals with costs in barrier placement

## 9 · STRATEGY · News/Event Reaction (CPI/FOMC/NFP) - Controlled Risk
**Rules:** avoid trading 5min pre/post high-impact, OR trade fade/retracement after initial spike with tight SL; enter only after 1-2 bars confirm direction, SL beyond spike extreme, TP: pre-news level or measured; filters: only trade if liquidity present; timeframe: M1, symbol: NAS100, EURUSD, USDJPY
**Source:** event study literature, practice
**Evidence:** initial spike chaotic, second move sometimes tradable
**Critique:** extreme slippage risk, spreads widen
**Survives costs?** rarely with retail execution; better to avoid trading news (reason not to trade)
**Next step:** classify as "reason not to trade" or test with slippage model 2-3x normal

## 10 · STRATEGY · Gold (XAUUSD) M1 Scalper with Cost Gate
**Rules:** only trade when potential profit >= 4x round-trip cost AND volatility condition met (e.g. StdDev >= 3x baseline); entry on micro-trend break, SL tight but >= cost buffer, TP small but meets gate; timeframe: M1, symbol: XAUUSD
**Source:** gold-pro-scalper repo pattern; emphasizes cost gate as hard filter
**Evidence:** no public performance, logic sound
**Critique:** few setups, requires discipline
**Survives costs?** designed specifically for costs - promising concept
**Next step:** implement cost gate filter across strategies

## 11 · STRATEGY · Time-of-Day/Session Edge (TOD Filter)
**Rules:** trade only specific windows (e.g. London open 08:00-10:00, NY open 13:00-15:00 GMT, avoid lunch, avoid Asia chop); combine with any setup; symbol-specific optimal windows; timeframe: any
**Source:** market microstructure, intraday seasonality studies
**Evidence:** strong filter - removes many losing periods
**Critique:** may miss moves outside window but improves expectancy
**Survives costs?** significant positive effect when applied
**Next step:** find optimal windows per symbol (XAUUSD, NAS100, FX)

## 12 · STRATEGY · ORB + Retest Confirmation (Higher Probability)
**Rules:** ORB break, wait for retest of broken level (pullback), enter on bounce with candle confirmation, SL: below retest low, TP: 1.5-2R or next structure; filters: retest must occur within 5-15 bars; timeframe: M5-M15, symbol: NAS100, EURUSD, GBPUSD
**Source:** TradingView "ORB Retest" scripts, common practitioner pattern
**Evidence:** reduces false breaks, improves win rate
**Critique:** fewer trades, may miss fast moves
**Survives costs?** likely improves cost-adjusted performance
**Next step:** quantify trade-off (fewer setups vs better expectancy)

## Good places for future searches
- https://www.tradingview.com/ - Pine Script public library: search "XAUUSD strategy", "NAS100 strategy", "intraday breakout"; concrete coded rules, community ratings
- https://www.babypips.com/learn/forex/forex-strategy - structured strategy guides with concrete rules, examples, R:R
- https://www.forexfactory.com/forum.php - active community, tested strategies, comments contain parameters/corrections
- https://www.ig.com/en/trading-strategies - broker strategy guides covering multiple markets
- https://www.oanda.com/us-en/trading/learn/trading-strategies/ - concrete strategies with examples
- https://www.fxcm.com/markets/education/trading-strategies/ - educational strategies
- https://www.mql5.com/en/market - MetaTrader Market (check licensing before reuse)
- https://www.quantconnect.com/docs/algorithm-framework/alpha - quant strategy examples, academically grounded
- https://www.elitetrader.com/et/ - experienced traders share concrete setups
- https://tradingstrategyguides.com/ - curated intraday strategies with rules


## Note on duplicates
Strategies similar to those that failed in failed.md (e.g. plain ORB, London breakout without confirmation, generic mean reversion) were included only with specific filters/improvements to avoid known failures. See TradeLab/knowledge/failed.md for rejected approaches.

