# indicator-sources-formulas-and-licences

Searched: TA-Lib function reference, bethepuck.com, indicatoredge.io, tickfloor.com, StatOasis, quantifiedtrader.com, arxum.com, finance4traders, FRL/Hudson 2017. Result: 5 items. Blocked or empty sites: quantifiedtrader.com (tables render via JS, no numbers), quantifiedstrategies.com (reCAPTCHA/blocked), investwithcarl.com (result tables are images), SSRN, ScienceDirect.

## 1 · STRATEGY · Aroon Up/Down crossover (Chande)

**Rules:** Aroon Up = 100*(n - bars since n-bar high)/n; Aroon Down = 100*(n - bars since n-bar low)/n. Long when Up crosses above Down; short on the opposite cross; exit when the two lines recross (source rule). Stop 2 ATR; also a 120-bar time exit. Period 25 (Chande) or 14 (TA-Lib). Timeframe unknown in the source (daily/any); symbols generic liquid. Unknown session.
**Source:** Tushar S. Chande, Aroon (1995); formula + licence TA-Lib AROON (BSD-3), https://ta-lib.org/functions/aroon.html
**Evidence:** Hudson, McGroarty & Urquhart 2017, doi 10.1016/j.frl.2016.12.015: Aroon among 9,736 rules on DJIA; mean buy-sell return negative at every frequency and worse as frequency rises (60-min to 5-min). finance4traders.blogspot.com/2012/05/aroon-indicator-oscillator-backtest.html: S&P500 E-mini hourly, 28 Dec 2008-31 Mar 2012, period 5, 4,146 trades; the source (trend) rule loses, only the inverted rule is profitable before costs (+0.210 index pts/trade, 63.9% wins) and still not after. bethepuck.com/guides/aroon: 375 stocks daily, 26% beat buy-and-hold risk-adjusted, 23% raw, 37% of calls right, ~10 switches/yr at 0.05%/switch. indicatoredge.io/indicators/aroon: 21.3% (380/1,784 out-of-sample windows) beat buy-and-hold vs an 18.8% base rate.
**Critique:** Aroon is built from the same n-bar highest/lowest as Donchian, a family that already failed here; long lookbacks lag; the rule is long/short-symmetric and gives ~free signals; intraday frequency makes it worse, not better.
**Survives costs?** No. Academic and practitioner evidence is negative at all frequencies, and worst precisely where we trade (intraday); the inverted edge is smaller than the round trip.
**Next step:** run the source rule and its inverse at H1/H4 after costs, and compare against a plain Donchian to confirm there is nothing new.
**File:** strategies/aroon_cross/v1.tsf.yaml

## 2 · STRATEGY · Williams %R midline pullback

**Rules:** Williams %R = 100*(close - highest(high,n))/(highest(high,n) - lowest(low,n)), running 0 (top of range) to -100 (bottom), n=14. Above the 200-EMA, buy when %R crosses back up through -50 (trend pullback); exit on a close under the EMA or a 2-ATR stop. Source: gold/EURUSD daily, BTC 4-hour. Symbols XAUUSD, EURUSD, BTCUSD. Unknown stop size in the source.
**Source:** Williams %R (Larry Williams, 1973); formula + licence TA-Lib WILLR (BSD-3), https://ta-lib.org/functions/willr.html; rule from arxum.com "Williams %R: The Oversold Bounce Is a Trap", https://arxum.com/williams-r/
**Evidence:** arxum.com, 8 years net of fees: the classic oversold bounce (buy -80) won 67% on gold but lost on EUR/USD and BTC; the trend-pullback (buy recovery through -50 above the 200-EMA) returned profit factors gold 1.74, EUR/USD 1.06, BTC 1.53, and 2.26 / 1.58 / 1.39 out of sample. StatOasis, 33,792 variants, four index ETFs 1993-2026, frictionless: Williams %R long mean-reversion was 100% profitable (all 3,456 variants); best reliable variant SPY len 7, lower -95, upper -5, R-expectancy 0.49, 198 trades, 74% wins, CAR/MaxDD 0.57. tickfloor.com/research/claims/stochastic-cci-williams-r: %R overbought/oversold reversal on 18 crypto pairs, 2,973 trades 2017-2025, costs 0.10-0.17% per side, -107.9 pts/yr vs benchmark, BH q=1.000 (fails). bethepuck.com/guides/williams-percent-r: 375 stocks daily, 12% beat risk-adjusted, 61% of calls right, ~13 switches/yr.
**Critique:** %R is just the stochastic shifted by 100, which the engine already has (`stoch`); the strongest-looking numbers are frictionless equity index mean-reversion (a different market and not our side); arxum is a blog with an undisclosed method; a 61-74% win rate can hide a fat tail of losses.
**Survives costs?** The classic bounce does not (negative after ~0.1-0.17% per side). The trend-pullback clears 1.0 only on the source's own figures and must be re-run on our costs.
**Next step:** test the trend-pullback on XAUUSD/EURUSD/BTC at H4 vs D1 after costs, and check whether `stoch` reproduces it (drop as a near-duplicate if so).
**File:** strategies/williams_r_trend_pullback/v1.tsf.yaml

## 3 · LEAD · Vortex Indicator (+VI / -VI)

**Rules (in words; the engine cannot express it yet):** TR = true range; VMP = |high - prev low|; VMM = |low - prev high|; +VI = sum(VMP,n)/sum(TR,n); -VI = sum(VMM,n)/sum(TR,n), n=14. Trend up when +VI is above -VI; common signal: long when +VI crosses above -VI, short on the opposite. Any timeframe.
**Source:** Etienne Botes & Douglas Siepman, "The Vortex Indicator", TASC 28:1, Jan 2010; TA-Lib VORTEX (BSD-3), https://ta-lib.org/functions/vortex.html
**Evidence:** bethepuck.com/guides/vortex: 375 stocks daily, 17% beat buy-and-hold risk-adjusted, 35% of calls right, ~26 switches/yr at 0.05%/switch. quantifiedstrategies.com/strategy/vortex-indicator-spy/ (from a search summary; blocked on refetch): inverted 100-day rule on SPY, CAGR 5.27% vs buy-and-hold 9.81%, max drawdown -55.5%, in market 48.8%. quantifiedtrader.com/backtest/strategies/vortex-indicator/: 20 US indices/ETFs daily, no costs, next-open fills, Sharpe grid search (numbers not retrievable).
**Critique:** +VI/-VI is a directional-movement measure very close to ADX/DI, which the engine already has; vendors differ on the TR definition; high switch counts at ~0.05% each.
**Survives costs?** Unknown; the only inversion result points the naive rule negative, so it must be tested rather than trusted.
**Next step:** add +VI/-VI to the engine (it needs rolling sums), then test the crossover at H1/H4 against the existing DI rule.
**File:** none - the vocabulary has no rolling sum or divide, so the +VI/-VI ratio cannot be written.

## 4 · RULE · Choppiness Index as a regime filter

**Rules:** CHOP = 100*log10( sum(TR, n) / (highest(high,n) - lowest(low,n)) ) / log10(n), n=14. Above ~61.8 = choppy/range (avoid breakouts); below ~38.2 = trending. A filter, not an entry.
**Source:** E. W. Dreiss, "The Choppiness Index", TASC 1993; formula + licence TA-Lib (BSD-3), https://ta-lib.org/functions/choppiness.html
**Evidence:** indicatoredge.io/indicators/choppiness: 1,687 out-of-sample windows, 290 (17.2%) beat buy-and-hold vs an 18.8% base rate pooled over 644,149 tests - no standalone edge.
**Critique:** it describes range versus trend and is correlated with ADX, which the engine already has; the null result is from using it alone, so its value can only be as a gate.
**Survives costs?** As a signal, no (below the base rate). Worth testing only as a filter on a rule we already trade.
**Next step:** wrap it around an existing breakout and measure whether it lifts that rule's expectancy after costs.
**File:** none - needs log10 and a rolling sum, which the vocabulary lacks.

## 5 · LEAD · Kaufman Adaptive Moving Average (KAMA)

**Rules:** ER = |close[t]-close[t-n]| / sum(|close[i]-close[i-1]|, n); SC = (ER*(2/(fast+1) - 2/(slow+1)) + 2/(slow+1))^2; KAMA = KAMA[1] + SC*(close - KAMA[1]). Defaults n=10 (TA-Lib ships length 30, fast 2, slow 30). Use as an adaptive trend line / cross with price.
**Source:** Perry J. Kaufman, "Smarter Trading" (1995); formula + licence TA-Lib KAMA (BSD-3), https://ta-lib.org/functions/kama.html
**Evidence:** bethepuck.com/guides/kama: 375 stocks daily, 11% beat buy-and-hold risk-adjusted, 12% raw, ~36 switches/yr, 24% of calls right at 0.05%/switch. indicatoredge.io/indicators/kama: 1,805 out-of-sample windows, 17.4% beat buy-and-hold vs the 18.8% base rate - no edge. pinescriptforge.com/strategy/kaufman-efficiency: 64 futures, per-symbol profit factor and Sharpe, but the Sharpe is capped at 2.50 (the cap is hit, so the numbers are suspect).
**Critique:** adaptivity is its whole claim and it rarely beats a plain EMA once tuned; daily equity evidence is negative; the recursion needs a long warmup and is path-dependent across timeframes.
**Survives costs?** Unknown; the available out-of-sample results are at or below the base rate, so treat as unproven.
**Next step:** add KAMA to the engine and test it as a trend filter against a plain EMA at H1/H4 on our book.
**File:** none - needs a rolling sum and a recursive, path-dependent formula the vocabulary cannot express.

## Good places for future searches
- https://ta-lib.org/functions/ : BSD-3 indicator reference with exact formulas, defaults and original citations (single licence-safe source for many indicators).
- https://bethepuck.com/guides/ : 375-stock out-of-sample guide per indicator, with switch counts and per-switch costs.
- https://indicatoredge.io/indicators/ : large out-of-sample base-rate tables per indicator (use the base rate, not the headline).
- https://tickfloor.com/research/claims/ : small, cost-aware tests that mostly fail - useful as NOT-TO-TRADE evidence.
- https://quantifiedtrader.com/backtest/strategies/ : per-symbol daily backtests, but tables are JS-rendered (no numbers).
- https://quantifiedstrategies.com/ : rich rule sets with statistics, but blocked/reCAPTCHA on refetch.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `aroon_cross` (strategy): Imported: `strategies/aroon_cross/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `williams_r_trend_pullback` (strategy): Imported: `strategies/williams_r_trend_pullback/v1.tsf.yaml`, untested; the Lab tests it by itself
