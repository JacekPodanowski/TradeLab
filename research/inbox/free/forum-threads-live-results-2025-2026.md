# forum-threads-live-results-2025-2026
Searched: Elite Trader, Trade2Win, Forex Factory, MQL5 signals, Reddit r/algotrading r/Forex. Result: 3 items. Blocked or empty sites: none.

## 1 · FORMATION · Non-Directional XAUUSD Micro-Hedging (Elite Trader / Myfxbook freesmart)
**Rules:** XAUUSD M5/M15. 52-module delta-neutral engine: dynamic micro-lot hedging around evolving price, spacing and size adjust to volatility/spread/regime. Hard equity drawdown circuit breaker (~17.3% max historical). All positions closed by NY Friday close. No directional bias; symmetry target ~51% long / 49% short. ECN-only (Vantage raw spread).
**Source:** Elite Trader thread "Live Audit 500,000+ Executions in 14 Months: A Non-Directional XAUUSD Quant Architecture" (Jul 23, 2026). Myfxbook search "freesmart" for verified track record. MT5 investor read-only access offered.
**Evidence:** Live on Vantage since Jun 2025 (14 months). 500,000+ real executions. Max drawdown 17.3%. Market symmetry 51.4/48.6. Fully automated MQL5. Verified via broker-verified Myfxbook + MT5 investor access.
**Critique:** High trade count inflates apparent significance; micro-lot sizing means per-trade edge is tiny. Survival depends on spread/commission staying low (Vantage ECN). Circuit breaker untested in extreme flash-crash. No published per-trade expectancy or profit factor. "Non-directional" claim needs stress-test against sustained trend (2020-2021 gold).
**Survives costs?** Plausible on Vantage ECN raw spread + commission (~$3/rt lot). Micro-hedging captures spread differential but 500k trades = huge cumulative cost. Author claims gains offset spread before reset. Needs independent replication on same broker conditions.
**Next step:** Request MT5 investor password; replicate logic in backtest with realistic raw spreads, commissions, slippage, swaps. Test 2020-2021 gold regime. Verify circuit breaker triggers correctly.

## 2 · STRATEGY · AI Multi-Pair Trend Follower (Reddit u/Hot-Mixture109 / Myfxbook)
**Rules:** EURUSD, GBPUSD, other majors. Fully automated "AI trading bot" on VT Markets MT5. Entry/exit logic not disclosed (black box). Risk per trade implied ~0.25-0.5% (user mentions 0.25% risk elsewhere). No martingale/grid claimed.
**Source:** Reddit r/ai_trading "Live AI trading bot — myfxbook verified, 1,105 trades, +204% gain" (Jul 11, 2026). Myfxbook link not provided in thread; user shares stats in post.
**Evidence:** Live since May 2025 (14+ months). 1,105 trades. +204.94% all-time gain. Win rate 81% long / 77% short. Profit factor 4.38. Expectancy 25.6 pips ($576.84). 2026 YTD: +125.11%, 832 trades, 78% WR, $477k profit. Peak equity $1M+, current $287k after $800k withdrawals vs $450k deposited.
**Critique:** No strategy rules disclosed — cannot evaluate edge source. PF 4.38 over 1100 trades is extreme; suggests either curve-fit, hidden martingale, or unrepresentative market regime (2025-2026 trend-heavy). Max drawdown not stated. Withdrawals distort compounding track record. VT Markets is offshore (Vanuatu) — regulator quality lower. No out-of-sample or walk-forward shown.
**Survives costs?** VT Markets raw spread + commission unknown. 25.6 pip expectancy on majors is large enough to absorb typical CFD costs (~1-2 pips + commission). But if PF is inflated by few large winners, cost sensitivity high.
**Next step:** Demand full Myfxbook tear-sheet (drawdown, MAE/MFE, trade list). Ask for rule disclosure or at least regime classification. Backtest proxy logic on 2020-2024 data. Verify broker execution quality.

## 3 · LEAD · Akali EA XAUUSD Scalper (MQL5 Yahia Mohamed / Live Signal 2328761)
**Rules:** XAUUSD M5/M15. Precision scalping with tight trailing stop. News filter (Forex Factory high-impact USD events). Max spread/slippage filters. Exness/IC Markets/Vantage supported. No grid/martingale. Fixed fractional sizing.
**Source:** MQL5 profile Yahia Mohamed (yahia912). Live signal #2328761 started Aug 2025. Product page Akali EA.
**Evidence:** Live signal 13+ months (Aug 2025 → Sep 2026). Overall return ~140% (per author). Recent 6-month drawdown acknowledged (Mar 2026 post). 80% return at launch, now 140% after drawdown. v1.41 (Sep 2026) fixes news filter timing, Exness compatibility.
**Critique:** Signal page not fully accessible without login; independent verification limited. Author admits "worst performance in 6 months" recently — regime sensitivity. Trailing-stop scalpers often fail when volatility regime shifts (2020-2021 gold). No published profit factor, expectancy, or max DD on signal page snippet. $99 EA price suggests retail marketing.
**Survives costs?** Tight trailing stop = high turnover. Needs ultra-low spread (<15 pts) + low commission. On IC Markets/Vantage raw (~$3/rt + 8-12 pts spread), may survive if win rate holds >70%. But recent drawdown suggests edge degraded.
**Next step:** Subscribe to signal ($30/mo) or use MQL5 free 1-week trial to download full trade history. Analyze trade-level data: expectancy, MAE/MFE, hold time, slippage. Stress-test on 2020-2021 gold ticks.

## Good places for future searches
- https://www.elitetrader.com/et/threads/live-audit-500-000-executions-in-14-months-a-non-directional-xauusd-quant-architecture.390648/ — primary source for Item 1; MT5 investor access allows full audit
- https://www.myfxbook.com/members/freesmart — verified track record for Item 1 (search "freesmart")
- https://www.mql5.com/en/signals/2328761 — Akali EA live signal (Item 3); requires MQL5 login for full stats
- https://www.reddit.com/r/ai_trading/comments/1utou6f/ — Reddit thread for Item 2; author may share Myfxbook link on request
- https://www.mql5.com/en/users/mqlcharmant77/signals — Burning Grid signals (grid-based, archived in known.md as failed type) but long live history for cost-model reference