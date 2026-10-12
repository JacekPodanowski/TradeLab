# gold-regime-filters-d1-published
Searched: GitHub repos (volatility-regime-momentum, xauusd-backtest, momentum-backtest, gold-trend-following), EdgeLab, Oxfordstrat, MQL5 blogs, arXiv. Result: 5 items (2 with draft files). Blocked or empty sites: quantifiedstrategies.com (reCAPTCHA).

## 1 · STRATEGY · Volatility-Regime Momentum (daily regime filter, long-only)
**Rules:** Long-only. Regime read on D1. Enter when (D1 close − D1 close[20]) / D1 ATR(14) > 0.5 AND D1 close > D1 SMA(200) AND D1 ATR(14) > D1 ATR(14)[5] × 0.95 (soft volatility expansion). Exit (first of): time stop 10 trading days, profit target +4 × ATR(14) (at entry), catastrophic stop −5 × ATR(14) (at entry). No trailing/breakeven. Symbols: XAUUSD, US500, NAS100, XTIUSD, USDJPY, EURUSD. Timeframe: daily (we code it on H4 with D1 context).
**Source:** erhungn, "Volatility-Regime Momentum Strategy — Research Report" (V7 Variant B), https://github.com/erhungn/volatility-regime-momentum
**Evidence:** 378 trades, 2020–2026 (XAUUSD 77 trades, 53.2% WR, +$87,610). Sharpe 1.34, Sortino 1.57, PF 1.74, WR 60.3%, MaxDD 15.2%. Walk-forward: train 2020–2022 Sharpe 0.91, test 2023+ Sharpe 1.63 (6/6 stability checks). The soft vol filter (mult 0.95) raised trades 192→302 and Sharpe 0.81→0.95 vs the hard variant. Costs in the Pine: 0.02%/side commission, 2 pt slippage; data = Yahoo adjusted daily closes.
**Critique:** daily closes → no intrabar fills, so entry/exit prices are optimistic; the "100% Monte-Carlo profit probability" is meaningless (permuting an already-profitable trade set always profits); the OOS test beating train is a red flag, not a virtue; the vol variants were picked after seeing results; a single 6-year window dominated by the gold bull; long-only in a bull market.
**Survives costs?** Likely yes: ~10-day holds and few trades mean the ~0.32 round trip is tiny against a 4×ATR (~$40+ on gold) target. The edge may still be the 2020–2026 trend, not the filter.
**Next step:** run on H4+D1 across the six symbols; confirm the soft vol filter beats no-filter after our costs; check per-symbol, especially XAUUSD (lowest WR) and EURUSD (breakeven in source).
**File:** strategies/volatility_regime_momentum/v1.tsf.yaml

## 2 · STRATEGY · XAU/USD Daily Regime Pullback (long-only)
**Rules:** Long-only XAUUSD. Enter when D1 close > D1 SMA(200) AND D1 RSI(14) < 50 AND D1 close ≤ D1 SMA(10) × 1.05 (not extended). Exit when D1 close < D1 SMA(50) OR D1 RSI(14) > 75 OR a 3 × ATR(14) stop is hit. Timeframe: daily (coded on H4 with D1 context).
**Source:** aarontan14, "xauusd-backtest — XAU/USD MacroTrend v8", https://github.com/aarontan14/xauusd-backtest
**Evidence:** 2010–2026, 119 trades, Sharpe 1.27; walk-forward OOS 2019–2026 Sharpe 1.39. Costs 0.30 spread + 0.05 slippage. The full model also requires DXY 60-day change < 0 and TNX 60-day change < 0 (macro, not in our data).
**Critique:** the full edge includes the DXY/TNX legs we drop, so our price-only subset may be weaker; a single un-reviewed retail repo; long-only benefits from the 2010–2026 gold bull; the "close ≤ 10-day MA × 1.05" band is loose and may fire often; walk-forward on one asset only.
**Survives costs?** Yes, plausibly: daily-close regime with multi-day/week holds, so the ~0.32 gold round trip is negligible versus the move sizes, provided fills are near close/next-open.
**Next step:** test on XAUUSD H4+D1; measure whether the RSI<50 + 10-MA band adds over a plain 200-MA regime; note the DXY/TNX legs need a cross-symbol feature we do not have.
**File:** strategies/xauusd_d1_regime_pullback/v1.tsf.yaml

## 3 · RULE · XAUUSD H4 five-filter regime stack (entry not given)
**Rules:** XAUUSD H4. Filters only: (1) D1 EMA(50) > D1 EMA(200) with separation ≥ 0.3 × ATR; (2) ATR(14) between 200 and 2500 points; (3) ADX(14) > 20; (4) session 07:00–18:00 GMT, skip 12:00; (5) D1 SMA(200) rising over 20 bars. Entry trigger: unknown; stop/exit: not stated.
**Source:** MQL5 Blog post 770260 (author unknown), https://www.mql5.com/en/blogs/post/770260
**Evidence:** claims 2018–2026 net $29,147 from $10k, PF 1.72, MaxDD 21.08%, 339 trades, WR 47.2%. The stated Sharpe 29.87 is arithmetically impossible (red flag). No entry rule, no sizing, no out-of-sample split.
**Critique:** internally inconsistent metrics; filter stack presented as if it were a strategy; classic forum curve-fit with no honest cost model.
**Survives costs?** Unknown — the entry is missing, so it cannot be tested as written.
**Next step:** keep only the filter stack as a candidate RULE (D1 EMA regime + D1 200-MA slope); no draft until the entry trigger is published. Do not invent one.
(no File: entry rule absent)

## 4 · NOT-TO-TRADE · Plain 200-day / 12-month regime filters do not lift gold's risk-adjusted return
**Rules:** the tested filters: hold gold only while close > 200-day SMA (hold-or-cash), or hold only after positive 12-month momentum.
**Source:** EdgeLab, "200-day moving average", https://edgelabtrading.com/blog/200-day-moving-average; Benjadeville/momentum-backtest, https://github.com/Benjadeville/momentum-backtest; uroojey/gold-trend-following-backtest, https://github.com/uroojey/gold-trend-following-backtest
**Evidence:** EdgeLab: adding the 200-day filter to gold LOWERED Sharpe 0.67 → 0.58 (MaxDD 46% → 35%); on the S&P it RAISED Sharpe 0.64 → 0.72. Benjadeville: 12-month momentum on GLD Sharpe 0.13. uroojey: a 200-day trend filter did worse, a 100-day one slightly better (0.73 → 0.85) vs buy-hold 0.89.
**Critique:** the 200-day filter mainly cuts drawdown on gold, not return; results are net-of-cost only in EdgeLab's own tests; the "better on stocks" result is the reason it is often misapplied to gold.
**Survives costs?** Not applicable — this is evidence against the standalone filter, and it is why a draft is not warranted.
**Next step:** do not spend a draft on a bare 200-day hold-or-cash gold filter; use a trend filter only as a gate on an active long entry (as in items 1–2), never as the whole edge.

## 5 · NOT-TO-TRADE · ADX as a regime/trend filter
**Rules:** tested: a Donchian-1 breakout with and without an ADX filter (enter only when ADX exceeds a threshold).
**Source:** Oxfordstrat, "ADX", https://oxfordstrat.com/trading-strategies/adx
**Evidence:** 42 futures, 34 years (MATLAB), with several thresholds; ADX added no value; the write-up rates the filter D.
**Critique:** one implementation family; ADX cut points may not be optimal; results are broad futures, not gold specifically.
**Survives costs?** Not applicable — evidence against.
**Next step:** drop ADX>threshold as a regime gate; the D1 trend/vol filters in items 1–2 carry the better published support.

## Good places for future searches
- https://arxiv.org/abs/2511.08571 (Forecast-to-Fill): D1 walk-forward trend-momentum + vol-targeting, OOS Sharpe 2.88 — but 0.52% max DD at 15% vol is implausible; verify before trusting (LEAD).
- https://github.com/erhungn/volatility-regime-momentum/tree/main/notebooks: robustness_test.ipynb and holding_period_test.ipynb hold the parameter sweeps behind item 1.
- https://github.com/aarontan14/xauusd-backtest (README): documents the DXY/TNX macro filters that item 2 cannot reproduce.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `volatility_regime_momentum` (strategy): Imported: `strategies/volatility_regime_momentum/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `xauusd_d1_regime_pullback` (strategy): Imported: `strategies/xauusd_d1_regime_pullback/v1.tsf.yaml`, untested; the Lab tests it by itself
