# mql5-usdjpy-audusd-usdcad-h1-h4-rules
Searched: MQL5 CodeBase, MQL5 Market, cTrader Store and ProRealCode strategy library. Result: 5 items. Blocked or empty sites: none (MQL5 backtest images and cTrader screenshots carry no readable numbers).

## 1 · STRATEGY · AUDUSD Linear Regression Range Reversion (H1, MQL5 Market)
**Rules:** AUDUSD H1. Long setup: the Open two bars ago is below the Lower Bollinger Band (period 50, deviation 2.4, price close); short setup: the Open two bars ago is above the Upper Band. Entry is a pending STOP order, not a market fill: Buy Stop at LinReg[1] + SmallestRange[2]; Sell Stop at LinReg[1] − BiggestRange[2] (Linear Regression period 17; SmallestRange/BiggestRange period 68). Pending orders stay valid 36 bars and may be replaced. Stop loss = 1.9 × ATR(35). Profit target = 5.6% (as written). Time exit after 14 bars; forced Friday exit at 19:00. No daily trade cap, duplicate trades disabled, all parameters shipped pre-optimized.
**Source:** Tomas Vanek (atohm), "Audusd Linear Regression Range Reversion Strategy", MQL5 Market product 161507, https://www.mql5.com/en/market/product/161507
**Evidence:** Author states a test on AUDUSD H1 from 2 Jan 2015 to 22 Aug 2025 (~10.6 years), then several out-of-sample and a dedicated "TRUE OOS" validation. No trade count, profit factor, drawdown, spread or commission is published; the screenshots are not readable as numbers.
**Critique:** A 10.6-year test that reports only "we validated it" is weak evidence; a 5.6% target (rather than a % of entry price or ATR) is odd and may be an artefact; a pre-optimized StrategyQuant build can still overfit 2015–2025 even after OOS splits.
**Survives costs?** Plausible but unproven: the AUDUSD round trip is ~1.1 pips (0.00011) and an H1 ATR(35) is ~10 pips, so the 1.9-ATR stop is ~19 pips and costs are ~6% of the stop — payable if the edge is real, and our engine cannot test it as written (next).
**Next step:** TradeLab cannot import this: the vocabulary has no linear regression and no smallest/biggest-range function. Decide whether to add `linreg` and a range function; until then, test only the core (Open[2] beyond BB(50, 2.4)) with the 1.9-ATR stop and 14-bar time exit. No file.

## 2 · NOT-TO-TRADE · ADX Trend Pullback EA (H1, MQL5 CodeBase)
**Rules:** Any single liquid symbol, H1 by default. Signals on closed bars, one per bar, one position at a time. Long: ADX(14) on the previous bar > 25 and higher than the bar before it, +DI(prev) > −DI(prev), and the distance from close to EMA(20) measured in ATR(14) units was ≥ 0.5 on the earlier bar and dropped below 0.5 on the previous bar. Short is the −DI mirror. Stop = 1.5 × ATR(14, previous bar); target = 2 × the stop.
**Source:** Duy Van Nguy (WazaTrader), "ADX Trend Pullback EA", MQL5 CodeBase 73958, https://www.mql5.com/en/code/73958
**Evidence:** Free educational EA, published 14 Jun 2026, 8,241 views. No backtest, trade count or cost settings; the two comments praise it as a template without numbers.
**Critique:** It is the EMA-pullback + ADX-trend family this lab has already failed three times: ema_pullback (3Y −0.10R/tr on 9,612), supertrend_adx (3Y −0.06R/tr on 5,185), us500_ema_adx_trend (10Y −0.19R/tr). The vendor publishes nothing that would separate it from those.
**Survives costs?** No reason to expect so: a pullback into a moving average is a high-frequency, small-edge pattern, and our own tests put the family below zero after costs.
**Next step:** None; no file (near-duplicate of a failed family).

## 3 · NOT-TO-TRADE · USDJPY 3-candle reversal with ADX + ATR filter (H1, ProRealCode)
**Rules:** USDJPY H1, spread 1.5 pips. Buy when the last 3 bars all closed above their open and SMA(5) > SMA(100); sell the mirror (3 lower bars, SMA(5) < SMA(100)). Both sides need ADX(14) > 25 and ATR(14) > 10 (ATRmin). Enter at market; target = 7 × ATR(14); stop = 14 × ATR(14); size = round(100 / ATR(14)).
**Source:** Francesco78, "USDJPY 3candles and reversal strategy with ADX and VOL filter", ProRealCode, https://www.prorealcode.com/prorealtime-trading-strategies/usdjpy-3candles-reversal-strategy-adx-vol-filter/
**Evidence:** Author shows a 70/30 walk-forward image and calls it "quite nice". In the comments he concedes that with the session flatten on ("flatbefore/flatafter") the results are negative, and another user reports tick-by-tick testing is negative (positive only without tick-by-tick); several users cannot reproduce any trades on FX.
**Critique:** The positive result depends on non-tick fills the author himself walks back; the direction filter is only SMA(5)/SMA(100) with ADX; and it is the consecutive-bars reversal family already rejected here (three_amigos, 3Y −0.06R/tr on 3,181; cp_three_bar_reversal, rejected).
**Survives costs?** No: fading 3 same-colour H1 bars is a small edge, and with a 14-ATR stop / 7-ATR target against USDJPY's ~0.0165 round trip it cannot clear costs; every published reproduction is negative.
**Next step:** None; no file.

## 4 · LEAD · Last Order Portfolio (H1, six pairs, MQL5 Market)
**Rules:** unknown (each rule set is closed). 16 independent rule sets trade USDJPY, EURUSD, AUDUSD, GBPUSD, USDCHF and USDCAD from a single H1 chart; each was developed and "frozen" separately with its own stop.
**Source:** Nobuyuki Nishihara, "Last Order Portfolio", MQL5 Market product 196146, https://www.mql5.com/en/market/product/196146
**Evidence:** Author claims 23 years of Dukascopy tick data behind every rule; sold as a 399 USD lifetime licence capped at 300 copies. No per-rule trade count, PF or drawdown is published as text.
**Critique:** A 16-rule-set portfolio is hard to audit and easy to curve-fit per pair; "one chart" and Dukascopy ticks are sales framing, not evidence.
**Survives costs?** Unknown; 23 years of ticks is the right length, but no numbers are given to check.
**Next step:** Ask for per-rule trade counts and a live signal, or reverse-engineer the free demo.

## 5 · LEAD · cTrader "USDJPY FX ALGO" (H1, cBot)
**Rules:** unknown (compiled C#, source not included; the page says the implementation logic is not disclosed).
**Source:** DATARUMALGORITHMICA, "USDJPY FX ALGO", cTrader Store product 3196, https://ctrader.com/products/3196
**Evidence:** Store page: USDJPY H1, tested on FP Markets, profit factor 1.26, max drawdown 29.46% (Version 1.0, Jan 2026); 60 sales, 0 reviews. The description quotes an example USD/JPY 1h backtest of ~24 months with "up to 366%" cumulative return and mentions Monte-Carlo evaluation.
**Critique:** 366% over two years does not sit with a profit factor of 1.26 and a 29.5% drawdown (a PF near 1.3 needs heavy leverage/compounding to do that); no trade count, no reviews, compiled and opaque.
**Survives costs?** Unknown; a PF this close to 1 can be erased by costs, and the return claim is internally inconsistent.
**Next step:** Ask for the parameter file and a live signal; treat the 366% as unverified.

## Good places for future searches
- https://quantmonitor.net/audusd-linear-regression-range-reversion-h1/ : StrategyQuant source for item 1; may show the trade count and OOS split that the Market page omits.
- https://www.mql5.com/en/code/24112 : "One Hour Stoc Trader" (aharontzadik1), H1 stochastic + hour-of-day for USDCAD/USDJPY/AUDUSD; parameters not stated, and stochastic-extreme reversion is already failed here — only worth a look for the hour filter.
- https://www.mql5.com/en/market/product/131697 : CadusFX USDCAD H1 (MACD + ATR, SL 129 / TP 71 pips); rules not exact, MACD families already failed here.
