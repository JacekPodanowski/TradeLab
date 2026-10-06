# long-timeframe-strategies-1h-1d
Searched: GitHub REST API (5 repo search calls + 5 repos read to source level), TradingView script listings (/1h/, /4h/, /daily/, /swing/, /weekly/, /monthly/), QuantConnect Strategy Library index. Result: 36 items. Blocked or empty sites: none.

> **PER USER INSTRUCTION — EXTEND THE SYMBOL LIST.** The user explicitly asked this search to cover strategies for
> longer timeframes (1h and 1d) "even for the symbol we don't trade now", and to state in the report that the symbol
> list should be extended. Items below therefore include symbols outside our current 7 (USDCAD, GBPJPY, BTC/ETH/SOL/BNB,
> US index ETFs/futures, commodity futures, single stocks). Manager to decide which get added to the testable universe.
> Note: 1h/1d holds pay overnight swap on our CFDs — every item below is judged against that.
>
> **PER USER REQUEST (follow-up) — WEEKLY/MONTHLY ADDED "JUST FOR FUN AND RESEARCH" (items 27–36).** These are longer-timeframe
> (W1/MO1/monthly-rebalance) leads explicitly requested for research/curiosity, not for the live intraday book. Several
> hold for weeks/months, which on our CFDs means swap dominates; treat them as research candidates and methodology
> references, not trade-ready.

## 1 · STRATEGY · Spike Trader — fade daily spikes, USDCAD D1 (EarnForex EA)
**Rules:** (code, SpikeTrader.mq4) on D1: SELL when bar[1] high > high of each of the 3 prior bars AND (high[1]-high[2])/high[2] ≥ 0.003 AND close in bottom 50% of the bar (ThirdOrHalf=0.5); BUY is the mirror. No SL/TP. Exit = opposite signal or after Hold=11 bars. Entry/exit via market orders at next tick after bar close.
**Source:** https://github.com/EarnForex/Spike-Trader (EA from May 2012 Currency Trader magazine idea).
**Evidence:** "long-term profit" claim, one backtest screenshot, no numbers, no costs, no period → unknown.
**Critique:** no published equity; pure reversal-with-time-exit, no stop; the 0.3% "spike vs prior bar" filters count.
**Survives costs?** D1 holds for ~11 days = heavy swap on USDCAD; gross edge must exceed swap+spread+roll each trade. Unknown.
**Next step:** replicate on USDCAD (and XAUUSD/NAS100 daily — a spike fade that worked on D1 CAD is symbol-agnostic) M1 data, next-bar-open fill, charge swap.

## 2 · STRATEGY · Adaptive Trend Strategy — daily 200-EMA regime trend on BTC/ETH/SOL (freqtrade)
**Rules:** (AdaptiveTrendStrategy.py, read) timeframe 1d, long-only, per-pair. Entry A: close crosses above EMA200 (reclaim). Entry B (bull-pullback): close > EMA200 AND EMA50 > EMA200 AND prior low touched EMA50×1.02 AND close back above EMA50 AND green candle. Exit: close < EMA200. Stops: 50% sl (disabled), 100% roi (disabled) — pure trend exit. Tunables: EMA fast 20–60 (def 50), slow 150–250 (def 200), ADX≥20, RSI cap 70, vol_mult 1.2 (listed in README hyperopt ranges, mostly unused in actual entry code).
**Source:** https://github.com/learn-dumboo24/adaptive-trend-strategy
**Evidence:** +153% total / 12% max DD, 2021-01 to 2026-05, BTC+ETH+SOL, ~10–30 trades/yr, Binance fees. Hyperopt 500 epochs — in-sample optimum, no OOS split. freqtrade cost model (taker fee).
**Critique:** regime gating on EMA200 is the whole edge; in-sample tuned; few params (good); paper-rolling since before publish.
**Survives costs?** Yes on design (few trades, daily, crypto); swap ~0 on crypto spot, but our BTC CFD charges swap — test with it.
**Next step:** add BTCUSD 1d regime trend; on our M1 feed build daily bars; entry next-day open after signal.

## 3 · STRATEGY · Crypto swing rule-sets — 8 daily swing systems, BTC/ETH/SOL/XRP/DOGE (framework, no costs)
**Rules:** (strategies.py, read) all D1, re-buy/sell-off percentages. fixed_threshold: sell +3%, re-buy on −3% dip or 10 flat days. trailing_stop: sell on 5% trail from peak (after >1% gain), re-buy −3%/10 flat days. rsi_swing: sell RSI14 ≥70 & ≥2% gain, buy ≤35. bollinger_mean_revert: sell close ≥ upper BB(20,2σ) & >1% gain, buy ≤ lower. adaptive_volatility: thresholds scale with ATR/price (vol_ratio clamp 0.5–3.0). ma_crossover_swing: hold only when SMA10 > SMA30, sell at +3% or trend loss. dca_swing: periodic buys + sell threshold (skip). grid_trading: excluded (grid family banned).
**Source:** https://github.com/DTennant/crypto-swing-backtest
**Evidence:** none committed — data gitignored, zero results files, Yahoo OHLCV, no fee/spread model. Claims absent.
**Critique:** toy engine; useful as the *test matrix* — 6 clean daily swing shells to run on BTCUSD.
**Survives costs?** %-thresholds (3–5%) vs ~0.05% BTC cost: wide margin, but no proof.
**Next step:** run the 6 non-grid shells on BTCUSD M1-built daily bars, next-open fills, swap + spread; compare vs buy-and-hold.

## 4 · NOT-TO-TRADE · SMA 50/200 trend on BTC 4h (and full settings grid) — a published honest negative
**Rules:** (backtest.py/backtest2.py README) hold when SMA50 > SMA200 on closed 4h bars, sell when below; tested SMA 7/25–50/200, 1h/4h/daily, trend filter, 5% stop, fees+slippage, last 30% of data held out as "unseen".
**Source:** https://github.com/ayhanturan167/binance-tr-trend-bot
**Evidence:** 6y BTC 4h, best config (50/200) +331% vs buy-and-hold +681%, max DD 58.6%; fast settings −88%; **every** config lost money in the last 30% (bear) segment. Fees + slippage modelled.
**Critique:** the model of how to report honestly (states upfront it lost); overfitting on 2y windows shown to not survive longer data.
**Survives costs?** No — adds nothing over trend-following we already test (donchian_trend, tsmom_12m both live/failed).
**Next step:** use as a falsification control when testing any daily BTC MA-cross; do not re-derive it.

## 5 · STRATEGY · RS55 relative-strength daily swing, single stock (TATAMOTORS)
**Rules:** (swing_logic.py, read) daily bars. Entry: RS55 = 55-day rel ret vs benchmark > −0.02 AND RSI14 > 40 AND close > 98% of 20-day swing high. Stop 1×ATR; target 2×ATR; exit also on RSI < 50.
**Source:** https://github.com/yashpurohit99/swing-trading-backtest
**Evidence:** one backtest CSV/report for TATA Motors only; no period or win-rate extracted; no costs stated.
**Critique:** single name, in-sample; the RS55-vs-benchmark gate is the interesting bit (rel strength on daily).
**Survives costs?** Stop is 1×ATR daily — fine vs swap if daily-to-weekly holds.
**Next step:** port the RS55 gate to NAS100/BTC/XAUUSD daily (benchmark = own daily series vs its 55d mean, or vs index) and the 1ATR/2ATR bracket.

## 6 · STRATEGY · Bitcoin SuperFlip — Supertrend + EMA200 trend, BTCUSD 1h
**Rules:** (listing description) BTC 1h: ATR-based Supertrend flip = trend signal; long only when close > EMA200 (trend filter); optional ADX to filter choppy entries; exit opposite. **Revisits failed line:** supertrend_adx (archived, 3Y −0.06R/tr on 5,185 trades) — new evidence: the EMA200 regime gate on top of Supertrend, and on 1h not the original TF. State that plainly.
**Source:** https://in.tradingview.com/scripts/1h/?script_type=strategies (script "Bitcoin SuperFlip | Supertrend EMA Trend-Following Strategy", blitz_locked4793)
**Evidence:** none published in listing.
**Critique:** trend-with-filter class we already know is weak on our book.
**Survives costs?** 1h entries, multi-hour holds: swap cost real. Doubtful.
**Next step:** treat as a falsification of the Supertrend+EMA200 combination on BTCUSD; cheap to add to a daily/1h sweep.

## 7 · STRATEGY · Crypto RSI(100–200) + RVI long-only trend
**Rules:** (listing description) crypto, 1h+ (author: long TF). Entry: RVI in buy zone AND RSI(long length 100–200) crosses above its overbought level. Exit: RVI in sell zone AND RSI crosses under oversold level. Long-only.
**Source:** https://in.tradingview.com/scripts/1h/?script_type=strategies (script "Crypto RSI with RVI Strategy", exlux2369)
**Evidence:** none.
**Critique:** long-period RSI ≠ failed RSI(2); "overbought level" is a driftless stationary-style long filter, closer to momentum. Two exact knobs testable; no numbers.
**Survives costs?** Long-hold bias, few signals → swap is the only threat; likely fine vs crypto costs.
**Next step:** on BTCUSD 1h: RSI(150) > 70 cross + RVI(?) — RVI window unspecified; fix an RVI(14) buy-zone default, test long-only, next-open fills, swap.

## 8 · LEAD · RSI strategy EUR/USD 1H "700%"
**Rules:** (listing) EURUSD 1h, RSI-based, "over 700% annually".
**Source:** https://in.tradingview.com/scripts/1h/?script_type=strategies (script "RSI Strategy EUR/USD 1H 700%", Eliphaz1251)
**Evidence:** marketing headline only, no rules, no period.
**Critique:** classic TV claim; not actionable without the source script's defaults.
**Survives costs?** Unknown.
**Next step:** if the full script is fetched later, extract RSI length/thresholds; otherwise drop.

## 9 · STRATEGY · Daily High/LOW breakout + MA + Chaikin Money Flow
**Rules:** (listing description) daily. Long when close crosses above previous-day high AND close > MA AND Chaikin Money Flow > 0; short mirrored. Exit when close crosses back under (long) MA.
**Source:** https://in.tradingview.com/scripts/daily/?script_type=strategies (script "Daily HIGH/LOW strategy", exlux1)
**Evidence:** none.
**Critique:** the previous-day breakout half is the failed pdh_pdl_break_continuation family — but here it is *confirmed* by a close>MA + positive CMF (flow) gate, which is the genuinely new filter.
**Survives costs?** Daily holds — swap cost central.
**Next step:** test the close-above-yesterday-high + close>MA20 + CMF>0 combo on XAUUSD/NAS100 daily; note recomputing PDH-break with flow filter tests whether the failed family missed a filter.

## 10 · STRATEGY · QQQ daily mean reversion — 3-candle exhaustion
**Rules:** (listing description) daily, symbol-agnostic, tuned on QQQ: three consecutive bearish candles followed by a strong bull candle → long; exit at close above prior highs; SMA filter blocks shorts; MA length and "strong move" length are inputs.
**Source:** https://in.tradingview.com/scripts/daily/?script_type=strategies (script "Mean reversion", stormis117)
**Evidence:** "works well with QQQ daily" — none.
**Critique:** 3-down-then-strong-up on daily ≈ nas100_three_down_days (failed: 112 events, −0.07R) but with an entry-trigger bar and an exit-at-prior-highs instead of a time exit — distinct, testable.
**Survives costs?** Daily, few trades; swap must be charged.
**Next step:** NAS100 daily: long after 3 down-days if next bar is a strong bull close (>median range), target close>10-day prior high, SMA20 filter.

## 11 · STRATEGY · Heikin-Ashi MTF alignment — D1+W1+MO1 long/short
**Rules:** (listing description) all three of daily, weekly, monthly HA candles green → long; all red → short; exit when any one of the three flips. Timeframe 1d+.
**Source:** https://in.tradingview.com/scripts/daily/?script_type=strategies (script "Heikin Ashi MTF Strategy", SoftKill211)
**Evidence:** none.
**Critique:** triple-HA alignment is a slow trend regime filter; HA smoothing makes entries late, exits late — cheap, few trades, that's the point.
**Survives costs?** Multi-week holds: swap dominates; on EURUSD/GBPUSD negative swaps add drag.
**Next step:** test on NAS100/BTCUSD daily: all-3-HA-colour-aligned long, exit any-flip; watch swap in the cost model.

## 12 · STRATEGY · Doji swing — stop orders at doji extremes, 4h–1D
**Rules:** (listing description) after a doji star on 4h–1D: stop-long at doji (or prior candle) high, stop-short at doji low; optional volume-average filter; SL/TP built in.
**Source:** https://in.tradingview.com/scripts/daily/?script_type=strategies (script "Doji swing strategy", SoftKill212)
**Evidence:** none.
**Critique:** "stop at pattern extreme" = breakout-retest family (failed) but the doji-as-pivot condition is narrow and on HTF.
**Survives costs?** Unknown; entry triggers must beat next-open+slippage.
**Next step:** if kept, only with the volume filter and on daily; flag as near-dup of breakout_retest_pd_level.

## 13 · STRATEGY · Parabolic SAR swing, GBPJPY D1 (extended symbol)
**Rules:** (listing description) GBPJPY daily: PSAR below candle → long; exit when close crosses under PSAR; mirrored short. Optimized values in script.
**Source:** https://in.tradingview.com/scripts/daily/?script_type=strategies (script "Parabolic SAR Swing strategy GBP JPY Daily", SoftKill212)
**Evidence:** none.
**Critique:** pure PSAR flip = trend-following; GBPJPY is a new symbol for us and a classic convergence trend pair; swap/pip-cost check needed.
**Survives costs?** GBPJPY spread+swap; daily holds.
**Next step:** only if the symbol list is extended to JPY crosses; harvest the exact step/acceleration defaults from the script source.

## 14 · STRATEGY · US Market Long Horizon Momentum — 18-month time-series momentum, SPY 4h/D1
**Rules:** (listing description) 18-month time-series momentum (own past return, not cross-sectional); long US index ETFs/futures (SPY demo, 4h/daily); flip/step aside when 18-mo momentum turns negative. Defaults: 18-month lookback.
**Source:** https://in.tradingview.com/scripts/swing/?script_type=strategies (script "US Market Long Horizon Momentum", exlux)
**Evidence:** none published in listing.
**Critique:** **Revisits tsmom_12m** (already in the live test book) with new evidence: 18-mo period and on index ETFs. Note: tsmom_12m is already being tested; only bring this if the 12-mo test fails and the 18-mo variant is wanted.
**Survives costs?** Year-plus holds — swap dominates; suited to futures/ETF (no swap) not our CFDs.
**Next step:** park unless tsmom_12m fails; then re-test with the longer window.

## 15 · STRATEGY · Gold 12h — monthly-VWAP + MACD histogram + SMO oscillator
**Rules:** (listing description) XAUUSD on 12h bars: long when close > monthly VWAP AND MACD histogram rising AND SMO oscillator > 0; short mirrored; exit on condition flip/TP-SL.
**Source:** https://in.tradingview.com/scripts/swing/?script_type=strategies (script "Full Swing Gold Vwap Macd SMO Strategy", exlux)
**Evidence:** none.
**Critique:** daily-VWAP-reclaim failed (vwap_reclaim_continuation) and monthly VWAP is a different, trend-filter object — flag plainly. SMO is proprietary; substitute ROC/RSI long-length.
**Survives costs?** 12h holds on gold = 1 swap per day; gold swap typically small but charge it.
**Next step:** on XAUUSD daily-built bars, monthly VWAP gate + MACD(12,26,9) hist increase + long-length RSI>50 substitute.

## 16 · STRATEGY · EURUSD 4h Outside-bar + Klinger + HMA + LSMA
**Rules:** (listing description) EURUSD 4h+: long when current high > prior high AND current low < prior low (outside bar) AND Klinger oscillator positive AND close > LSMA AND bull candle; short mirrored.
**Source:** https://in.tradingview.com/scripts/swing/?script_type=strategies (script "Advanced OutSide with HMA and Klinger Forex Swing strategy", exlux)
**Evidence:** none.
**Critique:** outside-bar breakout flags = wide_range_bar_followthrough family (failed) + expanding-bar flags; the Klinger+LSMA confirmation is the novel part.
**Survives costs?** 4h holds on EURUSD — spread small, swap 4-hold days.
**Next step:** EURUSD 4h: outside-bar + Klinger>0 + LN-regression close position; test vs the unfiltered outside-bar baseline (difference = the filter's value).

## 17 · STRATEGY · Crypto Monday-open weekly MA-cross swing
**Rules:** (listing description) any MA type; entry only on the Monday D1 close crossing above MA with prior close below (long; short mirrored); max 1 entry/week; exit Sunday or TP/SL.
**Source:** https://in.tradingview.com/scripts/swing/?script_type=strategies (script "Swing Multi Moving Averages Crypto and Stocks Strategy", exlux)
**Evidence:** none.
**Critique:** a weekly rebalance MA filter; Monday-only entry is the calendar novelty (vs daily MA crosses).
**Survives costs?** ≤52 trades/yr on BTC — trivial cost drag.
**Next step:** BTCUSD D1: Monday-close cross of MA50; hold to Sunday close; compare vs same signal on any day (isolates the Monday gate).

## 18 · STRATEGY · Crypto 8h High/Low channel — MA of averages on highs and lows
**Rules:** (listing description) 8h bars, trending crypto/stocks: channel = averages of SMA/EMA/VWMA/ALMA/SMMA/LSMA applied to the HIGH series and to the LOW series separately; long when close > channel-high average; short when close < channel-low average; exit on cross back.
**Source:** https://in.tradingview.com/scripts/swing/?script_type=strategies (script "High/Low Channel Multi averages Crypto Swing strategy", exlux)
**Evidence:** none.
**Critique:** an MA-of-high/low channel is a lagging range-break object; similar to failed inside/breakout stats.
**Survives costs?** 8h holds on ETH/BTC — small swap.
**Next step:** cheap to add as a third test of the channel-class on ETHUSD if we extend symbols.

## 19 · LEAD · MACD + EMA 4H "beats buy-and-hold BTC and ETH last 3 years"
**Rules:** (listing description) 4h: MACD oscillator + EMA + a time condition; both long/short; leverage simulator; adapted BTC/ETH.
**Source:** https://in.tradingview.com/scripts/4h/?script_type=strategies (script "MACD oscillator with EMA strategy 4H", SoftKill211)
**Evidence:** claim of beating B&H BTC/ETH over 3y; no numbers.
**Critique:** 4h MACD+EMA is the class of macd-ema strategies we already scan as weak; the time-condition is unstated.
**Survives costs?** Unknown.
**Next step:** only if the script source (open-source) is fetched for the exact time gate; otherwise skip. Note BTC 4H MACD D1 filter (QuantPedia) already in known.md.

## 20 · STRATEGY · EMA_TREND_CATCHER — EMA 50/100/200, BTCUSDT 4h futures
**Rules:** (listing description) 4h, crosses of EMA 50/100/200 for trend; alert-bot oriented; BTCUSDT futures.
**Source:** https://in.tradingview.com/scripts/4h/?script_type=strategies (script "EMA_TREND_CATCHER", pernath2189)
**Evidence:** none.
**Critique:** triple-EMA trend; the slower leg set (50/100/200) is a less-churned variant than the SMA 50/200 already falsified.
**Survives costs?** Same as other 4h-MA tests.
**Next step:** fold into the same daily/4h MA-cross falsification battery (item 4's control) rather than a standalone test.

## 21 · STRATEGY · Ichimoku + RSI crypto trend, 3–4h
**Rules:** (listing description) 3–4h+: long on ichimoku long-cross AND price above cloud/lines AND RSI > 50; short mirrored; exit on opposite.
**Source:** https://in.tradingview.com/scripts/4h/?script_type=strategies (script "Ichimoku + RSI Crypto trending strategy", exlux2)
**Evidence:** none.
**Critique:** ichimoku on 3-4h = trend filter; RSI>50 gate = momentum; definitional but low novelty.
**Survives costs?** Unknown.
**Next step:** test once with fixed default ichimoku (9/26/52) on ETHUSD/BTCUSD 4h if we extend symbols; otherwise skip.

## 22 · STRATEGY · Pre-holiday Effect — long 2 days before US holidays
**Rules:** (QC article) long the US equity index 2 trading days before each US holiday; cash otherwise. Daily/annual cadence.
**Source:** https://www.quantconnect.com/tutorials/strategy-library/ (article "Pre-holiday Effect")
**Evidence:** educational; no backtest stats published on the index page.
**Critique:** calendar effect; needs no indicators. Own calendar to implement (fixed US holiday list).
**Survives costs?** Hold ~3-4 days, ≤9/yr — swap + spread small; on NAS100 CFD fine.
**Next step:** NAS100 daily: long on T-2 to holiday open, exit day after holiday; needs a US-holiday calendar feed — confirm we can hard-code it.

## 23 · STRATEGY · January Barometer — full-year index position from January's sign
**Rules:** (QC article) long US index ETF all year if January return positive; switch to T-bills (cash) if negative; rebalance annually.
**Source:** https://www.quantconnect.com/tutorials/strategy-library/ (article "January Barometer")
**Evidence:** none published on index page.
**Critique:** annual turnover = near-zero cost; a regime bet, not a trade.
**Survives costs?** Trivially yes on cost; the question is signal.
**Next step:** NAS100: one trade/yr; compare vs buy-and-hold over 10y on our data. Cheap to run.

## 24 · STRATEGY · Lunar Cycle — ±7 days around new/full moon on emerging-market index ETF
**Rules:** (QC article) long EM index ETF 7 days before the new moon; short 7 days before the full moon.
**Source:** https://www.quantconnect.com/tutorials/strategy-library/ (article "Lunar Cycle in Equity Market")
**Evidence:** none on index page; lunar-cycle literature is mixed-to-weak.
**Critique:** calendar pattern; needs moon-phase calendar (hard-codeable); EM index ≠ our CFDs — port to NAS100 or index if extended.
**Survives costs?** 14 days holding per month — swap cost material on a CFD.
**Next step:** only with the swap charge highlighted; low priority.

## 25 · STRATEGY · Commodities Futures Trend Following (daily)
**Rules:** (QC article) simple trend-following on commodity futures portfolios; daily bars.
**Source:** https://www.quantconnect.com/tutorials/strategy-library/ (article "Commodities Futures Trend Following")
**Evidence:** educational; no stats on index page.
**Critique:** daily commodity trend ≈ the donchian_trend family we already failed on our CFDs — include only as a cross-check on XTIUSD if symbol list extends to oil futures-like behaviour.
**Survives costs?** Our oil CFD swap would eat a daily-hold trend; futures would be the vehicle (out of scope).
**Next step:** skip unless Manager wants a broad cross-section; currently it's a re-test of a failed family.

## 26 · STRATEGY · Asset Class Trend Following — 200-day MA rotation across asset classes
**Rules:** (QC article) select ETFs whose price > 10-month (≈200-day) SMA, weighted equally; drop those below. Monthly-ish rebalance.
**Source:** https://www.quantconnect.com/tutorials/strategy-library/ (article "Asset Class Trend Following")
**Evidence:** educational; no stats on index page.
**Critique:** classic time-series-momentum/golden-cross rule — same family as tsmom_12m in test; only new in the ETF-rotation wrapper (symbol-list extension).
**Survives costs?** On CFDs the swap on multiple legs would be the issue; effect is small.
**Next step:** park behind tsmom_12m.

## 27 · STRATEGY (fun/research) · Swing VWAP Weekly — long/short on weekly VWAP side
**Rules:** (listing description) crypto/stocks, best on 8h+ bars: close above the *weekly-anchored* VWAP → long; close below → short; exit on the reverse condition. No built-in risk management.
**Source:** https://in.tradingview.com/scripts/weekly/?script_type=strategies (script "Swing VWAP Weekly Stock and Crypto Strategy", exlux)
**Evidence:** none.
**Critique:** weekly-VWAP side is a *slow* trend filter, not the daily/intraday VWAP-reclaim that failed (vwap_reclaim_continuation) — flag the difference plainly. Weekly-hold = swap drag.
**Survives costs?** On CFDs, no: weekly holds pay ~7× daily swap. Research-only.
**Next step:** if Manager wants, test on XAUUSD weekly-built bars vs buy-and-hold using a swap-free proxy (or accept the swap hit).

## 28 · STRATEGY (fun/research) · Monthly MA Close — monthly close vs signal MA
**Rules:** (listing description) long-only; buy when the *monthly* candle closes above the signal MA (SMA or EMA, period user-set, defaults in script); exit/stand aside when it closes below. Author's stated goal: minimize losses, and it can outperform B&H in multi-month bear trends.
**Source:** https://in.tradingview.com/scripts/weekly/?script_type=strategies (script "Monthly MA Close", universique)
**Evidence:** none.
**Critique:** a monthly-regime MA filter; the intent is "long only in bull regimes" — the same edge source as adaptive-trend (item 2) one scale up.
**Survives costs?** ~0.5–2 trades/yr: swap is negligible relative to position size. The question is whether it adds over B&H.
**Next step:** NAS100/BTCUSD monthly bars: MA10 close-filter long; compare vs buy-and-hold (research).

## 29 · LEAD (fun/research) · Monthly Performance / Seasonality strategy (calendar-month patterns)
**Rules:** (listing description) automated calendar-seasonality: trade recurring monthly patterns (tax deadlines, holidays, month-specific effects); customizable months/periods.
**Source:** https://in.tradingview.com/scripts/monthly/?script_type=strategies (script "Unlock the Power of Seasonality: Monthly Performance Strategy", exlux)
**Evidence:** none published.
**Critique:** "seasonality" is a big family — month-of-year mean returns are the classic object; our own month-end fix work (month_end_fix_reversal, archived) touched one corner of it.
**Survives costs?** Few trades/yr — cost-trivial as a research item.
**Next step:** compute plain mean-return-by-calendar-month on XAUUSD/NAS100 daily data first (descriptive, no strategy) and only then gate a trade rule.

## 30 · NOT-TO-TRADE (research) · GLD vs TLT monthly relative momentum — gold-relevant honest reject
**Rules:** (memo.md, read) monthly: at prior month-end, pick the higher of GLD vs TLT trailing 20-trading-day return; hold 100% of it for the month; long-only, single-asset.
**Source:** https://github.com/rohan-joshua-git/GLD-TLT-Relative-Momentum-Backtest
**Evidence:** 2005-03 to 2026-07, Yahoo daily; net (7bps GLD / 3bps TLT one-way + fund expense ratios) Sharpe **0.25** (gross 0.30) vs **0.58** for 60/40 SPY/TLT and 0.41 for a naive 50/50 GLD/TLT; net max DD −52.6%; ~6.3x turnover ≈ 85bps/yr cost drag. Lookback sensitivity: Sharpe 0.11–0.25 across 15/20/25/30d. Did NOT decay OOS (0.09 → 0.43).
**Evidence source code:** committed CSVs + notebook; reproducible.
**Critique:** the model of an honest negative — mechanism stated, sensitivity shown, OOS shown, conclusion blunt. Regime-persistence story failed net of costs.
**Survives costs?** No — trailing a do-nothing static blend is the killer, not costs alone.
**Next step:** reuse the memo/notebook as the template for any XAUUSD monthly-rotation test; do not re-derive the GLD/TLT switch.

## 31 · STRATEGY (research) · Monthly S&P momentum, point-in-time + walk-forward
**Rules:** (description) monthly-rebalanced momentum strategy on S&P 500 stocks; point-in-time universe, transaction costs, walk-forward validation on the last segment. 2010–2025.
**Source:** https://github.com/Matthew2006Aba/momentum-backtest
**Evidence:** claims walk-forward + PIT + costs in description; numbers not read this pass.
**Critique:** classic cross-sectional 12-1 momentum; already related to known.md's daily/crypto momentum family but this one is monthly and transaction-cost honest.
**Survives costs?** Monthly turnover costs are the crux — it claims to model them.
**Next step:** if a stock-universe test is ever run, this repo's PIT+WF machinery is the harness to lift (research repo).

## 32 · STRATEGY (research) · GEM — global equity momentum, monthly vs biweekly rebalance
**Rules:** (description) Global Equity Momentum rotation over global equity + bond ETFs; gem_1month.py vs gem_2weeks.py compares rebalance frequency impact on return/DD/robustness.
**Source:** https://github.com/majonez-getc/Global-Momentum-Rebalancing-GEM-Strategy-with-Monthly-Biweekly-Rotation
**Evidence:** none read this pass.
**Critique:** the *rebalance-frequency* comparison is the value — it tests whether 2-week rotation beats 1-month (turnover vs signal freshness).
**Survives costs?** ETF-level, out-of-CFD scope; research only.
**Next step:** nothing on our book; keep as a method note for rebalance-frequency tests.

## 33 · STRATEGY (research) · DAX 40 Jegadeesh-Titman 12-1 momentum
**Rules:** (description) cross-sectional 12-month-minus-1-month momentum on DAX 40 constituents, monthly rebalance, ATR/sharpe/drawdown + monthly-return heatmap.
**Source:** https://github.com/iamzaheen/dax-momentum-backtest
**Evidence:** none read this pass.
**Critique:** J-T 12-1 is the canonical factor; DAX is a new index corner if the symbol list ever extends to Europe.
**Survives costs?** Index CFD has no constituent cross-section for us — research-only.
**Next step:** skip unless the Manager adds the DAX40 universe; keep as a factor replication reference.

## 34 · STRATEGY (research) · Nasdaq never-sell hybrid — B&H vs GEM vs hybrid
**Rules:** (description) monthly backtest comparing Nasdaq buy-and-hold, Expanded GEM, and a hybrid that never fully sells a Nasdaq core; modelled with taxes, fees, CPI-adjusted contributions.
**Source:** https://github.com/Kostee/gem-nasdaq-hybrid-backtest
**Evidence:** none read this pass.
**Critique:** a "core-and-satellite" wrapper — directly relevant to NAS100 if we ever run a weekly/monthly regime sleeve.
**Survives costs?** Research-only on CFDs.
**Next step:** read if a NAS100 monthly regime sleeve is proposed; otherwise park.

## 35 · STRATEGY (research) · Cross-sectional ETF momentum, monthly, cost-modelled
**Rules:** (description) cross-sectional momentum over an ETF universe, monthly rebalance, transaction-cost modelling, robustness tests across parameters (python/pandas/statsmodels).
**Source:** https://github.com/minckr/etf-momentum-strategy
**Evidence:** none read this pass.
**Critique:** ETF-universe momentum; same cost-discipline theme as items 30-34.
**Survives costs?** Research-only.
**Next step:** method repo (cost model + robustness), not a trade.

## 36 · LEAD (research) · Sector ETF momentum, monthly, vs SPY
**Rules:** (description) monthly sector-ETF momentum rotation backtested vs SPY benchmark.
**Source:** https://github.com/alpha4em/sector-momentum-backtest
**Evidence:** educational; none read this pass.
**Critique:** sector rotation is the monthly-classic; relation to NAS100 is via index momentum only.
**Survives costs?** Research-only.
**Next step:** skip; covered by items 31-35's method.

## Good places for future searches
- https://in.tradingview.com/scripts/1h/?script_type=strategies · /4h/ · /daily/ · /swing/ · /weekly/ · /monthly/ — plain fetch, full rules in listing descriptions (verified again this pass).
- https://www.quantconnect.com/tutorials/strategy-library/ — 83 educational strategies with concrete rules + honest reporting template (no per-strategy stats on index; grab the article page for numbers).
- https://github.com/EarnForex/Spike-Trader — complete MT4/5 EA with exact coded defaults (D1 USDCAD).
- https://github.com/rohan-joshua-git/GLD-TLT-Relative-Momentum-Backtest — model honest negative: memo + committed data + lookback-sensitivity + OOS split (gold-relevant).
- Search patterns that worked: GitHub `q=daily+timeframe+strategy+backtest`, `q=swing+trading+strategy+backtest`, `q=h1+strategy+backtest+forex`, `q=weekly+timeframe+strategy+backtest`, `q=monthly+momentum+strategy+backtest` — all returned fresh, non-clone-farm repos.