# repo-backtest-audit

Searched: GitHub (Aliipou/backtest-audit). Result: 1 repo, 8 statistical checks. Blocked or empty sites: none.

## 1 · LEAD · Aliipou/backtest-audit — statistical overfitting audit toolkit (MIT licence)
**Rules:** N/A — this is an audit library, not a trading strategy. It provides 8 checks you run *on* a backtest's return series (and optionally the full returns matrix across parameter variants).
**Source:** Aliipou/backtest-audit — https://github.com/Aliipou/backtest-audit (MIT licence, no AI-NOTICE). Read files: README.md, src/backtest_audit/auditor.py, deflated_sharpe.py, monte_carlo.py, pbo.py, walk_forward.py, regime.py, robustness.py, sensitivity.py, economic_significance.py.
**Evidence:** Library code only; no backtest results published. Tests: 124 pytest cases covering all modules. Unit tests verify each check against known edge cases (zero-std series, n_trials=1, insufficient data). CI runs on every push.
**Critique:** Assumes you already have a clean return series (daily/per-period) and know n_trials. Does not audit the *backtest engine itself* for lookahead bias, fill conventions, gap handling, session filtering, or cost modelling — it audits the *output* of a backtest. You must feed it correct returns; garbage in → garbage out.
**Survives costs?** N/A — this is a diagnostic tool. It includes an economic significance check that computes break-even cost in bps, and a robustness scenario that subtracts round-trip costs.
**Next step:** TradeLab should integrate these 8 checks into its backtest pipeline. At minimum: run DSR, Monte Carlo, Walk-Forward, and Economic Significance on every strategy's equity curve. Track n_trials honestly. Store the full returns matrix to enable PBO later.

---

## Checks in Aliipou/backtest-audit (one line each: name, what it detects, function, needs)

| Check | Detects | Core function | Needs trade list or bar data? |
|-------|---------|---------------|-------------------------------|
| **Deflated Sharpe Ratio (DSR)** | Multiple-testing inflation, non-normal returns, serial correlation | `deflated_sharpe_ratio(returns, n_trials, skewness, kurtosis)` | Return series only (per-period P&L). Needs honest `n_trials`. |
| **Monte Carlo Permutation Test** | Whether timing skill exists vs. same returns in random order | `monte_carlo_permutation_test(returns, n_permutations)` | Return series only. Shuffles the series N times. |
| **Probability of Backtest Overfitting (PBO)** | Fraction of CPCV splits where IS winner ≠ OOS winner | `probability_of_backtest_overfitting(returns_matrix, n_splits)` | **Returns matrix** (rows=time, cols=all strategy variants). |
| **Walk-Forward OOS Validation** | OOS hit rate, IS/OOS Sharpe correlation, mean OOS Sharpe | `walk_forward_validation(returns, n_splits, periods_per_year)` | Return series only. Splits into sequential IS/OOS windows. |
| **Regime-Conditional Audit** | Edge consistency across LOW_VOL/NORMAL/HIGH_VOL (+ trend) regimes | `regime_audit(returns, periods_per_year, n_permutations, n_trials)` | Return series only. Uses EWMA vol to classify each bar. |
| **Robustness Stress Testing** | SR survival under 7 stress scenarios (subsample, noise, tails, DD, regime shift, costs, zero-edge) | `RobustnessTester(returns).run_all()` | Return series only. Applies transformations to the series. |
| **Economic Significance** | Cohen's d, MDE Sharpe, break-even cost (bps), R², annualised return | `economic_significance(returns, periods_per_year)` | Return series only. Computes effect size vs. zero. |
| **Parameter Sensitivity** | Stability of Sharpe around the optimum (sensitivity ratio, stable region size) | `parameter_sensitivity(results_dict, param_grid)` | **Grid results** (dict of param_combo → Sharpe), not bar data. |

---

## Which checks a bar-based M1 CFD backtester most often misses

1. **DSR (multiple-testing correction)** — Almost no M1 backtester tracks or reports `n_trials`. Grid searches over 50–500 combos are routine; the best one is reported with raw Sharpe, no correction.
2. **PBO / CPCV** — Requires storing the full returns matrix for *every* parameter combo. Most backtesters only keep the best equity curve, discarding the rest.
3. **Walk-Forward with purging/embargo** — The library uses fixed non-overlapping windows but no embargo gap. Most M1 backtesters use expanding windows (IS grows, OOS shrinks) which inflates later IS Sharpe. Neither purges the gap between IS and OOS.
4. **Regime consistency** — Rarely tested. A strategy that works in low-vol London session but fails in high-vol NFP minutes will still show a decent aggregate Sharpe on M1 bars.
5. **Robustness stress tests** — Never run. The 7 scenarios (especially tail amplification, drawdown extension, transaction-cost friction, zero-edge shuffle) are trivial to apply to M1 returns but absent from every common framework (vectorbt, backtrader, zipline, NautilusTrader backtest).
6. **Economic significance (break-even cost in bps)** — M1 CFD strategies live or die by spread+commission+slippage+swap. Few backtests report "max round-trip cost before edge vanishes." This library computes it directly.
7. **Parameter sensitivity** — Grid searches are common but the *stability* of the optimum (sensitivity ratio, stable region size) is almost never quantified. A narrow peak = overfit.
8. **Monte Carlo permutation** — Simple to run, rarely done. Would catch strategies whose edge is purely in return magnitude (e.g., a few large winners) not timing.

**Bottom line:** The library audits the *statistical output*, not the *simulation engine*. For M1 CFD, the engine bugs (fill-on-close, session filtering, gap handling, swap, same-bar SL/TP) inflate the return series *before* it reaches these checks. Fix the engine first (see `researcher.md` Simulation-convention audit), then run these 8 checks on the cleaned returns.

---

## Good places for future searches
- https://github.com/Aliipou/backtest-audit — MIT-licensed, production-ready statistical audit toolkit; 124 tests, FastAPI optional, clean modular design.
- https://github.com/eslazarev/purged-cross-validation — CPCV with embargo gaps; lifts the PBO check to proper purged CV.
- https://github.com/quantskills/skill-backtest-overfit — DSR, PBO via CSCV, deflated Sharpe; complementary implementation.
- https://github.com/Aliipou/backtest-audit/blob/main/examples/audit_demo.py — End-to-end demo using yfinance SPY data; shows how to wire all checks together.