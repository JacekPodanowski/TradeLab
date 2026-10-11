# ger40-xagusd-h1-h4-published-rules

Searched: ProRealCode/ProRealAlgos (DAX H1), MQL5 market (GER40 H1), Pineify/TradingView/PineForge (XAGUSD H1). Result: 5 items. Blocked or empty: none this pass; ProRealAlgos hides 2 lines behind an unlock; MQL5 vendor rules are vague.

## 1 · STRATEGY · XAGUSD H1 — dual EMA(20/100) + ATR-expansion, ATR stop/target/trail
**Rules:** XAGUSD, H1, signals on the last closed bar. Long: EMA(20) crosses above EMA(100) AND close above both; short mirrored. Filters: ATR(14) above its 50-bar SMA (volatility expanding) and ATR(14) >= 0.35 USD. Initial stop 1.8·ATR; the code also sets a fixed target at ATR·2.2·1.5 = 3.3·ATR (the prose says "take-profit is not fixed" — the code wins). ATR trailing stop 2.2·ATR, armed once +1.5% in profit. One position, no pyramiding, 120-min cooldown after a close; the opposite crossover closes the position. No session filter in the code (the prose claims London-NY 07:00-17:00 GMT and no Asia — that filter does not exist in the .mq5).
**Source:** Pineify, "Silver XAGUSD Expert Advisor MQL5", full .mq5 source: https://pineify.app/mql5/silver-xagusd-expert-advisor
**Evidence:** Backtest 2021-2025: 54.7% win rate, 18.2% max drawdown, Sharpe 1.18. No trade count, no bar count, no cost model stated, no OOS split.
**Critique:** vendor page; prose and code disagree on the target and the session filter (a red flag for the whole description); no trade count or costs; the ATR-SMA filter is built with `iMA(..., handleATR)`, an unusual construct; not independently replicated.
**Survives costs?** XAGUSD round trip = 0.025 + 0.0014 + 2·0.015 = 0.0564; the ~4x bar is 0.23. H1 silver ATR(14) is often 0.03-0.10, so 1.8·ATR is ~0.05-0.18 and cost eats a real share of the stop. A 54.7% WR alone proves nothing; unknown until tested after costs.
**Next step:** test dual EMA + min-ATR(0.35) + ATR 1.8 stop / 3.3 target / 2.2 trail on XAGUSD H1, 10y, after costs; the ATR-expansion gate needs new engine code.
**File:** none — the vocabulary's `sma` averages only price sources (open/high/low/close/volume/spread/hl2/hlc3/ohlc4), so "ATR(14) above its 50-bar SMA" cannot be written; per brief/how.md, no file.

## 2 · STRATEGY · GER40 H1 — long only above SMA(185) and SMA(16), fixed 67/185
**Rules:** GER40, H1, long only. When close > SMA(185) AND close > SMA(16) AND close > 1000 and no long is open, buy 1 at market; weekdays only; no entry after 17:30; one position. The source also flattens outside 16:59-22:30, so the effective entry window is about 16:59-17:30 (last half hour before the DAX cash close). Fixed stop 67 points, fixed target 185 points (about 1:2.76).
**Source:** robertrader1973, "DAX40 H1 Long Trend System", ProRealCode (code verified): https://www.prorealcode.com/prorealtime-trading-strategies/dax40-h1-long-trend-system/ ; same rule re-tested as "Dual MA Long Trend", ProRealAlgos: https://strategies.prorealalgos.com/dax40-h1-long-trend/
**Evidence:** The ProRealCode page gives no backtest. ProRealAlgos (same rule, up to 2026-09-25, spread 1 point, spread-only costs): best run is S&P500 H1 — PF 1.39, 241 trades, 33.61% win, +4,193 EUR, max DD -856; DAX40 5-min — 1,314 trades, 28.39% win, +5,233 EUR, max DD -2,752 (no PF given); silver H1 — 869 trades, 28.77% win, +22,621 USD, max DD -13,135. Commissions and overnight financing are NOT included.
**Critique:** the headline PF is S&P500, not DAX; the DAX row is 5-min and shows no PF; costs exclude commission and swap, and a 67-point stop with any overnight hold pays GER40 swap; ~29-34% win rate means the whole edge is the fixed 1:2.76 payoff, unaudited out of sample; the author did not answer over what period the parameters were optimized; two of the rule lines are hidden behind ProRealAlgos' paywall.
**Survives costs?** GER40 round trip = 1.2 + 0 + 2·0.6 = 2.4, about 3.6% of the 67-point stop — small if the 1:2.76 payoff holds. But the source test never charged commission or swap; an intraday-only variant avoids swap and is the cleaner test.
**Next step:** test long-only above SMA185/SMA16 with fixed 67/185 on 10y GER40 H1 after our costs, with and without the 16:59-17:30 window; then sweep the fixed stop/target (fixed points are the flagged weakness).
**File:** strategies/ger40_h1_dual_ma_long_trend/v1.tsf.yaml

## 3 · RULE · GER40 H1 long-only mean reversion — hard stops destroy the edge
**Rules (filter/exit rule, not codeable):** Long-only GER40 H1 mean reversion with a two-state regime filter. The system tracks one combined reading of momentum + trend + a cycle measure + volatility, waits for the reading to reach an extreme, then buys a momentum burst inside that zone; if momentum fades it exits, and it may re-buy in the same zone. No hard stop — the author reports every hard-stop level tested destroyed profitability because winning trades average 84+ points underwater before recovering.
**Source:** "GER40 Regime Adaptive EA", MQL5 market product 184857: https://www.mql5.com/en/market/product/184857
**Evidence:** 6-month MT5 tester (Jan-Jul 2026, FOREX.com, 100% quality): 121 trades, PF 1.48, Sharpe 3.95, net $19,217 on $50k, max equity DD 14.05%, WR 30.6%, avg win $1,601 / avg loss -$476 (RR 3.4). Commissioned 2.5y / 15,174-bar study: WR 35.5%, PF 1.65, RR 2.98, avg win 121.8 pts / avg loss -40.9 pts. Cost stress: a 3-point round trip cut net profit 17% (vs 57% for the unfiltered version). Active only ~15% of the time.
**Critique:** vendor product ($1,299+), rules undisclosed (the "combined reading" is proprietary), so not directly testable; the tester window is tiny (6 months); the "independent" study is commissioned by the vendor; a no-stop long-only system carries large adverse excursions per trade and needs small size.
**Survives costs?** Plausible: the only quantitative cost test (3-pt round trip -> net -17%) sits above our GER40 2.4-pt round trip, and the edge is not cost-fragile. Unverified on our bars.
**Next step:** as a reusable rule, test whether the same long-only GER40 H1 mean-reversion entry does better with a wide or absent stop than with 1-2 ATR stops on our data; if the 84-point adverse-excursion claim holds, adopt it as an exit rule.

## 4 · LEAD · GER40 H1 — one intraday trade per session, flat at the close
**Rules:** GER40, H1. At most one trade per day; a stop is set at entry and sizes the position (fixed % equity); always flat at session close (default 10:00-18:30 EET = 09:00-17:30 CET); built-in day filter, spread guard, loss guards. The entry direction rule is not disclosed ("waits for the session to choose a direction").
**Source:** "Quartz DAX", MQL5 market product 192954: https://www.mql5.com/en/market/product/192954
**Evidence:** MT5 tester, DE40, 2019.01-2026.08, real-tick spreads, $100k: Personal profile +380%, max relative equity DD 23.0%, 600 trades, PF 1.55; Prop-firm profile +126%, DD 12.1%; WR 37%, average winner ~2.6x average loser. A real-account signal is linked.
**Critique:** the direction rule is not given, so it cannot be coded; 7-year in-sample on vendor default settings; it does not state whether the tester charged spread, commission and swap; "day filter" is opaque.
**Survives costs?** Likely: one intraday trade/day, flat by the close (no swap), and a ~2.6:1 average win/loss makes the 2.4-point GER40 round trip small relative to the stop — but unverifiable without the entry rule.
**Next step:** treat as a LEAD; if the direction rule cannot be obtained, test the skeleton (one GER40 cash-session trade/day, flat at close) with a simple session-range direction guess and see if costs alone kill it.

## 5 · NOT-TO-TRADE · GER40 H1 — Donchian + MACD + RSI breakout
**Rules:** GER40, H1. Long when MACD(12,26,9) hist is rising and >= 0, close crosses above the 9-bar Donchian high of the previous bar, RSI(4) > 63 and close >= SMA(50); short mirrored with a 7-bar Donchian low, RSI(4) < 31 and SMA(500); exit on the opposite Donchian band.
**Source:** Doctrading, "The DAX Donchian Breakout strategy", ProRealCode: https://www.prorealcode.com/prorealtime-trading-strategies/dax-donchian-breakout-strategy/
**Evidence:** In the page's own comments, a user optimized A/V/RSI and reports it worked 2017-04 to 2018-04 but "the net result is zero" for 2016-04 to 2017-04 at a 1.8-point spread; another commenter notes the near stop is hit far more often than the far target, so the real-time equity curve is flat.
**Critique:** optimized on one year; the author's page gives no period or trade count; it is a near-duplicate of our failed Donchian/Turtle family (donchian20_breakout_continuation, donchian_trend, d1_breakout_55_h4).
**Survives costs?** No — the source itself reports a zero year out of sample at a 1.8-point spread, and our GER40 round trip is 2.4.
**Next step:** skip; recorded so the next agent does not re-test DAX Donchian breakouts.

## Good places for future searches
- https://strategies.prorealalgos.com/ — 177 ProRealTime strategies rewritten to one house style, each with a per-market/backtest table (PF, trades, win %, net, max DD) and stated costs (spread-only); the fastest source for exact ProBuilder rules plus numbers.
- https://www.prorealcode.com/prorealtime-trading-strategies/ — free ProBuilder strategies (many DAX/GER40, some with user backtest comments); pages fetch plain.
- https://www.mql5.com/en/market/mt5/expert — vendor EA pages carry exact-ish rules, tester stats and live signals for GER40/XAGUSD; rules are often deliberately vague (only usable as LEAD/RULE).

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #2 `ger40_h1_dual_ma_long_trend` (strategy): Imported: `strategies/ger40_h1_dual_ma_long_trend/v1.tsf.yaml`, untested; the Lab tests it by itself
