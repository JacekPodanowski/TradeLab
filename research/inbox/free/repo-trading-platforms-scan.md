# repo-trading-platforms-scan
Searched: GitHub API + raw.githubusercontent.com for 9 repos. Result: 9 items. Blocked or empty sites: none.

## 1 · NOT-TO-TRADE · OpenByteInc/QuantDinger
**URL:** https://github.com/OpenByteInc/QuantDinger  
**Licence:** Apache-2.0  
**Validation tools:** None found. Backtesting engine exists (runBacktest in worker) with deduplication and warm-up handling, but no lookahead check, walk-forward, Monte Carlo, or placebo/random-permutation test.  
**Published strategy results after costs on target symbols:** Nothing. Platform is crypto/stocks/forex generic; no published backtest tables on XAUUSD, NAS100, XTIUSD, EURUSD, GBPUSD, USDJPY, or BTCUSD.  
**Verdict:** Framework only. No validation battery, no published evidence on our symbols.

## 2 · NOT-TO-TRADE · Superalgos/Superalgos
**URL:** https://github.com/Superalgos/Superalgos  
**Licence:** Apache-2.0  
**Validation tools:** None found. Backtesting engine documented in schema (Backtesting-Engine node) but no walk-forward, Monte Carlo, lookahead audit, or placebo test in codebase.  
**Published strategy results after costs on target symbols:** Nothing. Community-owned platform; strategies live in user workspaces, not published with costs/period/trade-count in repo.  
**Verdict:** Platform/UI only. No validation battery, no reproducible published results.

## 3 · LEAD · chrisleekr/binance-trading-bot
**URL:** https://github.com/chrisleekr/binance-trading-bot  
**Licence:** Apache-2.0  
**Validation tools:** **Out-of-sample holdout** (HOLDOUT_FRACTION in regime.ts, default not stated in code), **regime breakdown** (bull/neutral/bear via benchmark 50-day MA), **cost model** (rate, slippage, commission, pricetick, size — all configurable per backtest run). **No** walk-forward, Monte Carlo, lookahead audit, or placebo/random-permutation test.  
**Published strategy results after costs on target symbols:** Nothing in repo. Strategies shipped: trailing-trade, momentum, rebalance — all crypto (Binance). No XAUUSD/NAS100/XTIUSD/EURUSD/GBPUSD/USDJPY results with costs.  
**Critique:** Best engineering of the set: real cost model charged both sides, next-bar fill implied, regime attribution, alpha vs hold/DCA benchmarks, deduped runs. But crypto-only, no OOS folding, no multiple-testing correction.  
**Survives costs?** Cost model is realistic (rate+slippage+commission per trade), so any strategy tested here already accounts for friction.  
**Next step:** If TradeLab wants a reference cost-model implementation, read `packages/strategy/backtest/src/metrics.ts` and `regime.ts`. No strategy to test on our symbols.

## 4 · NOT-TO-TRADE · diogomatoschaves/MyCryptoBot
**URL:** https://github.com/diogomatoschaves/MyCryptoBot  
**Licence:** Not in repo root (see DISCLAIMER.md); MIT in stratestic dependency.  
**Validation tools:** None in this repo. Delegates backtesting to external package **stratestic** (separate repo). No walk-forward, Monte Carlo, placebo, or lookahead check here.  
**Published strategy results after costs on target symbols:** Nothing. Crypto futures (Binance) only.  
**Verdict:** Platform only. Backtesting is outsourced; nothing to evaluate here.

## 5 · NOT-TO-TRADE · TheFourGreatErrors/alpha-rptr
**URL:** https://github.com/TheFourGreatErrors/alpha-rptr  
**Licence:** MIT  
**Validation tools:** None. Backtest class computes Sharpe (via `sharpe_ratio`), win rate, profit factor, max drawdown, but **no** walk-forward, Monte Carlo, lookahead audit, or placebo. Commission flag exists (`need_commission`) but not clear if charged both sides by default.  
**Published strategy results after costs on target symbols:** Nothing. Reference strategies mentioned but no published tables with period/trades/costs on XAUUSD, NAS100, XTIUSD, EURUSD, GBPUSD, USDJPY, BTCUSD.  
**Verdict:** Framework only. No validation battery, no published evidence.

## 6 · NOT-TO-TRADE · ZENALC/algobot
**URL:** https://github.com/ZENALC/algobot  
**Licence:** GPL-3.0  
**Validation tools:** **Brute-force optimizer** (grid search over parameter combos), commission tracking, drawdown kill-switch. **No** walk-forward, Monte Carlo, lookahead audit, or placebo.  
**Published strategy results after costs on target symbols:** Nothing. Crypto-only (Binance/Bybit/etc.), no published results on our symbols with costs.  
**Verdict:** Platform with optimizer but no validation battery. GPL-3.0 may restrict reuse.

## 7 · NOT-TO-TRADE · idanya/algo-trader
**URL:** https://github.com/idanya/algo-trader  
**Licence:** MIT  
**Validation tools:** None. Pipeline-based backtester with MongoDB source, strategies (ConnorsRSI2, HistoryBucketCompare, HistoryCosineSimilarity) but no walk-forward, Monte Carlo, placebo, or lookahead check.  
**Published strategy results after costs on target symbols:** Nothing. Examples use S&P 500 daily data; no XAUUSD/NAS100/XTIUSD/EURUSD/GBPUSD/USDJPY/BTCUSD results with costs.  
**Verdict:** Framework only. Daily bars, equity-focused, no validation battery.

## 8 · NOT-TO-TRADE · 51bitquant/howtrader
**URL:** https://github.com/51bitquant/howtrader  
**Licence:** MIT  
**Validation tools:** **Genetic optimization** (DEAP), daily result tracking, cost params (rate, slippage, size, pricetick, capital). **No** walk-forward, Monte Carlo, lookahead audit, or placebo. **Red flag:** ships `martingle_future_strategy*.py` and `martingle_spot_strategy*.py` (grid/martingale) — violates researcher.md exclusion.  
**Published strategy results after costs on target symbols:** Nothing. Crypto/VNPY fork; example strategies (ATR-RSI, Dual Thrust, Bollinger, Turtle) but no published backtest tables with period/trades/costs on our symbols.  
**Verdict:** Framework with martingale/grid strategies (reject). No validation battery.

## 9 · NOT-TO-TRADE · constverum/Quantdom
**URL:** https://github.com/constverum/Quantdom  
**Licence:** Apache-2.0  
**Validation tools:** None. AbstractStrategy base class, Performance stats (net profit, win rate, profit factor, recovery factor, payoff ratio, max drawdown, MAE/MFE, annualised return). **No** walk-forward, Monte Carlo, lookahead audit, or placebo.  
**Published strategy results after costs on target symbols:** Nothing. Example `ThreeBarStrategy` only; no published results on our symbols.  
**Verdict:** Minimal backtesting framework. No validation battery, no published evidence.

## Good places for future searches
- https://github.com/chrisleekr/binance-trading-bot — best cost model & regime attribution in this set; reference for TradeLab's own backtest engine.
- https://github.com/diogomatoschaves/stratestic — external backtesting package used by MyCryptoBot; may have validation tools not in this scan.
- https://github.com/quantrocket-codeload/calspread — from researcher.md: intraday backtest on 1-min bid/ask bars (IB), potentially best live cost model.
- https://github.com/giovannibrusco/nq-intraday-breakout — from researcher.md: publishes PnL delta of each backtest convention separately; read docs/bias-audit.md.