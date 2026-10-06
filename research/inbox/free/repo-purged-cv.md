# repo-purged-cv

Searched: GitHub API (search + tree + raw files) for eslazarev/purged-cross-validation, landtml/purgedcv, martex-dev/purged-cv. Result: 3 items. Blocked or empty sites: none.

---

## 1 · LEAD · eslazarev/purged-cross-validation — the most complete, production-grade implementation

**URL:** https://github.com/eslazarev/purged-cross-validation  
**Licence:** MIT  
**Last commit:** 2026-10-01 (pushed_at)  
**Verdict:** **take** — full CPCV + walk-forward + purge/embargo primitives + backtest paths + PSR/DSR/PBO metrics + diagnostics + optuna integration + 115 tests + live verification on 98 years of market data.

**Key files & functions to take:**
- `src/purgedcv/_purge.py::purge()` — D2 primitive: removes training rows whose label horizon overlaps any test horizon. Uses half-open interval `[prediction_time - purge_horizon, evaluation_time + purge_horizon)`. Merges disjoint test blocks before filtering (local overlap zones only).
- `src/purgedcv/_embargo.py::apply_embargo()` — D3 primitive: three mutually exclusive modes (wall-clock `embargo`, row-count `embargo_observations`, fractional `embargo_fraction`). Asymmetric: only post-test. Anchored on evaluation times, closed intervals.
- `src/purgedcv/_purged_kfold.py::PurgedKFold` — D5.2: contiguous test folds, purge + embargo per fold, sklearn-compatible.
- `src/purgedcv/_walk_forward.py::WalkForwardSplit` — D5.1: expanding or sliding window; test folds tile the END of data; purge applied, embargo no-op (train strictly before test).
- `src/purgedcv/_cpcv.py::CombinatorialPurgedCV` — D5.4: C(N,K) combinations of N contiguous groups; each group appears in C(N-1,K-1) folds. Inherits purge/embargo from base.
- `src/purgedcv/_paths.py::reconstruct_paths()` — D6: greedy assignment of fold predictions to C(N-1,K-1) backtest paths. Pure index gather — no return computation, so overlapping-return double-counting bug is structurally impossible.
- `src/purgedcv/_pbo.py::probability_of_backtest_overfitting()` — D7: PBO via CSCV (n_test_groups = N//2).
- `src/purgedcv/_metrics.py` — D7: `probabilistic_sharpe_ratio`, `deflated_sharpe_ratio`, `effective_n_trials`, `min_track_record_length`, `minimum_backtest_length`.
- `src/purgedcv/optuna_integration.py::TrialSharpeRecorder` — collects per-trial Sharpe variance for DSR.

**How it differs from plain walk-forward:**
- Walk-forward is a single sequence of expanding/sliding folds (D5.1). CPCV enumerates ALL C(N,K) combinations of test groups, yielding multiple overlapping training sets per group. Each group serves as test in C(N-1,K-1) folds → C(N-1,K-1) complete out-of-sample backtest paths via `reconstruct_paths`. This uses data more efficiently: a single walk-forward fold discards ~70% of data as test+gap; CPCV reuses every group as train in most folds.
- Purge uses label horizons (prediction_time + evaluation_time), not fixed bar gaps. Embargo supports wall-clock, row-count, and fractional modes.
- Provides `backtest_paths(estimator, X, y)` that fits on each fold and returns (n_paths, n_samples) prediction matrix directly.

**Tests:** 115 tests (pytest). E2E tests cover: purge, embargo, CPCV, path reconstruction, walk-forward, PBO, DSR, leakage audit, competitor benchmark, synthetic leakage proof, real-data verification (LCL, crypto, energy, earthquake, EPL, ICU mortality, NASA, precipitation). `verify_leakage.py` downloads 20 tickers (1927–2026), runs 70,080 splits, 107B brute-force pair checks — zero leakage.

---

## 2 · LEAD · landtml/purgedcv — CPCV with formal no-leakage proof + independent empirical verification

**URL:** https://github.com/landtml/purgedcv  
**Licence:** MIT  
**Last commit:** 2026-09-25  
**Verdict:** **take** — leaner CPCV-only package with a machine-checked proof and a 98-year empirical certificate. No walk-forward, no PSR/DSR/PBO, no optuna integration. Best if you only need the splitter + path map.

**Key files & functions to take:**
- `src/purgedcv/_splitter.py::CombinatorialPurgedCV` — single-file CPCV implementation (~450 lines). Uses `make_t1(index, horizon)` to build label-end series.
- `src/purgedcv/_splitter.py::make_t1()` — builds event-lifespan Series (t1) for fixed holding period; clips final horizon bars to last available.
- `src/purgedcv/_splitter.py::_train_mask()` — vectorized purge+embargo: test blocks merged into runs; purge envelope = `[block_start, max(end_pos[block])]`; embargo = `ceil(embargo_pct * n_samples)` rows after anchor (`label_end` default, or `test_end`).
- `src/purgedcv/_splitter.py::CPCVPaths` — dataclass holding `is_test`, `paths`, `path_folds`, `index`. `.combine(pred)` / `.to_frame(pred)` gather per-simulation predictions into per-path predictions via pure index indexing.
- `verify_leakage.py` — independent verification script: downloads 20 tickers via yfinance, runs envelope + brute-force checks (107B pair checks) across 70K splits — zero leakage.

**How it differs from plain walk-forward:**
- Only CPCV (no walk-forward, no purged k-fold, no group k-fold). The CPCV geometry is the same as eslazarev: N contiguous groups, C(N,K) folds, C(N-1,K-1) paths.
- **Embargo anchor choice**: two modes — `label_end` (default, conservative: embargo starts after the test labels end) vs `test_end` (matches mlfinlab/PurgedKFold, weaker). eslazarev only uses evaluation_time + embargo (equivalent to label_end).
- **t1 rejection**: if `t1` was built for a denser sample than `X` (timestamps fall between `X.index` entries), raises `ValueError` — prevents silent under-purge from resampling.
- **Min train size guard**: `min_train_size=1` default; folds with zero training rows raise instead of yielding NaN scores.
- **No return/PnL computation** — deliberately separated; `CPCVPaths.combine` is a pure index gather.

**Tests:** 115 tests (pytest). Includes sklearn integration tests (`tests/test_sklearn.py`). `verify_leakage.py` is the standout: two independent oracles (envelope vs brute-force) agree on 107B checks across 98 years of data. PROOF.md gives two theorems: (1) envelope purge ≡ per-observation purge; (2) kept training set is leakage-free.

---

## 3 · LEAD · martex-dev/purged-cv — minimal PurgedKFold only (no CPCV)

**URL:** https://github.com/martex-dev/purged-cv  
**Licence:** MIT  
**Last commit:** 2026-08-28  
**Verdict:** **maybe** — only if you need a tiny, no-pandas-dependency PurgedKFold and nothing else. No CPCV, no walk-forward, no path reconstruction, no metrics.

**Key files & functions to take:**
- `src/purged_cv/_purged.py::PurgedKFold` — single purged k-fold splitter (~200 lines). Requires `label_end_times` (no default); optional `label_start_times` (defaults to index of label_end_times if pandas Series, else positional 0..n-1). `embargo_pct` rounds **up** (`ceil`), not down — conservative divergence from AFML snippet 7.2.
- `src/purged_cv/_purged.py::FoldDetail` — `split_detail()` yields `(train, test, purged, embargoed)` namedtuple; four arrays partition `range(n_samples)` exactly.
- `src/purged_cv/_split.py::_BaseContiguousKFold` — base class matching sklearn's KFold fold sizes exactly (first `n % k` folds get +1 row).

**Boundary semantics (from docs/boundary-semantics.md, argued before code):**
- **Purge**: test span = `[min(start_i), max(end_i)]` over test fold. Training row kept iff `(end_i < test_start) OR (start_i > test_end)` — strict inequalities (touching = purged). Uses elementwise comparison, NOT `searchsorted` on `t1` — works with variable horizons (triple-barrier labels).
- **Embargo**: forward only; anchored at first row **surviving purge on the right** (`start > test_end`), not at last test row. `embargo_pct` rounds up. Purged and embargoed are disjoint by construction.
- **Empty training fold** raises `ValueError` with fold index and parameters.
- **No CPCV, no walk-forward, no combinatorial paths** — deliberately minimal.

**Tests:** 199 tests, 100% line coverage on splitter modules. Two hand-computed 20-row examples pinned every index in every category. Randomised invariant checks across sample counts, fold counts, embargo widths, varying label horizons. Leakage demo: on pure noise data (honest accuracy 0.500), `KFold(shuffle=True)` → 0.935, `KFold(shuffle=False)` → 0.781, `PurgedKFold(embargo_pct=0.01)` → 0.503.

---

## How a walk-forward parameter search would call CPCV (upgrade from 3 plain WF folds)

**Current (plain walk-forward):**
```python
from sklearn.model_selection import TimeSeriesSplit
cv = TimeSeriesSplit(n_splits=3, test_size=..., gap=...)
```

**Upgraded (CPCV via eslazarev/purgedcv):**
```python
from purgedcv import CombinatorialPurgedCV, probabilistic_sharpe_ratio, deflated_sharpe_ratio

# N groups, K test groups per fold → C(N,K) fits → C(N-1,K-1) backtest paths
cv = CombinatorialPurgedCV(
    n_splits=6,           # N groups (e.g., 6 × 2-month blocks = 1 year)
    n_test_groups=2,      # K test groups per fold
    prediction_times=pred,  # per-sample prediction times (pd.Series)
    evaluation_times=evalu, # per-sample evaluation times (pred + label horizon)
    purge_horizon="2D",   # symmetric purge around test window
    embargo="5D",         # post-test embargo
)

# Inside parameter search (e.g., Optuna):
def objective(trial):
    params = {...}
    model = MyStrategy(**params)
    paths = cv.backtest_paths(model, X, y)  # (n_paths, n_samples) predictions
    # Compute per-path returns → metrics
    path_returns = compute_returns(paths, X, y)
    sharpe_per_path = path_returns.mean(axis=1) / path_returns.std(axis=1)
    psr = probabilistic_sharpe_ratio(path_returns.flatten(), benchmark_skill=0.0)
    dsr = deflated_sharpe_ratio(sharpe_per_path, var_sharpe=sharpe_per_path.var(),
                                n_trials=effective_n_trials(...))
    return dsr
```

**Upgraded (CPCV via landtml/purgedcv):**
```python
from purgedcv import CombinatorialPurgedCV, make_t1

t1 = make_t1(X.index, horizon=21)  # 21-bar label
cv = CombinatorialPurgedCV(n_groups=6, n_test_groups=2, embargo_pct=0.01, t1=t1)

# Manual loop for parameter search:
paths = cv.build_paths(X, t1=t1)  # CPCVPaths object
for train_idx, test_idx in cv.split(X, t1=t1):
    model.fit(X.iloc[train_idx], y.iloc[train_idx])
    per_sim_preds[test_idx, sim_idx] = model.predict(X.iloc[test_idx])
path_preds = paths.to_frame(per_sim_preds)  # (n_samples, n_paths)
```

**Key upgrade points:**
1. **Purge uses label horizons**, not fixed gaps. `prediction_times` + `evaluation_times` (eslazarev) or `t1` (landtml) capture per-sample label lifespans.
2. **Embargo** removes serial-correlation leakage after test blocks. Use `embargo_pct=0.01` (1% of sample) or `embargo_observations=10` for bar-based.
3. **CPCV gives C(N-1,K-1) paths** (e.g., N=6, K=2 → 5 paths) vs 1 path from walk-forward. Each observation predicted out-of-sample in every path.
4. **Path reconstruction is pure index gather** — no overlapping-return double-counting.
5. **DSR/PBO** correct for multiple testing across strategy configurations (not CV folds).

---

## Good places for future searches

- https://github.com/eslazarev/purged-cross-validation — full toolkit (CPCV, walk-forward, PSR/DSR/PBO, optuna integration, diagnostics). Best all-in-one.
- https://github.com/landtml/purgedcv — lean CPCV with formal proof + 98-year empirical verification. Best if you only need the splitter + path map and want the strongest correctness evidence.
- https://github.com/ninja-otaku/cpcv-py — alternative CPCV + DSR + HRP (not read; listed in researcher.md unverified leads).
- https://github.com/quantskills/skill-backtest-overfit — DSR, PBO via CSCV, purged/embargo CV, CPCV (not read; listed in researcher.md unverified leads).
- https://github.com/Aliipou/backtest-audit — DSR, PBO via CSCV, purged/embargo CV, CPCV (not read; listed in researcher.md unverified leads).