# weekly-monthly-trend-rotation-indices-gold
Searched: Faber QTAA, Antonacci dual momentum (GEM), quanterlab GEM decomposition, boringedge BTC 200-day SMA, Krüger gold trend, Zakamulin/Sullivan MA-timing. Result: 5 items (0 draft files — see each item). Blocked or empty sites: quantifiedstrategies.com (blocked), papers.ssrn.com (blocked, abstracts only).

Note on files: every slow rule here (Faber, BTC 200-day, dual momentum) turns on a *signal exit*
("hold while close > the MA, exit when it closes back below") and/or a scheduled month-end rebalance.
The engine vocabulary has no signal exit and no scheduling — `close` offers only `stop_loss` and `trailing`.
Replacing the MA-cross exit with an ATR trail would be a different strategy, so no draft file is written
and the exact rules are given in words below.

## 1 · STRATEGY · Faber 10-month (≈200-day) SMA timing — indices & gold
**Rules:** Signal = last day of month. If month-end close > 10-month SMA of month-end closes → hold long next month; else hold cash (flat). Long/cash only, one asset. No stop, no target; exit is the regime flip. SMA length 10 months (~200 trading days; sources also cite a 200-day SMA on daily closes). Symbols: US equities (US500/NAS100), GER40, gold (XAUUSD). Timeframe: monthly decisions, executed on H4 with D1 context. Costs: a few round trips per year.
**Source:** Meb Faber, "A Quantitative Approach to Tactical Asset Allocation", https://www.cambriainvestments.com/wp-content/uploads/2018/01/A-Quantitative-Approach-to-Tactical-Asset-Allocation.pdf (opened).
**Evidence:** 5 asset classes (US equities, foreign equities, 10y Treasuries, commodities, REITs), 1973–2013; the 10-month rule cut max drawdown sharply and roughly matched buy-and-hold return with lower volatility; the 2000–02 and 2008 drawdowns were largely avoided. Gold 10/12-month MA (search snippet; quantifiedstrategies.com — BLOCKED): 1971–2021, $100k→~$10M vs ~$4M buy-and-hold, 200–250 day optimum. Out of sample: favorable 2008+.
**Critique:** The 10-month length was chosen after the fact; many lookbacks "work" on the same data. Zakamulin/Sullivan (items 5) attribute much of the apparent edge to data-mining over the many rules tried. Long months-long holds pay overnight swap (NAS100 −3.5/night; XAUUSD −0.45/night), so it is a beta-with-less-drawdown trade, not a high-Sharpe one.
**Survives costs?** Round-trip spreads are trivial (1–3 trades/yr). The real cost is swap on the ~140 long days/yr: ≈1–2%/yr (indices), ≈3–4%/yr (gold) of drag; the edge is drawdown reduction, not extra return, so it is marginal but not obviously dead.
**Next step:** TradeLab can read a D1 SMA as context, but cannot code the regime exit or the month-end rebalance; if a "flat when below MA" exit is added to the engine, test MA length ∈ {6,10,12} months on US500/NAS100/GER40/XAUUSD.
**File:** none — missing vocabulary: signal exit on MA cross + scheduled (month-end) rebalance.

## 2 · STRATEGY · Bitcoin 200-day SMA trend (long/cash)
**Rules:** If BTCUSD daily close > 200-day SMA → hold long; if daily close < 200-day SMA → exit to cash. No stop, no target. Signal daily. Execute on H4, D1 context. Long/cash only.
**Source:** boringedge, "Bitcoin 200 Day Moving Average Strategy Backtest", https://boringedge.com/bitcoin-200-day-moving-average-strategy-backtest/ (opened); comparable write-ups elsewhere.
**Evidence:** BTCUSD 2018–2026, 3,140 days, 31 trades, 23% win rate, average win/loss 17.6×, CAGR 26.1% vs 24.8% buy-and-hold, max drawdown −64% vs −77%, fees 0.1%/trade. (Single ~7-year, one-cycle sample.)
**Critique:** Only one bull/bear cycle; 31 trades is small; 200 days is famous (data-mined); start-date sensitive; no independent out-of-sample or live track record. Long/cash means it holds beta most of the time.
**Survives costs?** 31 round trips/7yr → spread negligible. But BTCUSD long pays ≈−30/night swap; holding long most days is ≈10%/yr drag, which likely swamps the ~1.3%/yr CAGR edge over buy-and-hold. Cost-fragile; the cash periods (no swap) are where it could win, but it is long most days.
**Next step:** Same gap as item 1 (signal exit). BTC is the one crypto name in costs.md where the 200-day rule has published numbers; verify with an engine that supports the regime exit.
**File:** none — missing vocabulary: signal exit on MA cross.

## 3 · RULE · Dual momentum — absolute gate (usable) vs relative rotation (not codable)
**Rules:** Absolute momentum: be long an asset only while its 12-month (≈252-day) return > 0, else cash. Relative momentum (GEM): rank a small universe (US equities / international equities / bonds, or indices) by 12-month return each month and hold the leader. Monthly rebalance.
**Source:** Gary Antonacci, extended duality/momentum backtest, https://medium.com/@garyantonacci_30463/extended-backtest-of-global-equities-momentum-dual-momentum-eb12902612e0 ; independent decomposition: quanterlab, "Antonacci's dual momentum taken apart…", https://quanterlab.com/research/antonacci-s-dual-momentum-taken-apart-gate-relative-leg-and-blends-across-four-l (opened); code: https://github.com/alexjansenhome/GEM (opened).
**Evidence:** GEM 1970–2013 (Antonacci) ≈16–17% CAGR with lower drawdown than equities. Independent 2008–2026 decomposition (quanterlab): the absolute (time-series) gate did the work; the international relative leg *cost* 1.4–3.2 pts/yr at every lookback tested; neither blend beat a monthly 60/40 at the published ~12-month lookback. Net of costs the relative rotation added no return.
**Critique:** Relative ranking needs survivorship-free multi-asset history and is sensitive to the asset menu; performance is dominated by equity beta and by being out of equities in crashes (the absolute gate). Short sample in the independent test.
**Survives costs?** The absolute gate is cheap (a handful of switches/yr) and nearly expressible as a filter (`roc > 0` on D1). The cross-sectional rotation is not expressible and, per quanterlab, pays points of cost for no delivered benefit — skip it.
**Next step:** TradeLab can add the absolute gate as a long-entry filter (`roc.length ≈ 252, tf D1 > 0`) on any slow trend draft; do not attempt the rotation.
**File:** none — relative cross-sectional ranking + monthly rebalance not in the vocabulary.

## 4 · NOT-TO-TRADE · Gold trend-following is (mostly) long beta
**Rules/claim (source):** Long/short gold trend-following rules do not add much over simply being long gold; trend P&L on gold is largely long beta.
**Source:** Krüger, "Gold trend following is long beta", https://kruegeralgorithms.com/en/research/gold-trend-following-is-long-beta (opened).
**Evidence:** Gold 2005-09 → 2026, 5,465 days, 5 trend rules × 4 market regimes; almost all rule profit is long beta; no rule beat buy-and-hold in rising-gold regimes; cost model net 2bps per position change.
**Critique:** Single instrument, author's own rule set; still, the direction of the finding is clear and matches the "gold is a trending long" prior.
**Survives costs?** Not applicable — it is evidence *against* treating gold trend as an independent edge. If trading it, treat as long-only leveraged beta, not alpha.
**Next step:** Do not spend test budget on short gold trend; if anything, test long-only gold as a diversifier, not as a signal.
**File:** none (NOT-TO-TRADE).

## 5 · NOT-TO-TRADE · MA-timing/TS-momentum outperformance is largely data-mining bias
**Rules/claim (source):** Once you account for the many MA/TS-momentum rules that can be tried and for realistic costs, timing performance is close to buy-and-hold.
**Source:** Valeriy Zakamulin, "The real-life performance of market timing with moving average and time-series momentum rules" (SSRN — abstract via search; site BLOCKED); Sullivan, Timmermann & White, data-snooping, https://kevinsheppard.com/files/teaching/Timmermann_white_sullivan.pdf (opened).
**Evidence:** White's Reality Check / data-snooping framework shows apparent superiority of MA rules falls within the bounds of the many rules tested; Zakamulin reports that with realistic costs, out-of-sample MA-timing ≈ buy-and-hold.
**Critique:** Not itself a strategy; it is a caution that applies to items 1–2 (and the 10-month/200-day parameter in particular).
**Survives costs?** This is the cost/overfitting lens: it argues the small timing edges above are largely illusory after costs.
**Next step:** Use this as the null for any MA-timing draft; require out-of-sample and cost-inclusive results before believing them.
**File:** none (evidence/rule).

## Good places for future searches
- quantifiedstrategies.com — gold 10/12-month MA numbers 1971–2021 (BLOCKED; snippet only).
- papers.ssrn.com — Zakamulin full texts on MA timing (BLOCKED; abstracts via search only).
- https://github.com/alexjansenhome/GEM — monthly dual-momentum code (rebalance + ranking details).
