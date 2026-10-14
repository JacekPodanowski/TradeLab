# prorealcode-index-fx-h1-strategy-scan
Searched: ProRealCode library and strategy pages (prorealcode.com), the ProRealAlgos backtest index, a few ProRealTime docs; read the library index and every strategy page cited below (about 12 pages). Result: 5 items (1 with a draft file). Blocked or empty: several guessed ProRealCode slugs 404; the ProRealAlgos per-strategy pages were not opened.

## 1 · STRATEGY · DAX H4 day-trade with the trend (200-SMA + MACD)
**Rules:** GER40, H4. At/after 09:00 broker time (author says GMT+1), long if close > SMA(200) and MACD(12,26,9) line > 0; short if close < SMA(200) and MACD line < 0. Stop 1%, target 3%. Flatten at 21:00 (`DEFPARAM flatafter = 210000`). No day filter. Spread 1 point.
**Source:** Doctrading (Marc), "Day-Trading the DAX with the Trend", https://www.prorealcode.com/prorealtime-trading-strategies/day-trading-dax-trend/, Apr 30 2016.
**Evidence:** Author: positive on H4 over "the last 10 years" with a 1-point spread; NOT profitable before (~2014, when the DAX CFD hours changed); the take profit is rarely hit (most exits are the 21:00 flatten); backtest max 8 consecutive losses. Commenters report a 2009-2012 flat stretch and an 8/9-loss drawdown. The article image shows long+short; the code does both.
**Critique:** No out-of-sample; one long flat stretch (2009-2012) inside the "10 years positive" claim; close>SMA(200) and MACD>0 on H4 are near-duplicates (one trend condition twice); a 1%/3% both-side bracket needs a >~25% win rate after costs.
**Survives costs?** GER40 round trip ~ spread 1.2 + 2x slippage 0.6 = 2.4 points (~0.01% at 22000); the 1%/3% brackets dwarf it, so costs are not the killer — the regime dependence is.
**Next step:** Backtest exactly (both sides, 1-point spread) on 10y GER40 H4; split 2009-2012 / 2013-2016 / post-2016.
**File:** strategies/dax_h4_trend_ma200_macd/v1.tsf.yaml

## 2 · STRATEGY · Big Three (3-MA stack + reversal candle), DAX H1
**Rules:** DAX30, H1, spread 2.9. Long: low > SMA(20) and low > SMA(40) and low > SMA(80) AND a bullish reversal candle (close[1]<close[2], close>close[1], close>open), with a breakout of the highest high over CP=3 bars. Short is the mirror. Stop: distance to the 80-SMA, clipped to 30-80 points (long) / 5-60 (short). Target: stop x 2.6 (long) / 2.5 (short). Signal exit: close crosses the 80-SMA. Time exit: 78 bars if long-and-in-profit, 66 if long-and-losing, 60/54 for shorts. MFE trailing stop, 1.5% (long) / 1% (short) steps.
**Source:** BC, "Big Three Trading Strategy", https://www.prorealcode.com/prorealtime-trading-strategies/big-three-trading-strategy/, Nov 14 2017; original idea from tradingstrategyguides.com.
**Evidence:** A walk-forward analysis is attached (image only — no numbers in the text); settings "optimized"; 1120 downloads; the 9-year thread has only "robot optimized for DAX30".
**Critique:** The breakout test `high >= highest[3](high)` includes the current bar, so it is always true — the breakout half of the "Big Three" is inert and the system is really 3-MA alignment + reversal candle; the stop cap, side-specific R and four profit-dependent time exits are fitted with no published numbers; the MFE trail needs money management.
**Survives costs?** The source assumes a 2.9-point spread (more than our 2.4-point round trip); a trend/MR blend on H1 must clear ~4x that per trade — marginal, and unproven without the WF numbers.
**Next step:** No file — the clipped dynamic stop, side-specific R-target, MFE trail and branched time exits are outside the engine. First re-run the author's own walk-forward.
**File:** none (rules above)

## 3 · STRATEGY · EURUSD volatility breakout (also DAX), EURUSD H1 / M30
**Rules:** EURUSD (author also cites DAX), H1 (period 72 H1 bars = 3 days) and an M30 variant. dailypricerange = previous day's high − low; averagerange = average[72](dailypricerange). atr = ATR[1](close). Long if atr >= 0.9 x averagerange and close >= open; short if atr >= 0.9 x averagerange and close < open. Target = averagerange x 1.9 (price). Time exit after 9 bars. No stop. No order cumulation.
**Source:** Francesco78, "EURUSD volatility breakout strategy", https://www.prorealcode.com/prorealtime-trading-strategies/eurusd-volatilitybreakout-strategy/, Jun 6 2017.
**Evidence:** Walk-forward results attached (image, no numbers in the text); author claims "nice results" on EURUSD and DAX on H1/M30.
**Critique:** No stop — a loser runs until the 9-bar exit; ATR[1] is a single-bar true range (very noisy); l=0.9, b=1.9, a=9 are optimised; the `notmonday` variable is computed but never used, so the text's day filter does nothing.
**Survives costs?** EURUSD round trip ~ 0.00002 + 0.00007 + 2x0.00002 = 0.00013 (~1.3 pips); the target (~110-150 pips) is far above it — cost is not the obstacle, tail risk from no stop is.
**Next step:** No file — an average of a daily-range series and a dynamic price target are not expressible. Offer it as a formation, or test with an ATR proxy for the daily range and an added stop.
**File:** none (rules above)

## 4 · STRATEGY · Impulse Momentum, Nasdaq H1 & H4
**Rules:** NAS100 (author: also stocks), H1 and H4, long only. fastMA=SMA(9), slowMA=SMA(21). priceMom=13-bar ROC; volMom=13-bar volume change; dmFilter=1 when (high−high[1]) > (low[1]−low) > 0; volRatio = volume / SMA(21)(volume); impulsePower = (high−low) / SMA(5)(high−low); normMom and normImpulse are min-max normalized over 13 bars; signal = (normMom x2 + normImpulse x3)/5, signalMA = SMA(8)(signal). Enter long when signal > signalMA AND signal > 0.7 AND volRatio > 1.2 AND impulsePower > 1.8 AND dmFilter = 1 AND fastMA > slowMA. Stop 1%. Exit when signal < signalMA OR close < fastMA.
**Source:** Thibauld Robin, "Impulse Momentum Strategy For The Nasdaq H1 & H4", https://www.prorealcode.com/prorealtime-trading-strategies/impulse-momentum-strategy/, Jan 23 2025.
**Evidence:** None — no backtest numbers and zero comments on the page.
**Critique:** Two independent volume inputs carry the "impulse"; the cutoffs 0.7 / 1.2 / 1.8 are round numbers; the rolling min-max normalisation divides by (high−low) with no guard, so it is undefined on flat bars; long-only on a rising index flatters the result.
**Survives costs?** NAS100 round trip 1 + 2x0.5 = 2 points, plus swap −3.5 if held overnight; with no published stats and volume-only filters, it cannot be judged here.
**Next step:** No file — the engine has no volume field and no rolling min-max operator. Revisit only if volume is added, or test a price-only variant.
**File:** none (rules above)

## 5 · NOT-TO-TRADE · "Riding the trend" / averaging-down accumulation grids (US500, DAX)
**Rules (US500 "riding the trend", Daily):** long when close > SMA(125) and SMA(125) rising and close < SMA(14), buy 5 contracts at a stop above the prior high; then keep adding 5 contracts whenever close > SMA(200) and the last entry sits ≥1 point above price, up to 5 adds (CumulateOrders=true, up to 25 contracts); exit long when close > SMA(14); a single stop loss of 100 points. Short mirror using RSI(2) > 90. Same family: "Index/bond ... antimartingala accumulation", "DAX mini contrarian accumulation (sellshort) tf=12h", "DAX M15 long wave diver with grid".
**Source:** JR1976, "SP500 - riding the trend", https://www.prorealcode.com/prorealtime-trading-strategies/sp500-riding-the-trend/, Sep 4 2017.
**Evidence:** The author's own equity screenshot is self-contradictory — commenters note the chart is "US 500 cash, Daily, before 1999-2018" while the detail window is "France 40 cash, H4, 2013-2017"; the author concedes a copy/paste error. Commenters report the system "breaks after a few positions" on US500 daily; only a handful of trades over the whole history.
**Critique:** It averages down into losers up to 25 contracts against one shared 100-point stop; drawdown is unbounded in position terms and the "controlled" averaging is the risk, not the edge. Evidence is contradictory.
**Survives costs?** US500 round trip ~ 0.5 + 2x0.3 = 1.1 points, plus swap −1/night long for a multi-day grid; cost is secondary — the sizing is the account-killer. Do not trade.
**Next step:** None (exclude). Use only as a cautionary anti-martingale note for known.md.
**File:** none (not to trade)

## Good places for future searches
- https://strategies.prorealalgos.com/ — 177 ProRealTime strategies rewritten to one standard with real backtests across DAX40, NAS100, US500, EURUSD, USDJPY, both winners and losers; the "ger40 dual-MA" origin; not blocked, but per-strategy pages were not opened.
- https://www.prorealcode.com/prorealtime-trading-strategies/adx-strategy-with-nasdaq-30-minutes-timeframe/ — NAS100 M30, exact: long when DI+ (7) crosses above 26 and ADX(7) > 16, or ADX(7) crosses above 16 and DI+ > 26; Mon-Wed only; exit Thu 17:50; SL 600 / TP 200 points. (M30, off this topic's H1/H4.)
- https://www.prorealcode.com/prorealtime-trading-strategies/nasdaq-misilh1longs/ — NAS100 M5 with H1 context, exact rules and an attached walk-forward. (M5.)
- https://www.prorealcode.com/prorealtime-trading-strategies/1-per-week-on-nasdaq100/ — NAS100 M5, Monday-open snapback (limit buy 1% below Monday open, breakeven after +0.5%, time stop Friday); a commenter claims 13 profitable years, but 5-min.
- https://www.prorealcode.com/prorealtime-trading-strategies/four-ema-trading-strategy-for-dax-long-only/ — DAX M3 long-only EMA(2/4/20/75) + ATR filter; a commenter reports the edge exists only in-sample (positive from 2020 only) — a research framework, not plug-and-play.
- https://www.prorealcode.com/prorealtime-trading-strategies/eurusd-daily-timeframe-simple-trading-strategy — EURUSD Daily, SMA(7) + candle colour + day/month seasonality filters, 2-pip spread; daily, so context only.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `dax_h4_trend_ma200_macd` (strategy): Imported: `strategies/dax_h4_trend_ma200_macd/v1.tsf.yaml`, untested; the Lab tests it by itself
