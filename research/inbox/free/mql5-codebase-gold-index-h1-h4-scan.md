# mql5-codebase-gold-index-h1-h4-scan
Searched: MQL5 CodeBase (code/77691, 77900, 77718, 73958, 77687, 77686, 77639, 78275, 78308), MQL5 Articles (articles/22290), MQL5 Market (product/176417, 178694). Result: 5 items. Blocked or empty sites: none, but the Market hides the paid GER40/NAS100 EAs' entry logic, so no exact GER40 rule-set met the ">=100 trades with costs" bar.

## 1 · STRATEGY · Gold H4 20-bar breakout, buys only, 200-EMA trend, fixed 2R
**Rules:** XAUUSD H4, long only. On a new H4 bar, if the just-closed bar closed above the highest high of the previous 20 bars and the bar before it did not, and the close is above EMA(200), buy at market. Stop 2×ATR(20); take profit at 2R (4×ATR). One position, no grid/averaging. Author also skips the last 15 min before the session close, and skips a signal when the spread exceeds 10% of the stop (neither coded here).
**Source:** Ali Akbar (RanaAli878), "Gold Breakout EA for XAUUSD H4 +90 Percent in a 2020 to 2026 Backtest", https://www.mql5.com/en/code/77691
**Evidence:** XAUUSD H4 2020-01→2026-09, MetaQuotes-Demo, every-tick from M1 with random delay, spread and swap charged, no commission: 198 trades (all buys, 46.97% win), PF 1.77, +9,029.72 on 10,000 at 1% risk, max equity DD 11.38%, Sharpe 2.25, swap paid −472.01. The author's own exit comparison on the same data had the fixed 2R (+4,579) beat a 3-ATR trail (+2,554) and the Turtle 10-bar channel (+3,393). No out-of-sample; 2024-2025 (the gold bull) carries the profit, 2020-2023 sat between −2.9% and +5.1% a year.
**Critique:** a long-only gold breakout across a historic bull run; the EMA200 filter is almost always true in an uptrend. One symbol, one broker, one in-sample period, no walk-forward. It revisits the failed Donchian/Turtle continuation line (`donchian_trend` −0.05R/tr on 4,683; `xauusd_quiet_donchian`), and the new elements (buys-only, EMA200, fixed 2R not a trail) are exactly what a re-test must justify.
**Survives costs?** Yes on the arithmetic: XAUUSD round-trip friction ≈0.42 price units against a 2×ATR(20) H4 stop of roughly $40-60 (well under 1% of risk), and the source already charged spread and swap. The risk here is regime, not cost.
**Next step:** test as coded on 10Y; then re-run with the EMA filter off and on 2020-2023 only, to price how much is the bull run.
**File:** strategies/gold_h4_donchian_2r/v1.tsf.yaml

## 2 · STRATEGY · Gold H1 stochastic-turn stop order at yesterday's high/low
**Rules:** XAUUSD H1. Buy when the stochastic %D turns down from a peak (d[1]<d[2] and d[2]>d[3]) and the open three bars ago is below the upper Bollinger band; the entry is a buy stop at yesterday's high. Sell mirrored at yesterday's low (%D turns up from a trough, open[3] above the lower band). Stop and target are each 1.9% of the fill; an unfilled order is cancelled after 9 bars and a new same-side signal replaces it. One position. Stochastic 23/3/7 (close-to-close range, SMMA); Bollinger 9 periods, 2.0 deviations.
**Source:** Bruno Nunes Myrrha Ribeiro, "Stochastic Daily Breakout for Gold, +245 Percent in a 2021-2026 Backtest", https://www.mql5.com/en/code/77900
**Evidence:** XAUUSD H1 2021-07→2026-09, real ticks where available then M1-generated, 1,000 USD at fixed 0.01 lot: 213 trades (116 buys 66.4% win, 97 sells 50.5% win), PF 1.54, recovery factor 5.56, max equity DD 23.9%, net +2,453 (+245%). The author says it passed walk-forward, Monte-Carlo with spread stress and parameter-stability gates; the headline test's commission is not stated.
**Critique:** it is the survivor of a >2,000,000-candidate automated search — the gates lower but do not remove selection bias. Mechanically it is a previous-day-high/low breakout, a family that already failed for us (`prior_day_extreme_continuation` −0.18R/trade after costs on 32,627; `pdh_pdl_sweep` −0.14R on 3,219); the stoch+BB layer is the only new element, and only 213 trades over five years with the buy side carrying it.
**Survives costs?** Likely yes: 1.9% of price on gold (~$38 at 2,000) vs ~0.42 round-trip friction (≈1.1% of risk), and the source charged the spread. The worry is the search process, not the spread.
**Next step:** test with our costs; if it fires, split buy/sell and check each against a random-direction placebo.
**File:** strategies/stoch_daily_breakout_xauusd_h1/v1.tsf.yaml

## 3 · STRATEGY · NAS100 H1 MACD histogram crossover, US session only
**Rules:** NAS100 (US_TECH100) H1. Buy when MACD(12,26,9) histogram crosses negative→positive; sell on positive→negative. Stop 2.5×ATR(14), take profit 3.0×ATR(14) (=+1.2R), time exit after 48 bars. Only 14:00-20:00 broker time (the NYSE cash session; the author calls it UTC). The window was chosen a priori, not by grid search.
**Source:** Marcelo Alejandro Borasi, "Three MACD Filters on US_TECH100: Five Years of Broker Data", https://www.mql5.com/en/articles/22290
**Evidence:** AvaTrade US_TECH100 H1, 2021-04→2026-04, 29,646 bars. Raw crossover: 2,213 trades, +0.017R, PF 1.03, DD −28.8R. + regime filter (ADX/ATR percentile, 500-bar): 1,634 trades, +0.013R, PF 1.02, DD −33.4R. + EMA200 HTF: 794 trades, +0.007R, PF 1.01, DD −29.6R. + US session: 195 trades, 50.3% win, +0.100R, PF 1.20, DD −9.7R. Pessimistic same-bar assumption (SL hit first). No costs, no walk-forward/out-of-sample (author acknowledges).
**Critique:** the whole edge is the 6-hour window; the regime and HTF layers vendors sell moved expectancy by under 0.01R. After the author's own estimated ~0.05R/trade friction the session version is about +0.05R — thin, ~40 trades/year, and not out-of-sample.
**Survives costs?** Marginal-to-no. NAS100 round-trip ≈2.0 points against a 2.5×ATR(14) H1 stop (~120 points, ~1.7% of risk), so cost is small — but the gross edge is only +0.100R and roughly half is assumed friction.
**Next step:** test with our costs; if it clears zero, tune only the session window (as the author suggests) and leave MACD/ATR fixed.
**File:** strategies/nas100_macd_us_session/v1.tsf.yaml

## 4 · NOT-TO-TRADE · MACD crossover "with filters" on NAS100 H1
**Claim:** the same five-year test shows a classic MACD(12,26,9) histogram crossover on NAS100 H1 has no usable edge (2,213 trades, +0.017R, PF 1.03), and that the two filters vendors push hardest — an ADX/ATR regime filter and an EMA200 higher-timeframe filter — each moved expectancy by ≤0.01R (PF 1.01-1.02) and made drawdown worse. Raw MACD by regime: RANGE −0.069R (78 trades, the only negative), but TREND only +0.005R while VOLATILE was best at +0.042R — the opposite of the "MACD needs a trend" story.
**Source:** Borasi, https://www.mql5.com/en/articles/22290
**Evidence:** as item 3; one broker, one period, no out-of-sample.
**Critique:** one dataset; a prior, not proof.
**Survives costs?** No — PF 1.03 gross cannot pay index spread/slippage (~110R cumulative friction by the author's own estimate).
**Next step:** none; keep as the baseline any future NAS100 MACD/indicator system must beat.

## 5 · LEAD · MQL5 Market NAS100/DAX experts with out-of-sample claims but hidden logic
**Rules:** partly disclosed for the NAS100 pair; unknown for the DAX ones.
**Source:** NAS100 Compression Cross (H1; MACD 12/26/9 histogram zero-line crosses; blocks RANGE via an ADX+ATR regime; longs need Bollinger contraction across two lookbacks 50 and 5; shorts need ATR(20) to have peaked and turned down; runs 24h, no session filter — it deliberately replaces the article's session window), https://www.mql5.com/en/market/product/176417 ; Nasdaq Reversion (free; H1 long mean reversion: RSI oversold trigger + EMA trend filter + fixed stop + target/time exit, one position), https://www.mql5.com/en/market/product/178694
**Evidence:** Compression Cross — simulated walk-forward out-of-sample only, cross-validated on the S&P 500 equivalent, sequential-optimisation parameter plateau; exact stats not in the text (price 1,200 USD). Nasdaq Reversion — optimized 2009-2019, forward-tested 2019-2026, PF 2.15, 278 trades, 71% win, +4,629 on 25,000, max DD 442. Neither states costs.
**Critique:** both are self-reported, one costs 1,200 USD; the compression EA is the same article (item 3) productized with the session window swapped for regime/volatility filters — an unverified claim. Nasdaq Reversion's rules are only a sketch.
**Survives costs?** Unknown — cannot be assessed without the full rules.
**Next step:** for GER40/NAS100 coverage, inspect one product's rule-set, or scrape MQL5 CodeBase H1/H4 index EAs that publish source. Raw candidates seen, none with a stated ≥100-trade costed test: code/77718 (Supertrend(10,3.0)+ADX(14)≥23, H4), code/73958 (ADX>25 + EMA20 pullback, H1), code/77687, 77686, 77639 (SMC — dead family), 78275, 78308.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `gold_h4_donchian_2r` (strategy): Imported: `strategies/gold_h4_donchian_2r/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `stoch_daily_breakout_xauusd_h1` (strategy): Imported: `strategies/stoch_daily_breakout_xauusd_h1/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #3 `nas100_macd_us_session` (strategy): Imported: `strategies/nas100_macd_us_session/v1.tsf.yaml`, untested; the Lab tests it by itself
