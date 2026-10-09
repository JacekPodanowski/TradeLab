# london-tokyo-open-breakout-fx
Searched: web (TradingView open scripts, MQL5 Market/CodeBase, practitioner and quant backtest blogs, fxbacktest.app, kruegeralgorithms, yuratrading, fxabsolute, btcdana, quant-signals, trade-forex.info). Result: 5 items. Blocked or empty sites: lightwave-labs.com (Its "5-Year Backtesting" 15-min ORB page returned 404; claims unverifiable).

## 1 · NOT-TO-TRADE · Asia/Tokyo-open early-candle breakout loses after spread
**Rules:** Break of the first candle/range at the Asian or Tokyo open, either direction, no filter. Source variants: USDJPY/Asian majors, gold, HK50, JPN225 (real ticks); 22 instruments over 23,520 days for the Asian-range first break.
**Source:** kruegeralgorithms.com, "Overnight Breakouts in Asia and Gold: All 18 Configurations Lose on Real Ticks", 2026-10-05; fxbacktest.app, "Does the Asian Range Break Fade or Follow? 23,520 Days Measured" (2021-2026)
**Evidence:** Krueger: 18/18 configurations negative on real ticks at a random-market benchmark; spread, not signal, causes the loss. fxbacktest: FX first-break reversal 49.4% (z=-1.25, not significant); only ETH/USD continued at 58.2% after a Bonferroni correction. Costs: krueger real ticks; fxbacktest no costs.
**Critique:** Two independent, large samples agree, but fxbacktest is pre-cost and counts reversals, not a traded stop/target rule; krueger's "random-market benchmark" may be a flattering baseline.
**Survives costs?** No. A near-coin-flip directional claim minus spread/slippage is far below the ~4x round-trip hurdle.
**Next step:** Treat as a filter to avoid, not a trade; if anyone codes a raw open-break, expect rejection.

## 2 · NOT-TO-TRADE · London first-hour opening-range breakout (EURUSD, GBPUSD)
**Rules:** Asian/overnight range 00:00-07:59 UTC (or 00:00 server) broken at the London open 08:00-15:59 UTC; take the first boundary break; fixed R target. trade-forex.info: M15, 4 pairs incl. EURUSD/GBPUSD; quant-signals: with and without a 4H EMA200 filter.
**Source:** trade-forex.info "London Opening Range Breakout" (2025-2026); quant-signals.com "London Breakout"; fxabsolute.com "EURUSD London Breakout Backtest"
**Evidence:** trade-forex.info: all instruments negative net after explicit spread/commission/slippage. quant-signals: 511 trades, net negative; EMA200 v2 still negative. fxabsolute: 1,334 weekdays, 1.91M M1 Dukascopy bid bars: 98.7% broke a boundary, median range 29.6 pips, median first break at 32 min, 0.50R continuation 72.3% (95% CI 69.5-74.9%), high-first 50.0% — describes continuation, states no net profit or costs.
**Critique:** fxabsolute's 72.3% "continuation" is measured before costs and defines R as the range, which flatters the hit rate; the two cost-charging sources both lose.
**Survives costs?** No, as a directional first-hour break. The continuation fact is real but likely already in the spread.
**Next step:** Reject the plain ORB; only revisit with a cost-aware, filtered variant.

## 3 · FORMATION · Tokyo 30-min opening-range breakout on USDJPY, range-size + 4H-trend filtered
**Rules:** Range = 00:00-00:30 UTC (Tokyo). Long on a close above the range high, short on a close below the range low, during 00:30-09:00 UTC. Filters: range wider than 35 pips; align with the 4H EMA200 (long only above, short only below). Stop = the opposite range boundary; target = 1.5x the range. Timeframe M15.
**Source:** btcdana.com "How Effective Is the ORB Strategy During the Tokyo Session?" (2026)
**Evidence:** btcdana: USDJPY 287 trades 2023-2024: raw 51.2% win, +0.08R; +ATR-above-20-day-average filter 58.7%, +0.32R; +4H EMA200 56.3%. Opening ranges >35 pips won 61%, <20 pips 43%. Spreads (1.5/2.0/2.5 pips) included. AUD/JPY 47.8% -0.15R and EUR/JPY 49.5% -0.03R (both negative). MQL5 Market product "Tokyo Session RangeBreak UsdJpy Expert" reports a related server-time 03:00-06:00 range, M15, 1,280 trades, PF 1.17, real ticks — a paid EA, no method detail.
**Critique:** Vendor blog, only ~2 years, EUR/JPY and AUD/JPY lose, and the ATR/EMA200 filters are picked in-sample; the "+0.32R" is the best of several variants. Range-based stop and 1.5x-range target cannot be expressed in the draft vocabulary, so the file tests the entry and filters with the standard 1-ATR stop target.
**Survives costs?** Plausible only with the filters: raw +0.08R is below the ~4x hurdle, the filtered +0.32R is near it. Only USDJPY shows it.
**Next step:** TradeLab test on USDJPY 2015-2026; check whether the filter edge holds out of sample and on our spreads.
**File:** formations/tokyo_open_range_break_usdjpy.yaml

## 4 · FORMATION · Tokyo bank-settlement "magic candle" breakout on USDJPY
**Rules:** Reference candle = 00:54-00:57 UTC (09:54-09:57 JST, the daily Japanese bank settlement). Long on a close above its high, short below its low, looked for 01:30-03:30 UTC (10:30-12:30 JST). Stop = opposite side of the Tokyo session; target = 1.5R. Timeframe M1-M3.
**Source:** humayunmha, "Liquidity Sweep Breakout - LSB", TradingView (2025)
**Evidence:** None published. Blog asserts the 09:54 JST candle sets USDJPY's tone and that a break after 10:30 JST continues; described as an SMC/checkpoint method with no counts, period or costs. Method is server-time-free (JST-anchored), which is the useful part.
**Critique:** Zero performance evidence, a single instrument, heavy discretion ("magic candle", wick touches) that the vocabulary flattens; overlaps the many failed Tokyo liquidity-sweep lines in known.md.
**Survives costs?** Unknown; on M1 USDJPY the ~0.6 pip round trip needs a real edge that is not demonstrated.
**Next step:** TradeLab test the fixed-time rule on M1/M15 USDJPY; if flat, close the Tokyo-sweep family for good.
**File:** formations/tokyo_magic_candle_break_usdjpy.yaml

## 5 · LEAD · Asian-session range breakout on USDJPY, positive out-of-sample (rules incomplete)
**Rules:** Breakout of the Asian-session range on USDJPY; the source reports a fixed stop/target and a timed exit, but the exact range window, buffer and exit are not stated in what we read — **unknown**, needs the source's full rule set before coding. Stop = opposite range boundary, which the engine cannot express per side anyway.
**Source:** yuratrading.com "Asian Session Range Breakout" (blog)
**Evidence:** Out-of-sample 2022-2026, 1,012 trades, profit factor 1.16, +$10,230 on $10,000, max drawdown 23.7%, tested at double costs and 10,000 Monte Carlo paths. Contrasts with fxbacktest/fxabsolute (item 1/2) which measure the same break as a coin flip pre-cost.
**Critique:** The positive result may come from the exit timing or the sample period, not the breakout; a single instrument and a promotional blog. The conflict with two independent coin-flip studies is the real signal.
**Survives costs?** The source claims yes at double costs; unverified by us.
**Next step:** Get the full rules and code them; if the edge is in the exit, that belongs in a different draft.

## Good places for future searches
- https://www.btcdana.com/magazine/blog/177 : Tokyo ORB with ATR/4H-EMA200 filters; the only source giving per-variant counts.
- https://yuratrading.com/blogs/range-breakout : Asian-session range breakout, genuine OOS split and cost/Monte-Carlo stress.
- https://fxabsolute.com/research/eurusd-london-breakout-backtest : large M1 EURUSD London-break study; structural stats, no net claim.
- https://fxbacktest.app : "fade or follow" first-break study, 23,520 days, 22 instruments; good random-baseline style.
- https://kruegeralgorithms.com : "Overnight Breakouts in Asia and Gold" real-tick negative study; useful not-to-trade benchmark.
- https://www.mql5.com/en/market/product/188730 : Tokyo Session RangeBreak USDJPY EA, 1,280 real-tick trades, PF 1.17 (paid, method hidden).
- https://www.tradingview.com/script/MN4tJCT5-Liquidity-Sweep-Breakout-LSB/ : JST-anchored magic-candle/checkpoint method, no numbers.
- https://www.trade-forex.info/forex-strategies/london-opening-range-breakout/ : cost-charging London ORB, all pairs negative.
- https://quant-signals.com : London Breakout 511 trades negative; EMA200 variant.
- https://lightwave-labs.com : 15-min ORB claims (AUDUSD +141%, USDCAD +119% OOS) — page returned 404, blocked.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #3 `tokyo_open_range_break_usdjpy` (formation): Imported: `formations/tokyo_open_range_break_usdjpy.yaml`, untested; the Lab tests it by itself
- item #4 `tokyo_magic_candle_break_usdjpy` (formation): Imported: `formations/tokyo_magic_candle_break_usdjpy.yaml`, untested; the Lab tests it by itself
