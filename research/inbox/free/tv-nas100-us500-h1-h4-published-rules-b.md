# tv-nas100-us500-h1-h4-published-rules-b
Searched: TradingView script/strategy listings and pages for NAS100/US500 on H1/H4 (nasdaq, sp500, h1, strategies tags; scripts r83gPQKF, 6MS9wMJ9, dwjybp5i, O4PX6w2i, TlOcVraF, LuWMkgYU, J1U1NNgx), pinescriptforge.com per-symbol pages, tradesearcher.ai, neuronalgo.com, GitHub Pine repos. Result: 2 items (2 STRATEGY) + 3 leads. Blocked or empty sites: tradingview.com/scripts/h1/?script_type=strategies (empty), tradingview.com/script/TS5lqYv4 (404), thinkmarkets.com (403).

## 1 · STRATEGY · ICT NAS — Pre-BOS retest on NAS100 (H1)
**Rules:** NAS100, 1H (source also states 15m). Setup B (retest): a swing high is broken in an uptrend (structure BOS up) → price pulls back to the broken swing level → enter long on the reclaim/close above it; mirror for shorts on a broken swing low. Only long above the EMA, only short below it. Entries confirm on candle close (no repainting). Stop behind the swing; bank half at +1R; move stop to breakeven; then trail behind structure. (The source's primary Setup A enters the fair-value gap left by the breakout leg on the pullback; a 3-bar FVG is not expressible in the engine vocabulary, so only Setup B is coded and A is documented here.)
**Source:** theblckfarmer, "ICT NAS", https://www.tradingview.com/script/r83gPQKF-ICT-NAS/
**Evidence:** Backtest (not live), real NAS100, ~2yr, stated no-lookahead, 70/30 out-of-sample split, costs included, scored at a flat 2R per win. 1H: 69% in-sample / 61% out-of-sample win, profit factor ~3–4, +92R / +19R — but only 23 out-of-sample trades on 1H. The 15m version was the robust one (144 OOS trades, PF 4.4) but is outside this topic's H1/H4 scope.
**Critique:** The 1H sample (23 OOS trades) is far too small to trust; +19R over 23 trades is one or two big trend rides. Profit factor is stated loosely (~3–4). The author admits the live trailing stop inflates the chart's win rate to ~89%. Setup A (the FVG entry) is the actual edge the author emphasises and is not coded.
**Survives costs?** NAS100 round trip ≈ 2.0 pts (spread 1 + slip 0.5) + swap −3.5/night long. With a stop "behind the swing" the R-distance is wide (typically tens of points on H1), so 2 pts of cost is well under 0.1R — cost is not the killer here. The killer is the tiny sample and the strong per-symbol (NAS) curve-fit risk.
**Next step:** Run on our 10Y NAS100 H1+H4; require the retest (Setup B) trigger and the EMA directional filter; check whether the edge holds on US500 too, and whether requiring an actual gap (Setup A) improves it if it can be coded later.
**File:** strategies/ict_nas_prebos_retest/v1.tsf.yaml

## 2 · STRATEGY · NASDAQ 100 Peak Hours (NY open window)
**Rules:** NAS100, timeframe unknown (page does not state; likely intraday — coded on M15/H1). Only inside 09:30–11:30 GMT-5 (= America/New_York), the first two hours of the US cash session. Long when EMA9 > EMA21, RSI(14) > 50 and close > VWAP; short on the mirror (EMA9 < EMA21, RSI < 50, close < VWAP). ATR(14) volatility filter allows trades only when volatility favours the setup. Exit: ATR(14) dynamic/trailing stop + a predefined time exit + a trend-reversal exit. Risk advised at no more than 5–10% of equity per trade in default settings.
**Source:** syncsd117, "NASDAQ 100 Peak Hours Strategy", https://www.tradingview.com/script/6MS9wMJ9-NASDAQ-100-Peak-Hours-Strategy/
**Evidence:** Page states a backtest over "a significant dataset" with a sample of more than 100 trades, and that testing accounted for slippage and commission. No win rate, PF, drawdown, period, or per-trade numbers are published, and the timeframe is not stated.
**Critique:** Numbers are asserted, not shown — "more than 100 trades" and "slippage and commission" is a claim, not evidence. The first-two-hours window is the highest-volume, most-efficient part of the NAS session, exactly where a VWAP/EMA momentum edge is most likely to be arbitraged away; a 2-hour daily window that only longs/shorts with trend can also just ride beta. The exact timeframe and the "volatility filter" threshold are unspecified, so the coded version is my best reading.
**Survives costs?** With an ATR(14) stop on an intraday NAS100 frame the R-distance is modest (a few to tens of points); on M15 the ~2 pt round trip is maybe 0.1–0.3R — borderline but survivable if the win rate/target hold. The unstated cost-inclusive sample cannot be checked.
**Next step:** Run on our 10Y NAS100 M15/H1; bin by session-open volatility; test whether the edge is just US-equity opening drift (compare against a same-window buy-and-hold). Also test on US500.
**File:** strategies/nasdaq100_peak_hours/v1.tsf.yaml

## 3 · LEAD · QQQ Strategy v2 "ESL" (1H, QQQ/SPY)
**Rules:** 1H on QQQ/SPY (proxy for NAS100/US500). Many long/short switches driven by a custom signed standard-deviation channel and a third-party "Ultimate RSI" (LuxAlgo) signal; EMA/session logic. Entry/exit are a state machine the page describes in words, not in exact codable rules.
**Source:** TradingView open-source script dwjybp5i, "QQQ Strategy v2 ESL".
**Evidence:** No published backtest numbers, no trade count, no costs.
**Critique:** Not testable as written — depends on two external/custom indicators whose formulas are not in the engine vocabulary (no `vortex`-style custom fns). Belongs in LEAD only.
**Survives costs?** Unknown — no numbers.
**Next step:** Only if the source code's exact channel/RSI formula can be transcribed; otherwise skip.
**File:** none (vocabulary cannot express the custom signed-stddev channel and Ultimate RSI).

## 4 · LEAD · TradingView ES/NQ + SP500 session scripts (wrong timeframe)
**Rules:** SPX/NAS listings surfaced: "ES/NQ Execution System v2" (5m), "SP500 Session Gap Fade" (5m), a 3-min BTFD, "Hobbiecode SP500 IBS" (D1), "Bobo PAPATR" (15m), "NTR NASDAQ M1 – Trend Runner" (M1), "NY VIX Channel Trend" (1–30m, needs a VIX feed).
**Source:** TradingView SPX/NAS script listings (pages opened: O4PX6w2i, LuWMkgYU, J1U1NNgx, TlOcVraF).
**Evidence:** Various; mostly no cost-inclusive H1/H4 backtest with 100+ trades.
**Critique:** All outside H1/H4, or need an external feed (VIX). Not this topic.
**Survives costs?** N/A.
**Next step:** None for this topic; M5/M1 intraday index scripts are a different queue item.
**File:** none.

## 5 · LEAD · pinescriptforge.com per-symbol backtest pages (NQ/ES ORB, Elder Ray)
**Rules:** pinescriptforge.com publishes per-symbol pages with 1H/4H/Daily coverage (e.g. 6C Elder Ray 0.97 PF, 46.4% WR, n=304) and an NQ opening-range-breakout page.
**Source:** https://pinescriptforge.com/nq/opening-range-breakout/backtest and the site's per-symbol index.
**Evidence:** Per-symbol backtest tables (PF, win rate, trade counts). NQ Elder Ray (H1/H4) was already taken by the sibling topic "a", so it must not be duplicated here.
**Critique:** Elder Ray is a low-PF mean-edge and ORB on indices is a known dead line (see known.md).
**Survives costs?** Elder Ray PF 0.97 < 1 before our costs → loses. ORB is a dead line.
**Next step:** None — dead line / already used.
**File:** none.

## Good places for future searches
- https://www.tradingview.com/scripts/nasdaq/ and .../sp500/ with the "strategies" script_type filter: engine is open-source but H1/H4 + cost-inclusive + 100+ trades is rare; M1–M15 dominates.
- https://pinescriptforge.com/<symbol>/: per-symbol backtest tables with trade counts (Elder Ray family mostly taken; other families unchecked).
- https://github.com/LePotoRico2105/pine-script-strategies: open-source Pine v5, anti-repaint, but FX/XAUUSD-only (no NAS100/US500).
- thinkmarkets.com: blocked (403) if an index-education angle is needed.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (EXECUTOR.md task 4). Items without a draft: review as usual.

- item #1 `ict_nas_prebos_retest` (strategy): Imported: `strategies/ict_nas_prebos_retest/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `nasdaq100_peak_hours` (strategy): Imported: `strategies/nasdaq100_peak_hours/v1.tsf.yaml`, untested; the Lab tests it by itself
