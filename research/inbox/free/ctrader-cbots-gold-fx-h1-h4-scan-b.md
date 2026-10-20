# ctrader-cbots-gold-fx-h1-h4-scan-b
Searched: cTrader Store cBot pages for XAUUSD/EURUSD/GBPUSD/USDJPY (product pages, cBots catalogue) and the realbacktesting vendor site. Result: 4 items. Blocked or empty sites: ctrader.com/algos (404, known); products/346 (GBPUSD M15, rules vague), products/5523 (Trend Pilot, ships no defaults), products/5796 (AUDCAD grid) skipped.

## 1 · STRATEGY · Bullion Horizon four-reading confluence, single ticket (XAUUSD H1)
**Rules:** XAUUSD H1, scored on the closed bar. Four readings of -1/0/+1: trend (close > SMA20 > SMA50 = +1, mirror = -1), RSI (below 35 = +1 for buys, above 65 = -1), cycle (close vs close 20 bars back), price action (higher high + higher low vs the previous bar, mirror). Enter long when the signed sum >= Minimum Confluence Score (3 in the single-ticket presets, 2 in the grid), short on the mirror. Filters: optional ATR floor (skip quiet bars), spread cap, weekday window 08:00-22:00 (Friday to 20:00, clock selectable), news filter +/-60 min around USD/EUR high-impact events. One ticket, hard stop and target sized from Risk Percent (sizes not published), optional recovery ladder, timed daily close 23:50. Grid mode deliberately not coded (our rules reject it).
**Source:** cTrader Store, Bullion Horizon by kestutisdigital, https://ctrader.com/products/5534
**Evidence:** cTrader's own backtest of the shipped GRID configuration, IC Markets tick data, 27 Feb - 21 Sep 2026 (6.5 months), 10,000 USD, 1:100, commission 27.5 USD/million, no slippage: ROI 15.6%, PF 2.33, max DD 6.9%. Single-ticket preset numbers not shown. 0 reviews, 3 purchases.
**Critique:** the published figures are the grid variant (adds to losers, shipped with no basket stop - the page itself warns of margin-call risk), in a short gold-heavy window with no slippage; the single-ticket variant we coded has no published results; RSI length, stop and target sizes are unpublished (we assume RSI 14, 1.5/2.0 ATR); news filter, spread cap and the 23:50 daily close are outside our vocabulary and left out (max_hold 24h and before_weekend stand in for them); price-action lookback not stated by the source.
**Survives costs?** unknown, worth one test: a 1.5-2 ATR H1 hold on gold pays in price units far above our 4 x 0.32 round trip, but only if the confluence discriminates - nothing published shows it does.
**Next step:** run the draft; keep if >=100 trades on 10Y and 3Y above +0.02R/tr; tune min_score 2-4, RSI levels, and drop the 08:00-22:00 window first if the trade count is too thin.
**File:** strategies/bullion_horizon_confluence/v1.tsf.yaml

## 2 · LEAD · realbacktesting Pegasus Gold: 11-strategy XAUUSD book, reproducible free edition
**Rules:** unknown - internals are not published; labels only: 11 strategies in one cBot on Gold - Volatility 8h, Trend 6h x4, Breakout 6h, Momentum 6h, Mean reversion 6h, Volatility 6h, Breakout 8h, Seasonal 2h; 5% daily-loss guard, 25% max-drawdown guard, 5 risk presets, stop on every position (values unknown). 6h/8h/2h sit outside our M1-H4 timeframe grid even if the rules appear.
**Source:** realbacktesting, Pegasus Gold, https://realbacktesting.com/pegasus-gold.html ; free backtest-only edition https://ctrader.com/products/4740
**Evidence:** cTrader backtest, FP Markets, 2024-01-01 to 2026-07-01, m1 bars from the broker's server, fixed 23-pip spread, commissions and swaps, EUR 80,000 start: +156.13%, CAGR +45.74%, max equity DD -8.48%, PF 2.33, 639 trades, 19/31 months positive (report v2.3, CSV downloadable on the page). Demo on Skilling via Myfxbook since 2026-07-22: +3.09%, DD -1.14%, PF 1.49 over 90 days (checked 2026-10-20). The free edition reproduces the run in your own cTrader (Store card: PF 2.33).
**Critique:** one mostly-trending gold window, selected after the fact; headline PF 2.33 vs the demo's 1.49 PF already after 3 months of live quotes; m1 bars, not ticks; "23-pip spread" with the pip definition unstated; strategy rules hidden - nothing codeable, and 6h/8h/2h could not be expressed here regardless.
**Survives costs?** cannot judge without rules; the demo PF 1.49 after real costs is the only post-selection figure, and it is a 90-day sample on virtual funds.
**Next step:** fetch the vendor's documentation and proof pages (realbacktesting.com parameters/results pages, linked from the page opened here) and the free edition's visible defaults; only if a leg's actual rules surface, translate the closest 2h/4h leg as an M1-M4 test.

## 3 · LEAD · realbacktesting Olympus Atenea: gold Range Expansion + Multi-Gate, GBP/USD Trend
**Rules:** unknown - internals are not published; 8 strategy labels: S01 FTSE 100 Rebalance, S02 NZD/USD Trend, S03 Gold Range Expansion, S04 GBP/USD Trend, S05 FTSE 100 Risk Premium, S06 USD/CAD Momentum, S07 DAX Failed Break, S08 Gold Multi-Gate. No grid, no martingale, no averaging into losers; every position carries a stop; 20% max-drawdown guard, 5% daily-loss guard; 103 parameters; trading schedule off by default.
**Source:** cTrader Store, realbacktesting Olympus Atenea, https://ctrader.com/products/5600
**Evidence:** cTrader-native backtest, Skilling tick data, 01 Sep 2025 - 01 Sep 2026, EUR 10,000, real commission + swap, default Aggressive preset: +56.86%, max equity DD -6.86% (Store header says 6.82%), PF 1.57, 379 trades, win rate 44.1%, 11/12 months positive (worst -2.39%). The vendor states the year sits inside the window the book was selected on. Free backtest-only edition exists. Sibling books over the same year: Zeus +37.30% / -7.42% DD, Hera +63.65% / -4.45% DD, claimed daily-P&L correlation 0.08-0.15 between the three.
**Critique:** a single in-sample year the vendor admits is selection-window; rule internals hidden; the guards (5% daily, 20% max DD) may be doing part of the work; the gold and GBPUSD legs are the topic's markets, the other four are outside it.
**Survives costs?** unknown - commission and swap included and a stop on every trade make this more credible than typical Store numbers, but nothing is codeable from labels.
**Next step:** chase S03/S08/S04 definitions on the vendor site's documentation pages (linked from pages opened here) before spending more search on the Store; if found, pick one gold leg and translate exactly.

## 4 · NOT-TO-TRADE · GoldSentinel Asian-session range breakout (XAUUSD, and its USDJPY sibling)
**Rules:** XAUUSD, range defined 08:05-11:05 local (Asian/London overlap), buy stop and sell stop at the range bounds, opposite order cancelled when one triggers, percentage stop (1% default), daily close 23:50, per-weekday direction filter (vendor's recommended settings: Tuesday, Thursday, Friday only), M1 bars.
**Source:** cTrader Store, Breakout Strategy cBot v2.2 XAUUSD by RomanR, https://ctrader.com/products/3918
**Evidence:** the vendor's own numbers: PF 1.16, max DD 19.31% (page header); balanced scenario 2012-2026 at 2% risk: +181%, average +12.1%/yr, max balance DD 19.3%, 2,125 trades, 13 of 15 profitable years, explicitly no commissions, 13-pip fixed spread; prop scenario 2023-2026 at 0.8% risk: +22.9%, max equity DD 9.76%, 501 trades. The linked USDJPY sibling on the same page shows PF 1.06.
**Critique:** gross PF 1.16 (gold) and 1.06 (yen) over 14 years before commission and slippage; 19.3% drawdown at only 2% risk; the friendly yearly averages hide a near-random edge; Asian/London session breakouts on gold are a family we already failed (asian_range_london_breakout, asian_session_fakeout, xauusd_asia_drift).
**Survives costs?** no: at 1.16 gross, our 0.32 gold round trip (and 0.0165 on USDJPY) plus overnight swap take it to about zero or below - the same place our own archived drafts landed.
**Next step:** none - do not re-test session range breakouts on gold or its siblings; cite the vendor's own PF when the idea returns.

## Good places for future searches
- https://realbacktesting.com/ : vendor site - free backtest-only editions of every book, downloadable report CSVs, public Myfxbook demo tracking; the best reproducibility pattern seen on Store bots, and its documentation/parameters pages may publish what the Store descriptions hide (site opened, sub-pages not).
- https://ctrader.com/products/4740 : Pegasus Gold Free - reproduce the 11-strategy gold book's +156.13% / PF 2.33 backtest in one's own cTrader; defaults may expose parameter ranges.
- https://ctrader.com/products/5600 : Olympus Atenea - gold Range Expansion + Multi-Gate and GBP/USD Trend legs with 12M tick-data numbers, free edition, links to the Zeus/Hera siblings.
- https://ctrader.com/products/3918 : GoldSentinel XAUUSD with the linked USDJPY sibling (products/3962) - published session-breakout numbers on our symbols, weak enough to close the family rather than open it.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (EXECUTOR.md task 4). Items without a draft: review as usual.

- item #1 `bullion_horizon_confluence` (strategy): Imported: `strategies/bullion_horizon_confluence/v1.tsf.yaml`, untested; the Lab tests it by itself
