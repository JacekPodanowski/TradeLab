# tv-xauusd-h4-trend-scripts
Searched: TradingView scripts/XAUUSD + gold listings and 3 script pages, MQL5 CodeBase gold EAs, MQL5 blogs, 4 web searches. Result: 5 items. Blocked or empty: quant-signals.com (525, origin down); TradingView Strategy-Tester stats (rendered by JS, absent from fetched page); TradingView Pine source (stripped by fetch).

## 1 · STRATEGY · XAUUSD H4 Donchian break above EMA200 (2 ATR stop, 2R target)
**Rules:** XAUUSD, H4, long only. Filter: H4 close above EMA(200). Entry: an H4 bar closes above the previous 20-bar high. Stop: 2 × ATR(14). Exit: 2R target (2 × stop distance). Risk 1% per trade.
**Source:** RanaAli878, "Gold Breakout EA for XAUUSD H4 +90% in a 2020-2026 backtest", https://www.mql5.com/en/code/77691
**Evidence:** Author's report Jan 2020–Sep 2026 on XAUUSD H4: +9,029.72 on 10,000 at 1% risk, PF 1.77, max DD 11.38%, 6 of 7 years profitable. The author states most of the gain is 2024–2025; 2020–2023 yearly results are only -2.9% to +5.1%. Costs: author says spread/commission/swap were included (exact values unknown). Out of sample: none — a single in-sample run, no code, no walk-forward.
**Critique:** This is a near-duplicate of the failed Donchian/Turtle line (known.md: `donchian_trend` 3Y -0.05R/tr, `donchian20_breakout_continuation` no edge) and is brought back only on new evidence: the explicit EMA200 trend filter, a fixed 2R target, and a cost-inclusive multi-year report. But there is no code, no OOS split, no multiple-testing correction, and the 2024–2025 gold bull dominates the equity curve.
**Survives costs?** Unknown from the source. Per gold round trip is 0.32 (spread 0.15 + commission 0.07 + slippage 0.1) plus swap -0.45/night on longs. A 2R winner on H4 is roughly 2×ATR (~$8–12), far more than 4× the cost, so the geometry can survive — but our own generic Donchian drafts lost after costs, so the raw edge is doubtful.
**Next step:** Run exactly as coded on 10y of XAUUSD H4; report 5y/10y and per-year; then A/B the exit from item 2 on the same entry.
**File:** strategies/xauusd_h4_breakout_ema/v1.tsf.yaml

## 2 · RULE · On gold H4 a 10-bar channel exit beats the ATR trail and the fixed 2R
**Rules:** Same breakout entry as item 1, but exit when price closes beyond the opposite 10-bar Donchian extreme (Turtle 10/20 style) instead of taking 2R or trailing by ATR.
**Source:** RanaAli878, "Turtle Breakout Indicator Tested on Gold: Profitable in 2025 and 2026 (70)", https://www.mql5.com/en/code/77687
**Evidence:** XAUUSD 2025: 10-bar channel exit PF 2.34 vs ATR-trail 1.68 vs 2R target 1.26. XAUUSD 2026: PF 1.70 vs 1.42 vs 1.20. Tested on H1 and H4; the author says all twelve exit/timeframe combinations were profitable. Period only 2025–2026; trade counts not captured.
**Critique:** Two years only and exactly the strong gold trend; same author as item 1; twelve combinations is selection without correction; no independent replication; cost model unknown.
**Survives costs?** Plausible if the entries are the item-1 breakouts (target-scale moves), but unverified: shorter holding than a fixed target cuts swap, an ATR trail pays more spread via stops.
**Next step:** Apply the 10-bar channel exit to item 1's exact entry on our gold H4 history; compare 5y/10y against the fixed 2R.
**No file:** `brief/how.md`'s only `trailing` type is `atr`; a Donchian-channel trailing exit needs new code (rule stated above).

## 3 · RULE · Five gates that isolate gold H4 trend trades
**Rules (entry trigger not given):** take XAUUSD H4 trend trades only when (1) H4 EMA(50) > EMA(200) by at least 0.3 × ATR; (2) ATR(14) between 200 and 2500 points; (3) H4 ADX > 20; (4) entry between 07:00 and 18:00 GMT, skipping the 12:00 GMT bar; (5) close > daily MA(200) and the daily MA(200) rising over 20 bars.
**Source:** MQL5 blog 770260, "Why XAUUSD H4 Is the Sweet Spot for Trend-Following EAs (8-Year Analysis)", https://www.mql5.com/en/blogs/post/770260
**Evidence:** Author's 8-year test 2018–2026: 339 trades, PF 1.72, max DD 21.08%, win rate 47.2%. The reported "Sharpe 29.87" is impossible, so the report contains at least one gross error. Vendor-backed (Gold Trend Master H4, $299).
**Critique:** Vendor source, no replication, no entry trigger (so untestable alone), 21% DD is high, and the ATR 200–2500 band is gold-price-level dependent and will drift.
**Survives costs?** N/A standalone; as gates they cut trade count, so per-trade costs weigh more.
**Next step:** Add the five gates one at a time to item 1's breakout and measure the 10y edge change.
**No file:** a RULE with no entry trigger — test in words.

## 4 · LEAD · Three white soldiers / three black crows + EMA 50/200 + RSI 35/65 on XAUUSD H4
**Rules:** XAUUSD H4: after three consecutive full-bodied candles in one direction, in the EMA(50)/EMA(200) trend, with RSI(14) beyond 35/65, enter that direction; stop beyond the first candle's low/high. Exact trigger and target need the page.
**Source:** MQL5 blog 768693, "XAUUSD H4 Trading Strategy: Three White Candles & Three Black Crows + EMA 50 & 200 + RSI 35 & 65", https://www.mql5.com/en/blogs/post/768693
**Evidence:** Not captured past the title: period, trades and costs unknown.
**Critique:** Candlestick-pattern-at-extreme families mostly failed (pin bar, engulfing); no numbers seen.
**Survives costs?** Unknown.
**Next step:** Open the page; if it gives a clean entry/stop/target and period, write a strategy draft next pass.
**No file:** details not fully read.

## 5 · LEAD · Golden Trident — swing-anchored VWAP, daily XAUUSD
**Rules:** Daily XAUUSD, long only. Swing structure (most recent break is a higher high) + price above EMA(200), an anchored VWAP re-anchored at each structure flip, an ATR-based chop filter that skips low-range conditions, a wide ATR "catastrophe" stop, exit on a structure flip. Defaults not published.
**Source:** TradingView script Eq4kPrrJ, "Golden Trident", https://www.tradingview.com/script/Eq4kPrrJ/
**Evidence:** None. The description gives no tester numbers, and TradingView's Strategy-Tester equity/PF/trades are dynamic (JS) and not in the fetched page.
**Critique:** Practitioner/vendor script, no published OOS; its headline claims cannot be checked from the page.
**Survives costs?** Unknown; daily holds pay gold swap (-0.45/night long), which is heavy for a long-only daily system.
**Next step:** Fetch the Pine source for defaults (structure lookback, anchored-VWAP reset rule, chop thresholds); codable except anchored VWAP.
**No file:** anchored VWAP is not in the vocabulary (only session `vwap`), and defaults are unknown.

## Good places for future searches
- https://www.mql5.com/en/code — CodeBase gold EAs carry full rules plus real-tick reports; filter for XAUUSD.
- https://www.mql5.com/en/blogs/post/770260 — the 8-year gold H4 filter study behind a vendor product.
- https://www.tradingview.com/scripts/xauusd/?script_type=strategies — listings carry full descriptions; single script pages fetch plain.
- quant-signals.com/xauusd-trading-strategies — returned 525 (origin down); retry later (claims 8,693 trades across gold strategies).

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `xauusd_h4_breakout_ema` (strategy): Imported: `strategies/xauusd_h4_breakout_ema/v1.tsf.yaml`, untested; the Lab tests it by itself
