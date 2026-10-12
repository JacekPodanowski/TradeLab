# ger40-dax-intraday-long-trend-variants
Searched: ProRealCode/ProRealAlgos, WH SelfInvest, algomatictrading, GitHub (API + gist), fxbacktest. Result: 5 items (4 strategies, 1 lead). Blocked or empty sites: none (GitHub search for GER40 returned nothing usable).

**Base already known:** the template itself is ProRealCode's "DAX40 H1 Long Trend System" = `ger40_h1_dual_ma_long_trend` (close > SMA185 and > SMA16 and > 1000; stop 67 pts, target 185 pts; no entry after 17:30, flat 16:59–22:30, weekdays). Its only published numbers are `prorealalgos` library runs, **spread only — "Commissions and overnight financing are not included"**, so treat them as gross. Best run of 31: S&P500 H1, PF 1.39, 241 trades, 33.61% win, +4,193 EUR, −856 DD; the DAX-40 5-min run: 1,314 trades, 28.39% win, +5,233 EUR, −2,752 DD. The library itself warns the fixed 67/185 points were applied unchanged across silver, gold, FTSE and indices, and that a fixed point stop "does not travel" as the index triples. The items below are structural variants (MA lengths / stop-target scheme / session) that are new to us.

## 1 · STRATEGY · GER40 four-EMA pullback long (3-min)
**Rules:** GER40, long only. Buy when EMA(2) crosses **above** EMA(4), while EMA(20) > EMA(75) **and** close > EMA(75) and ATR(14) > 8; entries 13:00–22:00 Europe/Berlin, flat 21:55. Stop = 350 points (hard); target = +0.5%; a protective stop at entry×1.0015 arms once +0.25% is reached.
**Source:** prorealcode.com, DiBuOL, "Four EMA trading strategy for DAX (LONG ONLY)" — https://www.prorealcode.com/prorealtime-trading-strategies/four-ema-trading-strategy-for-dax-long-only/
**Evidence:** no published counts. Author screenshot only; a commenter reports the edge "basically disappears" outside the posted window and is only positive from 2020 with EMA 7/13/22/77, i.e. regime-fit and not out-of-sample. No costs stated.
**Critique:** params (2/4/20/75, ATR>8, 350-pt stop, 0.5% target) are likely fit to one recent bull leg; the 3-minute timeframe is unavailable to us so the draft runs M1/M5 (slight rule change).
**Survives costs?** GER40 round trip ≈ 2.4 pts (spread 1.2 + 2×0.6 slip), no overnight. A ~90-pt 0.5% target at DAX 18,000 pays ~2.7% of target in costs — thin but survivable; the real risk is the tiny-edge/regime problem, not fees.
**Next step:** test both timeframes; require the ATR>8 floor; compare against the same entries without the EMA stack to see whether the stack adds anything.
**File:** strategies/ger40_four_ema_long/v1.tsf.yaml

## 2 · STRATEGY · GER40 late-lunch overnight long (30-min)
**Rules:** GER40, long only, M30. Buy at 13:30 Europe/Berlin when close > EMA(6); exit next morning at 08:00 or on +1.5%. Monday–Thursday only; June, July, August excluded. Source uses **no stop**.
**Source:** prorealcode.com, JohnScher, "Late lunch trade DAX40 strategy" — https://www.prorealcode.com/prorealtime-trading-strategies/late-lunch-trade-dax40-strategy/
**Evidence:** none — code plus a screenshot; a variant thread exists. Author says "an SL is not needed"; no period, trade count, or costs.
**Critique:** a single 6-EMA over an overnight hold is closer to an overnight-drift bet than a trend rule; excluding three summer months is a seasonal fit; overnight holds incur swap. The no-stop design means one gap can erase many wins.
**Survives costs?** Overnight long pays swap (−3/night) + 2.4 pts ≈ 5.4 pts on a ~270-pt 1.5% target ≈ 2% — costs are not the main issue; the source's lack of evidence and stop is.
**Next step:** test with and without the Jun–Aug exclusion and with a wide ATR stop (engine requires a stop; coded as 3 ATR, not in the source) to see if the seasonal filter is carrying it.
**File:** strategies/ger40_late_lunch_long/v1.tsf.yaml

## 3 · STRATEGY · GER40 13:20 SMA+ADX long, one trade a day
**Rules:** GER40, long only. At 13:20 Europe/Berlin buy if close > SMA(10) **and** ADX(14) ≥ 25; close the position at 21:20. No stop, no target in the source. Published example also excludes Monday and Friday.
**Source:** WH SelfInvest, "The Daily DAX Strategy" — https://www.whselfinvest.com/en-lu/trading-platform/free-trading-strategies/tradingsystem/71-daily-dax-index
**Evidence:** 10-year NanoTrader backtest on the DAX future shown (plus a 2020 Jan–Jun slice), **no trade count, no win rate, no costs**. The "historically optimal" 13:20 entry is the platform's own optimisation — a curve-fit by construction.
**Critique:** the 13:20 time was optimised on the same history it is reported on (no OOS); SMA(10)/ADX(25) are textbook defaults; direction is long+short in the source, long only here; timeframe unstated (coded M1 to hit the exact minute).
**Survives costs?** ~250 days/yr, entry 13:20 exit 21:20, no overnight, 2.4 pts round trip on a ~300-pt DAX day — ~0.8%; cost-friendly. The concern is the optimised entry time, not fees.
**Next step:** test the long-only leg across several fixed entry times (12:00/13:00/13:20/14:00) — the edge should survive a plateau if it is real, and should not depend on 13:20 alone.
**File:** strategies/ger40_daily_sma_adx_long/v1.tsf.yaml

## 4 · STRATEGY · GER40 H1 MA-stack + RSI + engulfing long
**Rules:** GER40, long only, H1. Buy when low > SMA(21) **and** SMA(21) > SMA(50) > SMA(200), RSI(14) rising and between 50 and 69, and the bar is a bullish engulfing bar (close > high[1]) with body > 7 points. Stop 3.0 ATR, target 3.5 ATR. Weekdays, Europe/Berlin.
**Source:** github.com/varun-chitale, gist "DAX 1H Long" (dax_trend_longs.pine) — https://gist.github.com/varun-chitale/39ab05b0d50cb1a79105d722bfbb9368
**Evidence:** none — Pine v5 code only, no backtest, no trade count, no costs. Author's edits show it is a personal script.
**Critique:** four conditions (three stacked MAs + RSI band + rising RSI + 7-pt engulfing) on H1 will fire rarely, so the sample may be thin; the source's RSI filter is `SMA(RSI) > SMA(RSI[9])`, which our engine cannot express, so the draft uses `rising(rsi,1)` as the nearest allowed form — a documented approximation; the ATR stop/target are measured from entry here, not from the signal bar's low/high.
**Survives costs?** H1 ATR ≈ 80–120 pts → a ~300-pt 3.5-ATR target against 2.4 pts of costs ≈ 0.8%; cost-friendly. Risk is over-filtering (too few trades to reach 100).
**Next step:** count events per year first; if <30/yr, drop the engulfing or the RSI-rising leg and re-test.
**File:** strategies/ger40_ma_stack_rsi_engulf_long/v1.tsf.yaml

## 5 · LEAD · Commission-included DAX MA-cross variants (numbers not obtainable)
**Rules:** (a) "Dax SyncTrend" — H1 MA-crossing long/short with volatility + trend filters, initial stop then trailing stop, flat before the weekend; (b) MA200 long-only: buy close crosses above SMA(200), sell close crosses under; simple MA is stated as best on DAX over other MA types.
**Source:** (a) prorealcode market P2C Trading "Dax SyncTrend Strategy" https://market.prorealcode.com/product/dax-synctrend-strategy/ ; (b) prorealalgos "MA200 trend following strategy" https://www.prorealalgos.com/post/ma200-trend-following-strategy-2 (page now 404; figures via search cache).
**Evidence:** (a) is the only DAX MA-cross backtest seen that is stated as **commissions included + 2 pts spread**, over 06/05/2019–20/05/2026, but the rules and result images are behind a €99/month paywall — no trade count, no PF, no win rate readable. (b) DAX 1972–2024ish: in market 61.58% of the time, 25.58% win rate, gain/loss ratio 1.99, compares to buy-and-hold with a smaller drawdown; no costs stated.
**Critique:** (a) unreachable numbers — treat as unverified; (b) a single-MA cross on daily is generic and likely already covered by our ema-cross lines, and win rate 25.6% with 1.99 payoff sits near break-even once costs are added.
**Survives costs?** unknown for (a) (author claims net); (b) a daily 200-SMA cross trades ~a few times a year, so fixed costs are negligible but the sample is small.
**Next step:** none for (a) unless the rules are purchased; for (b), skip as a duplicate of our MA-cross family.
**File:** none (rules not exact enough / already covered)

## Good places for future searches
- https://strategies.prorealalgos.com/market/dax-40/ : 88 auto-tested DAX-40 strategies with PF/trades/DD per market-timeframe (spread-only; "Every run" table exposes variant parameter sets).
- https://www.prorealcode.com/category/prorealtime-trading-strategies/ : ProBuilder strategies with full code; DAX long-only variants are common — the comments carry the corrections.
- https://www.prorealalgos.com/blog/ : short posts that publish full backtest reports (entry/exit/win rate/gain-loss) for one variant at a time.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `ger40_four_ema_long` (strategy): Imported: `strategies/ger40_four_ema_long/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `ger40_late_lunch_long` (strategy): Imported: `strategies/ger40_late_lunch_long/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #3 `ger40_daily_sma_adx_long` (strategy): Imported: `strategies/ger40_daily_sma_adx_long/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #4 `ger40_ma_stack_rsi_engulf_long` (strategy): Imported: `strategies/ger40_ma_stack_rsi_engulf_long/v1.tsf.yaml`, untested; the Lab tests it by itself
