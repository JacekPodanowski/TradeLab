# xagusd-silver-h4-d1-trend-rules
Searched: GitHub (repos + code search), TradingView /scripts/xagusd + /scripts/silver strategies, ProRealCode silver topics, MQL5 Code Base + blogs, web search. Result: 4 items. Blocked or empty sites: MQL5 Code Base search and TradingView script listings render via JS (only static snippets obtained); MQL5 "SilverBaron S1" gives no exact rules (proprietary "AceTrend" black box, no numbers).

Note on the topic: the strongest silver trend source with a real after-cost tester result is **H1**, not H4/D1; the D1 sources found are either unusable (needs volume/options data) or proxy XAGUSD with an ETF. Findings are reported as such rather than forced onto H4/D1.

## 1 · STRATEGY · Silver H1 "Strong Ichimoku" with a D1 EMA20 bias
**Rules:** XAGUSD, H1 (context D1). Long: on the last closed bar the close is above the Kumo (Senkou A = 26-bar-ago mid of Tenkan/Kijun, Senkou B = 26-bar-ago 52-bar mid); Tenkan (9-mid) crossed above Kijun (26-mid) within 1 bar and both slope up; Kumo the right way round; Chikou (close vs close 26 bars ago) clears price and the old cloud; close above the D1 EMA20. Short is the reciprocal and only below the D1 EMA20. Stop 3.0×ATR14(H1), target 5.0×ATR14(H1), time stop 120 H1 bars.
**Source:** behrouzjt, "Ichimoku_Silver_EA", FTMO_Ichimoku_Silver_H1.mq5, https://github.com/behrouzjt/Ichimoku_Silver_EA
**Evidence:** author's backtests (Pepperstone raw XAGUSD): 2017-06→2026-09, 383 trades, ~+0.183R/trade net of costs; train +0.171R vs test +0.192R; 8/10 calendar years positive. FTMO feed 2021-06→2026-09: 88 trades, PF 1.70, max DD 7.46%. Random-entry control placed the strategy ~+4.7 SD above random entries on the same bars.
**Critique:** single-author numbers, no independent replication; the strong-Ichimoku + D1-bias filters are the kind that get fitted; H1, not the H4/D1 the topic asked for; a 3×ATR stop with a 5×ATR target gives a low win rate that needs many trades to prove out.
**Survives costs?** Likely yes: the stop is ~3 ATR(H1) (many times the ~0.05 XAGUSD round trip), and the reported net expectancy is already after costs. The claim worth testing is whether the edge persists on our M1-derived XAGUSD bars.
**Next step:** run the draft on our XAGUSD bars H1; check the 2016+ window, and whether the D1 bias adds anything versus the Ichimoku block alone.
**File:** strategies/ichimoku_silver_h1/v1.tsf.yaml

## 2 · STRATEGY · XAGUSD "Trend Double Pullback Stable 20"
**Rules:** XAGUSD, H1. Trend filter = EMA stack 12>25>50>70 held for 20 bars (stable, no re-order). Entry after a pullback that reclaims the 12-EMA band in that direction: bar body ≥0.08×ATR, close ≤2.2×ATR from EMA50, no entry within 10 bars of the last exit. Stop = the tighter of close∓1.2×ATR and the 8-bar swing low/high ∓0.3×ATR. Target = 1.8× the risk distance.
**Source:** Yashiine-code, xagusd-trend-double-pullback-stable-20.pine, https://github.com/Yashiine-code/tradingview-breakout-alert
**Evidence:** unknown — no backtest, trade count, or after-cost result published. Pine strategy with default commission/slippage settings only.
**Critique:** no evidence at all; the volatile EMA-stack + pullback family is dense and easy to over-fit; the 8-bar swing-low stop means the "risk" (and so the 1.8R target) changes shape bar to bar.
**Survives costs?** Unknown. The ATR-scaled 1.8R target is large enough in principle, but with no test and a structural stop this is a hypothesis, not a result.
**Next step:** if tested, use the entry as a formation with a fixed 1-ATR stop and 1.8-ATR target; keep the EMA-stack stability and body filters.
**File:** none — the structural stop (max of ATR stop and prior 8-bar swing ±0.3 ATR) and the R-multiple target on that variable stop cannot be expressed with `close.stop_loss: {atr: …}` / `take_profit`, and the vocabulary has no way to reference a computed stop price. Rules given here in words.

## 3 · LEAD · SLV D1 trend strength + momentum "pulse"
**Rules:** SLV (silver ETF) daily, long-only. ADX trend-strength gate plus SuperTrend direction, CCI and QQE momentum confirmation; entries on the momentum pulse, exits on pulse decay / trend flip.
**Source:** Kryptera-K, "SLV-Trend-Strength-Momentum-Pulse-Strategy", https://github.com/Kryptera-K/SLV-Trend-Strength-Momentum-Pulse-Strategy
**Evidence:** author notebook on Yahoo SLV data, 2006→2025, ~106 trades, total +1115%, win rate 47.2%, max drawdown 53.8%. No cost model stated.
**Critique:** SLV ≠ XAGUSD (ETF fee/tracking, and it trades on the equity session, not spot); the 53.8% drawdown suggests the return is regime-dependent; going long-only silver 2006-2025 rides the metal's secular bull.
**Survives costs?** Unproven. Needs re-expression on spot XAGUSD D1 and a cost model before any conclusion.
**Next step:** re-code on XAGUSD D1 using available proxies for the missing indicators — QQE is a smoothed RSI (`rsi`), CCI has no equivalent (try `stoch` or a `roc`/`zscore` stand-in), keep ADX + SuperTrend. Then test long-only vs both sides.
**File:** none — CCI and QQE are not in the vocabulary, and the symbol/quantity of the source is an ETF.

## 4 · NOT-TO-TRADE · Silver M15 range breakout (and the rebound that "works" only before spread)
**Rules:** XAGUSD M15. A breakout of the session/prior range; the poster's variant instead fades the failed break back into the range.
**Source:** ProRealCode, "silver-range-m15-test", https://www.prorealcode.com/topic/silver-range-m15-test/
**Evidence:** the plain M15 breakout backtest lost money; reversing it into a range-rebound trade gave profit factor 1.13. The test was run **without** spread/commission.
**Critique:** a 1.13 PF is inside the range that XAGUSD costs erase; the result is one poster's setting, not replicated; the M15 range edges are close to the ~0.05 round trip.
**Survives costs?** No — XAGUSD round trip is ~0.05 price units against M15 range distances; a 1.13 pre-cost PF does not clear ~4× the round trip.
**Next step:** do not file; treat as confirmation that silver **intraday mean-reverts around intraday ranges** (the ProRealCode moderator makes the same point) — use it to filter, not to trade.
**File:** none (NOT-TO-TRADE).

Also seen and skipped (no new evidence beyond `brief/known.md`): TradingView `lx4O1PPu` "Gold-Silver-30m" (EMA162 + RSI 35/65) re-treads the failed EMA/RSI-reversion line; TradingView `42w6YZPi` "Amazing strategy for silver" (H1 MACD-histogram + SMA, 3-higher-highs, exits next candle) is described ambiguously and its 1-bar hold cannot beat the spread; MQL5 "Quantum XAUUSD Silver Trader", "SafeScalperPro", "Xagusd Sentinel" and the pineify.app "Silver XAGUSD EA" are closed/weighted black boxes or AI-generated marketing pages with unverifiable numbers.

## Good places for future searches
- https://github.com/behrouzjt/Ichimoku_Silver_EA : full MQL5 source + .set for a silver trend system with published after-cost results; mine its siblings.
- https://www.mql5.com/en/code : free Code Base; search UI is JS so query by Google/Bing `site:mql5.com/en/code XAGUSD`, entries often carry backtest text.
- https://github.com/Yashiine-code/tradingview-breakout-alert : XAGUSD pullback/breakout Pine strategies (no evidence yet).
- https://www.prorealcode.com/topic/silver-range-m15-test/ and ProRealCode silver topics: practitioner silver tests (usually pre-cost).
- https://www.prorealcode.com : forum silver topics useful for cheap "does it lose" checks before spending a draft on them.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `ichimoku_silver_h1` (strategy): Imported: `strategies/ichimoku_silver_h1/v1.tsf.yaml`, untested; the Lab tests it by itself
