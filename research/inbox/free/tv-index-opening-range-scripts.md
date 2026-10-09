# tv-index-opening-range-scripts
Searched: web (TradingView /scripts and the /scripts/orb listing, single open-source script pages, tradestar.app, GitHub). Result: 5 items. Blocked or empty: TradingView GER40 ORB pages (all 404: `uuL0gyWG-GER40-Opening-Range-Breakout-Advanced`, `rMMLQqNc-GER40-Opening-Range-Breakout-Simple`), tkey1 `DOhV0uXT` (404); TradingView Strategy Tester panels are not fetchable, so only author-published numbers are usable. No GER40 ORB script with a published tester result was reachable.

## 1 · STRATEGY · 45-minute NY opening-range breakout with a range-midpoint stop
**Rules:** 5-min chart. Build the range over 09:30–10:15 ET. Buy a stop-buy at the OR high, sell a stop-sell at the OR low. Stop = 50% of the OR width (which equals the OR midpoint); target 1.1 × risk; reverse on the stop; flat 15:45 ET. Ignore ranges narrower than 0.35% of price. Symbol "any futures" (screenshot NQ/ES). Timeframe M5, session New York.
**Source:** fabledforman, "Opening-Range Breakout," TradingView, Jul 2025 — https://www.tradingview.com/script/8vjWAdLN-Opening-Range-Breakout/ (opened).
**Evidence:** author-published tester: 50.91% profitable trades, profit factor 1.178, net +$154,141.18, max drawdown $18,624.36. Symbol, period, commission and slippage are not stated ("unknown"); no out-of-sample.
**Critique:** the tester settings are not shown, so the net could be gross; "any futures" plus no period makes it unreplicable as-is. A 45-minute range with a midpoint stop puts the stop close to entry, so cost drag is high relative to R.
**Survives costs?** Unknown at source. On NAS100/US500 the round trip is ~2.0 / ~1.3 pts (costs.md); if the OR is 30–60 pts the stop is 15–30 pts, so a round trip is 5–13% of R — needs the test, and it is the same family the failed `nas100_orb_breakout` (-0.14R after costs) and `us500_orb` came from.
**Next step:** run the draft on NAS100 and US500 M5; then the width filter and the target as the two tuning axes.
**File:** strategies/orb_range_stop/v1.tsf.yaml

## 2 · RULE · NAS100 opening-range base rates: width and weekday decide
**Rules:** a "confirmed" break is a 5-min body close beyond the 30-minute (09:30–10:00 ET) OR. 63% of RTH sessions break the OR in some direction; when the OR is a tight 0.2–0.4% of price a clean break happens in only 43%; by weekday, Wednesday is weakest (40% break) and Friday strongest (55%).
**Source:** tradestar.app, "Opening Range Breakout — NAS100" — https://tradestar.app/strategies/opening-range-breakout (opened).
**Evidence:** 1,368 NAS100 RTH sessions, 2021–2026; a base-rate tabulation, no strategy, no entries, no costs, no out-of-sample split.
**Critique:** "a break happens" is not an edge — the failed formation `nas100_orb_breakout` had a genuine +0.44 ATR directional bias and still lost -0.14R after costs. Width/weekday are descriptive; halves are not shown.
**Survives costs?** Not a trade. Usable only as a filter (skip Wednesday, skip tiny ranges) layered onto item 1.
**Next step:** add a `weekday` and OR-width filter to the item-1 test matrix.
**File:** (none — a filter/statistic, not a strategy)

## 3 · NOT-TO-TRADE · ORB testers that fill at the range level on the signal bar look ahead
**Rules:** entries that fill a limit/stop at the OR boundary and immediately manage the position from the same bar overstate results; the honest fill is the next bar after the level is touched.
**Source:** DanielSaarva, "orb-backtest-audit," GitHub — https://raw.githubusercontent.com/DanielSaarva/orb-backtest-audit/main/README.md (opened).
**Evidence:** a one-line same-bar-fill fix moved an ORB's expectancy from +0.283R to +0.001R and its win rate from 51.4% to 40.1%.
**Critique:** one repository, exact strategy not fully specified; but this is the standard TradingView `strategy.entry` fill-on-touch artefact, so it applies to most published TV ORB testers.
**Survives costs?** n/a — it is a warning: any TV ORB net profit that fills at the range edge on the touching bar is likely inflated. Our own draft enters on a bar close, which avoids it.
**Next step:** distrust published TV ORB net profits unless the fill rule is next-bar; re-check any TV script we adopt.
**File:** (none)

## 4 · LEAD · ORB Laboratory v1.0.12 — the exact ORB research axis list
**Rules:** a modular open-source TV strategy: three independent OR windows; seven entry models (touch breakout, close breakout, break+retest, retest FVG, sweep reversal, fade-first-break, first-break decision tree); breakout buffers in ticks / OR% / ATR; EMA, VWAP, previous-close, ADX and relative-volume filters; min/max OR range; stops (candle extreme, ATR, OR midpoint, opposite range, breakout extreme, OR percentage, FVG); targets (fixed-R, OR projection, ATR, midpoint, opposite); breakeven and ATR trail; EOD force-close; weekday filter; risk-based sizing.
**Source:** DominicFerri, "ORB Laboratory v1.0.12," TradingView — https://www.tradingview.com/script/kYJLrfun-ORB-Laboratory-v1-0-12/ (opened).
**Evidence:** no tester numbers are published; it is a framework, not a result, and the author states results depend on feed, period, session, spread and costs.
**Critique:** not testable as one file. Value is the hypothesis list (touch vs close, retest, midpoint vs ATR stop, fixed-R vs range projection) and an explicit warning that TV records the chart-trigger fill even when the intended price differs.
**Survives costs?** n/a.
**Next step:** use it as the source for a one-axis-at-a-time ORB sweep on NAS100/US500 before trusting any single config.
**File:** (none — a framework, would need new vocabulary such as relative-volume and resting stop orders)

## 5 · LEAD · Big Daddy Max ORB — continuation *or* failed-break fade on the first break
**Rules:** 5-min chart; configurable OR window. Continuation: a close beyond the OR boundary. Fade: the first break fails and closes back inside the range, then trade the opposite direction. Stop = OR midpoint or the opposite boundary; exit at session end; RR configurable.
**Source:** MrWickTrading, "Big Daddy Max ORB Strategy," TradingView — https://www.tradingview.com/script/2uttfmSo-Big-Daddy-Max-ORB-Strategy/ (opened).
**Evidence:** the description is a "Scam or Slam" honest-backtest write-up but publishes no tester numbers; OR window/length not given ("unknown").
**Critique:** because the OR window is not stated it cannot be coded as written. The pure fade was already killed (`turtle_soup_orb_fail_nas100`, flat), so the only new evidence would be whether the decision-tree confirmation (close back inside + rejection candle) beats the plain fade.
**Survives costs?** unknown; the midpoint/opposite stop is wide, which helps against the round trip.
**Next step:** only the fade side is worth testing, and only after the exact OR window is confirmed from the source.
**File:** (none — OR window unknown; needs the exact session to code)

## Good places for future searches
- https://www.tradingview.com/script/kYJLrfun-ORB-Laboratory-v1-0-12/ : richest ORB axis list; no published stats.
- https://tradestar.app/strategies/opening-range-breakout : NAS100 base rates by OR width and weekday; check for US500/GER40 pages.
- https://raw.githubusercontent.com/DanielSaarva/orb-backtest-audit/main/README.md : same-bar-fill audit; apply to any TV tester we adopt.
- https://www.tradingview.com/script/bdiMs6Zy-Negroni-Opening-Range-Strategy/ : pre-market + OR + MAs + prior-session levels (opened; no tester numbers, candlestick-fill caveat).
- https://www.tradingview.com/scripts/orb/ : listing to mine further; most open-source ORB scripts publish no tester numbers.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `orb_range_stop` (strategy): Imported: `strategies/orb_range_stop/v1.tsf.yaml`, untested; the Lab tests it by itself
