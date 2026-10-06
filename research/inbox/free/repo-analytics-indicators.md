# repo-analytics-indicators
Searched: GitHub (7 repos via REST API). Result: 7 items. Blocked or empty sites: none.

## 1 · LEAD · santoshlite/EigenLedger
**Licence:** Apache-2.0  
**Verdict:** Wrapper around QuantStats + PyPortfolioOpt; embeds a patched `empyrical` (Quantopian) for performance metrics. Nothing new for us — we already have TA-Lib-checked indicators and per-trade R.  
**Metrics in embedded empyrical:** annual_return (CAGR), annual_volatility, sharpe_ratio, sortino_ratio, calmar_ratio, omega_ratio, max_drawdown, tail_ratio, alpha_beta, beta, excess_sharpe, information_ratio, stability_of_timeseries, capture_ratio, gpd_risk_estimates (VaR/ES via Generalized Pareto), rolling versions of most.  
**Cost model:** none (library only).  
**Survives costs?** N/A — not a strategy.  
**Next step:** No action; metrics already covered or available via `quantstats`/`empyrical` directly.

## 2 · LEAD · eliasswu/AlphaPurify
**Licence:** MIT  
**Verdict:** Factor research pipeline (Polars + Joblib) — **closest to our gap**. Provides: IC/Rank IC testing (multi-horizon, multi-rebalance), quantile portfolio backtests (long/short/long-short) with realistic weight drift + asymmetric transaction costs (fee/slippage/tax by direction), factor preprocessing (40+ winsorization/neutralization/standardization methods), factor return attribution (Exposures module), cross-sectional snapshot tracing, industry-neutralized analytics, rolling IC aggregation, IC calendar heatmaps, IC autocorrelation.  
**What we lack:** (1) Multi-horizon IC framework with overnight-session filtering, (2) quantile portfolio backtest with weight drift + asymmetric cost schedules, (3) factor preprocessing library (winsorize/neutralize/standardize), (4) factor attribution (Exposures: pure factor returns, correlations), (5) IC calendar heatmaps & Q-Q plots for fat-tail risk.  
**Cost model:** explicit per-rebalance asymmetric (fee_rate, slippage_rate, tax_rate, tax_rate_direction in {buy,sell,both}).  
**Survives costs?** Framework is cost-aware; our engine would need to adopt the same per-rebalance cost application.  
**Next step:** Port the IC/quantile backtest skeleton + factor preprocessing + Exposures attribution to our engine. High value.

## 3 · NOTHING · eryk/squant
**Licence:** none declared (no LICENSE file)  
**Verdict:** Scala/JVM framework for A-shares + FX (Docker image). Uses TA-Lib (Java wrapper) for indicators: SMA, EMA, DMA, KAMA, TRIMA, MACD, BBANDS, RSI, OBV, KDJ, SAR, ADX/ADXR, CCI, MFI, ROC/ROCP, TRIX, WILLR, AD, AROON/AROONOSC, BOP, CMO, ATR. Backtest engine is event-driven with broker abstraction. No published performance metrics, no factor tests, no risk metrics beyond what TA-Lib gives.  
**Cost model:** OrderCost case class (commission, slippage) but unused in examples.  
**Survives costs?** Unknown — no evidence.  
**Next step:** Skip — A-share focused, no factor/IC layer, no metrics we don't have.

## 4 · LEAD · FLOX-Foundation/flox
**Licence:** MIT  
**Verdict:** Polyglot C++ core with Codon/Python/Node bindings. **Indicators (codon/flox/indicators.codon):** SMA, EMA, RMA, DEMA, TEMA, KAMA, RSI, ATR, ADX, MACD, Bollinger, Stochastic, CCI, CHOP, OBV, VWAP, CVD, Slope, Skewness, Kurtosis, Rolling Z-Score, Shannon Entropy, Parkinson Vol, Rogers-Satchell Vol, Rolling Correlation, Autocorrelation, ADF (Augmented Dickey-Fuller). Streaming + batch parity by construction. **Backtest:** event-driven, fee_schedule (per-contract, base, min), funding_schedule, execution_algos (TWAP/VWAP/POV/IS), position_aggregator, portfolio_risk. **Metrics:** not in core; delegated to strategy layer.  
**What we lack:** (1) Parkinson Volatility (high-low range estimator), (2) Rogers-Satchell Volatility (open-high-low-close estimator), (3) Rolling Z-Score, (4) Shannon Entropy, (5) ADF stationarity test, (6) Autocorrelation, (7) CVD (Cumulative Volume Delta).  
**Cost model:** explicit fee_schedule + execution_algos + slippage in fill simulation.  
**Survives costs?** Engine models costs; indicators are cost-agnostic.  
**Next step:** Add Parkinson Vol, Rogers-Satchell Vol, Rolling Z-Score, Shannon Entropy, ADF test, CVD to our indicator set. High engineering value (C++ core, multi-lang bindings).

## 5 · LEAD · cinar/indicator (Go)
**Licence:** AGPL-3.0 (v2+) / MIT (v1) — **AGPL may restrict commercial use**  
**Verdict:** 80+ indicators (trend/momentum/volatility/volume/valuation), backtest framework with HTML reports, Docker image. **Indicators we lack:** KAMA, T3 (Tillson), DPO, MLS, MLR, STC, SMMA, TRIX, TSI, Qstick, Pring's Special K, Fisher Transform, IBS, PVO, TD Sequential, Ultimate Oscillator, RVI, CHOP, Mass Index, KST, McGinley Dynamic, Envelope, Pivot Point, Slow Stochastic, Schaff Trend Cycle, Ulcer Index, Z-Score, KVO, MFM, MFV, NVI, VPT, FV/NPV/PV. **Metrics:** Sharpe Ratio, Sortino Ratio (annualized, periods_per_year=252 default, min_std_dev=1e-9 guard). Backtest reports: equity curve, per-trade outcomes, HTML with charts.  
**Cost model:** none in core; examples use decorator strategies (stop-loss, cost-basis-exit) but no commission/slippage in backtest engine.  
**Survives costs?** Engine does not model costs; decorator strategies only.  
**Next step:** Indicator set is large — port missing ones (KAMA, T3, Fisher, IBS, Ulcer, etc.) if AGPL is acceptable; otherwise reimplement from public formulas. Sharpe/Sortino implementations are clean references.

## 6 · NOTHING · cinar/indicatorts (TypeScript)
**Licence:** MIT  
**Verdict:** Direct TS port of cinar/indicator (subset). Indicators: ~40 (trend/momentum/volatility/volume). Backtest: lightweight (StrategyStats with compute_strategy_stats). No new indicators vs Go version. Metrics: basic (win rate, profit factor, etc. in StrategyStats).  
**Cost model:** none.  
**Survives costs?** No.  
**Next step:** Skip — strict subset of Go version.

## 7 · LEAD · goldspanlabs/optopsy
**Licence:** AGPL-3.0  
**Verdict:** Options-specific backtest engine (38 strategies, per-leg delta targeting, early exits, commissions, slippage, portfolio simulation). **Metrics (optopsy/metrics.py via empyrical-reloaded):** sharpe_ratio, sortino_ratio, max_drawdown, value_at_risk (VaR 95%), conditional_value_at_risk (CVaR 95%), win_rate, profit_factor, calmar_ratio, omega_ratio, tail_ratio, compute_risk_metrics() returning all. **Entry signals (80+ via pandas-ta-classic):** RSI, MACD, Bollinger Bands, EMA, ATR, IV Rank, custom_signal(). **Strategies:** all option structures (verticals, butterflies, condors, iron condors/butterflies, calendars, diagonals, covered/collar).  
**What we lack:** (1) Options strategy backtest framework (we trade CFDs, not options), (2) VaR/CVaR at trade level, (3) Omega ratio, (4) Tail ratio, (5) IV Rank / IV percentile signals, (6) Per-leg delta targeting logic.  
**Cost model:** explicit commissions (per-contract/base/min), slippage (mid/spread/liquidity/per-leg), early exits (stop/target/max-hold).  
**Survives costs?** Yes — cost model is central.  
**Next step:** Not directly applicable (CFD vs options), but **VaR/CVaR, Omega, Tail Ratio** are portable metrics we should add to our per-trade R reports. IV Rank logic adaptable to ATM vol percentile.

## Good places for future searches
- https://github.com/eliasswu/AlphaPurify — factor IC/quantile pipeline with cost-aware rebalancing; port the framework.
- https://github.com/FLOX-Foundation/flox — C++ indicator core (Parkinson Vol, Rogers-Satchell Vol, ADF, Rolling Z-Score, CVD); multi-lang bindings.
- https://github.com/cinar/indicator — 80+ TA indicators (AGPL); reference implementations for missing ones.
- https://github.com/goldspanlabs/optopsy — VaR/CVaR/Omega/Tail Ratio metrics; IV Rank entry signals; cost model patterns.
- https://github.com/quantrocket-codeload/calspread — intraday bid/ask backtest (IB); best live cost model (unverified, from known.md).