# repo-walk-forward-engines
Searched: GitHub API (4 repos, trees + key source files). Result: 4 items. Blocked or empty sites: none.

## 1 · ENGINE · TonyMa1/walk-forward-backtester
**URL:** https://github.com/TonyMa1/walk-forward-backtester  
**Licence:** MIT  
**Verdict:** Lightweight WFO framework; no published OOS results with costs. Use as a reference implementation of rolling/anchored windows and parameter-stability reporting.  

**Method (src/walk_forward_opt/backtesting/wfo.py:1–120):**  
- Rolling windows by default (`step_size = test_size`), but `step_size` configurable → can run anchored (`step_size = train_size + test_size`) or rolling.  
- Default windows: `train_size=252` bars, `test_size=126` bars.  
- Per fold: grid-search `optimize_params()` on train slice → apply best params to test slice via `strategy()`.  
- Metrics: Sharpe on test returns (per-trade, then aggregated), parameter stability = coefficient of variation across folds.  
- No purge/embargo, no multiple-testing correction, no cost model in the engine (strategies must supply their own).  

**Published numbers:** None — repo ships two example strategies (MA crossover, ATR stop-loss) and a synthetic-data demo; no real-market backtest output, trade counts, or cost-inclusive results.

---

## 2 · ENGINE · nieledran/backtesting-engine
**URL:** https://github.com/nieledran/backtesting-engine  
**Licence:** MIT  
**Verdict:** Most rigorous WFV implementation of the four. Purged folds, Optuna optimisation per fold, skeptic-grade report (DSR, win-rate drift, EV gates, consecutive-fold rules). Cost model is real (spread, commission, slippage, swap, next-bar-open fill). Built on NautilusTrader — reusable execution/analytics.  

**Method (src/backtest_engine/optimization/wfv_optimizer.py:1–120, wfv_report.py:1–180):**  
- **Fold generator:** `PurgedFoldGenerator` — configurable `n_folds` (default from settings), `test_size_pct`, `purge_bars`, `embargo_bars`, `anchored` (bool). Defaults in `BacktestSettings`: `wfo_n_folds=5`, `wfo_test_size_pct=0.2`, `wfo_n_trials=200`, `purge_bars=0`, `embargo_bars=0`, `anchored=False` (rolling).  
- **Per fold:** Optuna optimisation on in-sample slice (`n_trials`), quality gates (min trades, score > 0) → evaluate best params on OOS slice with scaled `min_trades`.  
- **Parameter choice:** Median of best params across *robust* folds (OOS score > 0); categorical = mode, numeric = median.  
- **Robustness tests in report:**  
  - Deflated Sharpe Ratio (DSR) per fold via `trial_std` and `n_trials`.  
  - Win-rate degradation IS→OOS (RED/YELLOW flags).  
  - OOS win-rate std > 10% → unstable.  
  - Negative OOS expected-value folds counted.  
  - Low OOS sample-size rejections tracked.  
- **Verdict rules:** PASS if ≥ `pass_min_profitable_folds` (default 3) quality OOS folds, ≥ `pass_min_consecutive_profitable_folds` (2) streak, median degradation > −40%, avg DSR > 0.6. WARNING tier below that.  

**Published numbers:** No strategy-specific results in repo (it's a platform). Example CLI run shows WFV report format with fold-by-fold IS/OOS scores, degradation, DSR, win-rates, drawdowns. Cost model defaults in `execution/cost_model.py` (spread, commission, slippage, swap) — charged both sides, round-trip.

---

## 3 · ENGINE · zachisit/july-backtester
**URL:** https://github.com/zachisit/july-backtester  
**Licence:** MIT  
**Verdict:** Two WFA modes on *completed trade logs* (not bar-by-bar re-optimisation). Single split (bar-count or calendar) + rolling k-fold. Verdict based on fraction of folds passing simple P&L degradation rules. Monte Carlo (iid/block bootstrap) and noise injection also built in. Good for post-hoc WFA on a fixed strategy; not a parameter optimiser.  

**Method (helpers/wfa.py:1–150, helpers/wfa_rolling.py:1–100):**  
- **Single WFA:** `get_split_date()` — intraday uses bar-count split (80/20 default), daily+ uses calendar days. `split_trades()` partitions trade log by `ExitDate`. `evaluate_wfa()` flags "Likely Overfitted" if (1) IS P&L > 0 but OOS P&L < 0, OR (2) OOS annualised return degrades > 75% vs IS. Min OOS trades = 5.  
- **Rolling WFA:** `get_fold_dates()` — k equal calendar-width OOS windows. IS = all trades before OOS window; OOS = trades inside window. Min trades/fold = 5 (configurable). Verdict: "Pass" if ≥ 60% of *scorable* folds pass `evaluate_wfa()`, "Fail" if < 60%, "N/A" if < 2 scorable folds.  
- **No parameter re-optimisation per fold** — evaluates a single fixed strategy's trade log across windows.  
- **Costs:** Slippage, commission, HTB fees, spread modelled in engine (`config.py`, execution at open/close configurable).  

**Published numbers:** None in repo (framework). Example tearsheets show summary tables with WFA Verdict, MC Verdict, Sharpe, Calmar, Win Rate, Trades. CLI flags `--wfa-split` (float), `--wfa-folds` (int) control it.

---

## 4 · ENGINE · warren618/AlphaForge
**URL:** https://github.com/warren618/AlphaForge  
**Licence:** MIT  
**Verdict:** Crypto-perp factor pipeline with walk-forward backtest as final stage. Expanding window (not rolling), factor selection via greedy/LASSO/cluster combo search with FDR correction. Execution model is corrected (next-bar-open, funding, liquidation, daily-frequency Sharpe). No published OOS trade counts or period.  

**Method (src/backtest.py:140–175, src/factor_pipeline/combo_search.py:1–380):**  
- **Walk-forward:** `walk_forward()` — expanding window. `train_pct=0.7` initial, `n_splits=5`. Split i: train = bars[:train_end], test = bars[train_end:test_end]; `train_end` grows by `test_size` each split. Factor fn + strategy fn re-run on each train slice (no parameter optimisation shown — factors are pre-selected).  
- **Factor evaluation:** Rolling Spearman IC (window=252, downsampled), Newey-West HAC t-stats, Benjamini-Hochberg FDR correction (`evaluator.py`).  
- **Combo search:** `greedy_forward` (IC IR ranked, max corr 0.7), `regularized_optimize` (LassoCV/RidgeCV with TimeSeriesSplit), `cluster_select` (hierarchical clustering on |corr|, pick best IC IR per cluster). Auto-flips negative-IC factors.  
- **Costs in backtest:** `fee_rate=0.0006` (one-way), `slippage_bps=2`, `maintenance_margin=0.01`, `leverage=3`, `position_fraction=0.1`, funding rate deducted every 8h, liquidation simulated. Metrics: daily-frequency Sharpe (√252), max DD, Calmar, win-rate on daily returns.  

**Published numbers:** None — `PERFORMANCE.md` is placeholder (88 bytes). Repo is a framework; no completed backtest output committed.

---

## Good places for future searches
- https://github.com/nieledran/backtesting-engine — Best WFV methodology: purged folds, Optuna per fold, DSR, win-rate drift, EV gates, consecutive-fold rules, real cost model, NautilusTrader execution kernel.  
- https://github.com/zachisit/july-backtester — Practical post-hoc WFA on trade logs (single + rolling), Monte Carlo iid/block bootstrap, noise injection, intraday bar-count splits, PDF tearsheets with WFA/MC verdicts.  
- https://github.com/warren618/AlphaForge — Factor evaluation pipeline (rolling IC, Newey-West, FDR), combo search (greedy/lasso/cluster), corrected crypto execution model (funding, liquidation, next-bar-open).  
- https://github.com/TonyMa1/walk-forward-backtester — Minimal reference for rolling/anchored window mechanics and parameter-stability (CV) reporting.