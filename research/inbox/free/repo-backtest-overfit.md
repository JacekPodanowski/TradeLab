# repo-backtest-overfit
Searched: GitHub repo quantskills/skill-backtest-overfit (REST API + raw files). Result: 1 repo, 8 source files read. Blocked or empty sites: none.

## 1 · RULE | quantskills/skill-backtest-overfit — statistical gate for backtest overfitting
**Rules:** This is not a trading strategy but a **validation gate** to apply after any backtest. Inputs required:
- `selected_returns`: 1D array of per-period returns for the chosen strategy (NOT annualised)
- `n_trials`: honest count of ALL configurations tried (every grid point, factor variant, parameter combination)
- `trials_matrix` (optional but required for PBO): T×N matrix of per-period returns for every tried config
- `periods_per_year`: 252 for daily, 12 for monthly, etc.

Four tests are computed; **any FAIL means the backtest is likely overfit**:
1. **Deflated Sharpe Ratio (DSR)** ≥ 0.95 → PASS. Uses per-trial Sharpe variance when `trials_matrix` provided; otherwise falls back to single-estimate variance (lenient, warns).
2. **PBO (CSCV)** ≤ 0.50 → PASS. Needs `trials_matrix` with N≥2. Splits T rows into S=16 contiguous blocks; evaluates all C(S, S/2) IS/OOS splits; PBO = fraction where IS-best ranks ≤ OOS median.
3. **Haircut Sharpe** (Bonferroni/Holm/BHY) → adjusted Sharpe annualised ≥ 0.5 → PASS. Maps observed Sharpe to t-stat, adjusts p-value for multiplicity, maps back.
4. **MinTRL** ≤ actual sample length → PASS. Minimum observations needed for observed Sharpe to beat 0 at 95% confidence.

**Source:** quantskills/skill-backtest-overfit (GitHub), GPL-3.0 licence. Files: `scripts/deflated_sharpe.py`, `scripts/pbo_cscv.py`, `scripts/haircut.py`, `scripts/purged_kfold.py`, `scripts/overfit_report.py`, `references/methodology.md`, `references/anti-patterns.md`.

**Evidence:** Code implements formulas from:
- Bailey & López de Prado (2014) "The Deflated Sharpe Ratio" — DSR/PSR/MinTRL
- Bailey, Borwein, López de Prado & Zhu (2017) "The Probability of Backtest Overfitting" — PBO via CSCV
- Harvey & Liu (2015) "Backtesting" — multiple-testing haircut (Bonferroni/Holm/BHY)
- López de Prado (2018) AFML Ch.7 — purged/embargoed K-Fold

Demo output (synthetic, deterministic):
```
CASE A (200 noise strategies, best selected): Observed Sharpe 1.65 → DSR 0.63 FAIL, PBO 0.34, haircut -61%
CASE B (same config + real 0.0006/day edge): Observed Sharpe 2.58 → DSR 0.98 PASS, PBO 0.06, haircut -22%
```

**Critique:** 
- GPL-3.0 licence means code cannot be copied into proprietary systems; methodology can be reimplemented.
- DSR falls back to single-estimate variance when `trials_matrix` absent — this *understates* cross-trial variance V, making DSR too lenient. The code warns but TradeLab must enforce honest `n_trials` + `trials_matrix`.
- PBO requires N≥10 for meaningful estimate; S=16 gives 12,870 splits (computationally heavy for large T×N).
- Haircut uses normal-approximation t-stat (t = SR·√n); for small n or heavy-tailed returns, p-values may be inaccurate.
- Purged/embargoed CV is for ML label-based pipelines, not directly for strategy backtests — useful if TradeLab builds factor models.
- Demo uses per-period returns ~0.01 scale; TradeLab must ensure inputs are per-bar (M1/M5) not annualised.

**Survives costs?** Not applicable — this is a validation tool. It *enforces* that reported edges survive multiple-testing correction. TradeLab should run this gate on every backtest before accepting a strategy.

**Next step:** Integrate as a mandatory post-backtest gate in TradeLab pipeline:
1. After any strategy backtest, collect per-bar returns for the selected config AND all configs tried.
2. Call `build_report(selected_returns, n_trials=N, trials_matrix=all_returns, periods_per_year=252*1440 for M1?)` — careful: periods_per_year is for *display* annualisation only; DSR/PSR use per-period units.
3. Reject any strategy with `passed: false`. Log DSR, PBO, haircut, MinTRL in the strategy metadata.
4. For intraday M1 data: `periods_per_year = 252 * 390` (or actual bar count per year) for annualised display; per-period Sharpe uses raw M1 returns.
5. Reimplement DSR/PBO/haircut in TradeLab's own codebase (MIT/Apache) to avoid GPL contamination; the formulas are in `methodology.md`.

## Good places for future searches
- https://github.com/quantskills/skill-backtest-overfit: the canonical implementation; read methodology.md for formulas, anti-patterns.md for red flags.
- https://github.com/eslazarev/purged-cross-validation: alternative purged/embargoed CV implementation.
- https://github.com/quantskills/skill-backtest: companion backtest engine (health-checks, not statistical gates).
- https://github.com/ITheClixs/crypto-return-predictability: stationary bootstrap, Clark-West, Holm/BHY FDR — most statistically careful repo seen.
- https://github.com/nieledran/backtesting-engine: NautilusTrader-based, claims microstructure calibration.