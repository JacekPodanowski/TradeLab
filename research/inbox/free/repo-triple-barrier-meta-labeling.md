# repo-triple-barrier-meta-labeling
Searched: GitHub REST API (4 repos, trees + key source files). Result: 4 items. Blocked or empty sites: none.

---

## 1 · FORMATION · nkonts/barrier-method — multi-barrier labelling as a feature generator
**Rules:**  
- Input: return series (any frequency), window `n` bars ahead, base barrier `b` (e.g. 0.01 = 1%), `n_barriers` multiples, optional centering (subtract expanding mean of forward returns).  
- For each `t`, compute cumulative return over horizons 1…`n`: `R_{t,t+i} = exp(sum(log(1+r)))-1`.  
- Barriers at ±`b`, ±`2b`, … ±`n_barriers·b`.  
- Label = signed index of first barrier hit within the window (`-n_barriers` … `-1`, `0`, `1` … `n_barriers`); `0` = no hit. Double hits resolved by keeping the outermost.  
- Outputs: labels, cumulative-return matrix, time-since-last-crossing per barrier, transition-probability matrix, annualised signal frequency.

**Source:** nkonts/barrier-method (GitHub). URL: https://github.com/nkonts/barrier-method — `src/barrier_method/barrier_method.py`, `barrier_conditions.py`, `notebooks/example.ipynb`, `notebooks/study.ipynb`. Licence: **none stated** (no LICENSE file, no SPDX header). Treat as **no-reuse**; describe method only.

**Evidence:**  
- Notebook `study.ipynb` sweeps `n ∈ [5,10,20,50]`, `b ∈ [0.005,0.01,0.02]` on synthetic normal/uniform returns and SPY daily. Shows label distributions, transition matrices, signal frequency.  
- No real backtest, no trades, no costs, no out-of-sample split, no PnL. Pure labelling tool.

**Critique:**  
- Barriers are **fixed %**, not volatility-scaled → label frequency varies wildly with regime.  
- `center=True` subtracts expanding mean of forward returns → **look-ahead bias** (uses future data to centre past labels).  
- `fillna(0)` on last `n` rows masks the forward-window truncation; those rows should be dropped, not zeroed.  
- No cost model, no position sizing, no meta-labeling.  
- Code is clean and vectorised; the `transition_probabilities` and `time_since_last_crossing` properties are useful features for a downstream model.

**Survives costs?** N/A — no trading logic, no costs applied. The labelling itself is a **feature-engineering primitive**, not a strategy.

**Next step:** Use this repo’s *engine* (vectorised multi-barrier labelling, transition matrix, crossing-time features) but replace fixed barriers with **volatility-scaled** barriers (AFML §3.3) and drop `center=True`. Test on M1 XAUUSD/NAS100 with our cost model.

---

## 2 · STRATEGY · AhmedElkhateeb11/afml-multi-stock-pipeline — full AFML pipeline with triple-barrier, meta-labeling, bet sizing, purged CV
**Rules (from `src/labeling.py`, `src/meta_labeling.py`, `src/bet_sizing.py`, notebooks 02, 10, 11):**  
- **Events:** CUSUM filter on daily close (symmetric, threshold = EWMA daily vol, span=50).  
- **Triple-barrier:**  
  - Vertical barrier: `t1 = event_time + num_days` (default 10).  
  - Profit-take: `close_t0 * (1 + pt_mult * daily_vol_t0)`  
  - Stop-loss: `close_t0 * (1 - sl_mult * daily_vol_t0)`  
  - `pt_sl = [1.0, 1.0]` default (1× vol each side).  
  - Earliest of {pt, sl, t1} is exit; label = sign(return).  
- **Sample weights:** concurrency → average uniqueness → return attribution → time-decay (clfLastW=0.5).  
- **Fractional diff:** FFD `d=0.25` on log price (ADF p≈0.012, corr≈0.92).  
- **Features (15):** momentum (5/10/20/60d), RSI14, vol 20/50d, log dollar vol, vol ratio, Corwin-Schultz spread, Amihud, Roll spread, Shannon entropy, Lempel-Ziv complexity, fracdiff.  
- **Primary model:** RandomForest / XGBoost, trained via **PurgedKFold** (5 folds, embargo=1%). OOS predictions collected per fold.  
- **Meta-labeling:** `meta_label = 1` iff `ret * side > 0` (trade profitable in predicted direction). Meta-features = 15 base + `side` (16 total). Meta-model: shallow RF (n_est=100, max_depth=3, min_samples_leaf=20, class_weight=balanced).  
- **Bet sizing (AFML §10):** `z = (p - 1/K)/sqrt(p(1-p))`, `size = 2Φ(z)-1`, `signal = side * size`. Discretise to step 0.1. Average active signals across overlapping events → daily positions.  
- **Backtest:** event-driven, positions held to barrier exit. Cost model: **not found in source** (`src/backtesting.py` exists but was not read; `requirements.txt` empty). No explicit spread/commission/swap in the code seen.

**Source:** AhmedElkhateeb11/afml-multi-stock-pipeline. URL: https://github.com/AhmedElkhateeb11/afml-multi-stock-pipeline. Licence: **none stated** (no LICENSE file). Treat as no-reuse; describe method only.

**Evidence:**  
- Single asset: NVDA daily 2005–2025. Processed artefacts committed (labels, features, weights, OOS predictions, backtest stats).  
- `data/processed/backtest_stats.csv` and `backtest_results.parquet` exist — **but cost model not verified**.  
- No published summary numbers (Sharpe, PF, trade count) in README or audit report.  
- `afml_audit_report.md` (38 KB) exists — likely contains critique; not read due to budget.

**Critique:**  
- Daily bars only — **not directly usable on our M1 intraday** without resampling/re-engineering.  
- Volatility-scaled barriers (EWMA daily vol) are correct AFML practice.  
- Meta-labeling implementation follows AFML Snippet 3.7 exactly: secondary model learns *whether to take the primary signal*, not direction.  
- PurgedKFold + embargo prevents leakage; CPCV module present.  
- **Cost model status unknown** — `src/backtesting.py` unread; if missing spread/commission/swap, backtest is inflated.  
- No multiple-testing correction on hyperparameter sweep (Optuna/RF grid); `tuning_log.parquet` exists but no deflated Sharpe reported.  
- Licence missing → cannot copy code verbatim.

**Survives costs?** **Unknown** — cost model not confirmed. If costs are omitted, the result is not credible for CFD trading.

**Next step:**  
1. Read `src/backtesting.py` and `notebooks/11_backtesting.ipynb` to extract the exact cost model (spread, commission, slippage, swap per trade).  
2. If costs are realistic, port the **labelling + meta-labeling + bet-sizing engine** to M1 bars: replace daily vol with M1 EWMA vol, CUSUM threshold with M1 vol, vertical barrier with intraday max-hold (e.g. 60–240 min).  
3. Run on XAUUSD/NAS100 M1 with our cost model (spread + commission + slippage + swap).

---

## 3 · STRATEGY · aurelien-gentile/crypto-meta-labeling-pipeline — BTC dollar-bar pipeline with MCPT feature selection, triple-barrier (mlfinlab), meta-labeling, bet sizing
**Rules (from `meta_labeling_pipeline.ipynb`, `Cross_Validation.py`, `Feature_Extraction.py`, `Sample_Weights.py`):**  
- **Data:** BTC hourly OHLCV 2015–2024 (84k bars) from Cryptocompare/Bybit. Dollar bars ($10M threshold) via `mlfinlab.standard_data_structures.get_dollar_bars`.  
- **Features (50+):** TA-Lib indicators (ATR, MOM, RSI, WR, STOCH, CCI, PPO, DX, MACD, ROC, TRIX, CMO, BOP, MINUS_DI, AROONOSC, ULTOSC, HT_SINE), fracdiff (d=0.35) on close & log-ret, rolling autocorr of fracdiff ret, Bollinger bands on fracdiff close, daily vol (EWMA span=100), CUSUM events, z-score events, EMA crossover signal.  
- **Feature soundness:** **Monte-Carlo Permutation Test (MCPT)** via home-grown `midas/ROC/ROC.py` — runs C++ executable (`SINGLE.exe`) on hourly bars, outputs 37 “statistically sound” indicators. Keeps features with `p < 0.1` (13 passed: RSI_20, DT_RSI_2_20, SR_14_14_10, QUADTRND_10, AROON_DN_100, AROON_DF_100, LINDEV_10, PVR_20_5, REACT_10_8, DOBV_20, PVI_100, NVI_100, FTI_BF). Thresholds stored in `significant_thresholds` dict.  
- **Primary signal:** binary `signal = any(LONG or SHORT active)`.  
- **Labelling:** `mlfinlab` triple-barrier (vertical + pt/sl) — exact params not printed in notebook cells seen; uses daily vol for barrier scaling.  
- **Sample weights:** uniqueness (avg concurrency) + return attribution + time decay (clfLastW=0.5) via `mlfinlab.util.multiprocess`.  
- **Feature extraction:** PCA on standardized features (orthoFeats, varThres=0.95).  
- **Primary model:** Bagged DecisionTree + XGBoost, tuned via **PurgedKFold** (from `Cross_Validation.py`, same as AFML Snippet 7.1).  
- **Meta-labeling:** secondary classifier on primary predictions + realised returns; probability calibration (isotonic/beta).  
- **Bet sizing:** `mlfinlab` bet sizing (probability → signal ∈ [-1,1]).  
- **Backtest:** event-driven, fee_rate=0.001 (10 bps/side) in notebook backtest function. **No commission, no slippage, no swap.**

**Source:** aurelien-gentile/crypto-meta-labeling-pipeline. URL: https://github.com/aurelien-gentile/crypto-meta-labeling-pipeline. Licence: **none stated** (no LICENSE file). Treat as no-reuse.

**Evidence:**  
- Notebook runs end-to-end but **no summary metrics printed** in cells captured (Sharpe, PF, trades, DD).  
- Backtest function charges only `fee_rate=0.001` (one-sided? applied on entry+exit unclear).  
- No out-of-sample split shown; appears to run on full 2015–2024.  
- `midas/SINGLE.exe` is a **Windows binary** — not reproducible on Linux; MCPT step cannot be audited.  
- Heavy TA-Lib dependency; many indicators are correlated/redundant before MCPT.

**Critique:**  
- **MCPT feature selection is a strong plus** — rare to see permutation testing on indicators. But the C++ binary is a reproducibility blocker.  
- Dollar bars on hourly data ≈ our M1 dollar bars — **directly transferable** to XAUUSD/NAS100 M1.  
- Meta-labeling + bet sizing flow is correct AFML.  
- **Cost model incomplete**: only 10 bps fee, no spread, no slippage, no swap. On BTC hourly/dollar bars this may be ~realistic; on CFD M1 it is not.  
- No OOS period, no purged CV results printed, no multiple-testing correction.  
- Licence missing → cannot copy code.

**Survives costs?** **Unlikely** — 10 bps fee only. Real CFD round-trip on XAUUSD M1 is 20–40 bps (spread + commission + slippage). Strategy would need to demonstrate edge >2× the tested cost.

**Next step:**  
1. Re-implement MCPT in Python (permutation test on indicator → forward return) to drop the binary dependency.  
2. Port the dollar-bar + triple-barrier + meta-labeling + bet-sizing flow to our M1 data.  
3. Run with our full cost model and purged walk-forward CV (expanding, embargo).

---

## 4 · RULE / NOT-TO-TRADE · ITheClixs/crypto-return-predictability — rigorous purged walk-forward study: **no tradeable edge survives costs**
**Rules (from `src/cryptoforecast/targets.py`, `splits.py`, `config.py`, `backtest/engine.py`, `backtest/strategy.py`, `backtest/costs.py`, paper, `reports/results.md`):**  
- **Data:** Daily OHLCV from Yahoo Finance (adjusted). BTC 2019-01 → 2026-07 (2756 bars), ETH same, SOL 2020-04 → 2026-07 (2291 bars).  
- **Features (12, scale-free):** log-ret 1/5/10/21d, realized vol 10/21d, RSI14 (recentred), MACD histogram/price, SMA7/SMA21 ratio, close/SMA50 dist, mean range 14d, vol z-score 21d. All causal (tested).  
- **Target:** forward log return `h ∈ {1, 7}` days: `y_t = log(C_{t+h}/C_t)`. Last `h` rows NaN.  
- **CV:** **Purged expanding walk-forward** — train ≥504d, test=63d, embargo=5d, purge=`h` bars. 35 folds (BTC/ETH), 28 (SOL). `walk_forward_splits` in `splits.py` guarantees `max(train) + h + embargo < min(test)`.  
- **Models (6):** `random_walk` (0), `historical_mean` (train-window mean), `ar1` (OLS y~r1), `ridge` (α=1), `elastic_net` (α=1e-3, ρ=0.5), `gbm` (XGB depth=3, η=0.03, subsample=0.8, λ=1, early-stop on purged holdout).  
- **Scalers fit inside fold** (pipeline). Booster validation slice also purged.  
- **Trading rule:** unit position `sign(ŷ_t)` every `h` bars (non-overlapping), held `h` days. **Costs: 17 bps/side** (10 fee + 5 slippage + 2 half-spread). Turnover charged on reversals.  
- **Inference:**  
  - Clark-West (nested-model correction) — **primary test**.  
  - Diebold-Mariano (shown for comparison — biased).  
  - Pesaran-Timmermann (sign-timing).  
  - Sharpe annualised at `365/h` (not 365).  
  - Circular block bootstrap CI (500 resamples, block len `n^{1/3}`).  
  - PSR & DSR (deflated for 6-model race per asset-horizon).  
  - Multiple testing: Holm-Bonferroni (FWER), Benjamini-Hochberg (FDR) on 18 ML settings.  
  - Phase sensitivity: all `h` start offsets tested.

**Source:** ITheClixs/crypto-return-predictability. URL: https://github.com/ITheClixs/crypto-return-predictability. Licence: **MIT** — code reusable.

**Evidence (from `reports/results.md`, paper, 154 tests passing):**  
- **0 of 18 ML settings** beat random walk on squared error (DM). **7 significantly worse.**  
- **Clark-West:** 5 reject no-predictability at p<0.05 (vs 0.9 expected by chance). **After BH (FDR 5%): 2 survive** (BTC ridge h=1, BTC elastic_net h=1). **After Holm (FWER 5%): 0 survive.**  
- **Pesaran-Timmermann: 0 of 18** show significant sign-timing skill. Two are significantly *anti*-predictive (ETH ridge/elastic_net h=7).  
- **Net Sharpe (17 bps/side):** Only 2 ML settings have 95% CI excluding zero (ETH gbm h=1: 0.91 [0.00,1.74]; ETH gbm h=7: 0.92 [0.02,1.80]). **Neither survives BH.**  
- **Statistical winners ≠ economic winners** — disjoint sets. Signature of noise.  
- Best deflated Sharpe: **0.87** (historical_mean, BTC h=1, **1 position change** = buy-and-hold).  
- Max DD: -55% to -99% across ML settings (unit leverage on ~70% ann. vol).  
- Schedule sensitivity at h=7: SOL ridge Sharpe ranges -0.83 to +0.57 across 7 offsets.

**Critique:**  
- **Most rigorous public study of its kind** — every leakage vector addressed (purge, embargo, in-fold scaling, booster holdout purge, positional vs calendar purge proof, bootstrap CI, multiple-testing correction, phase sensitivity).  
- **Negative result is the deliverable** — honestly reported with all tests that would have found a positive.  
- Daily bars only — intraday M1 structure not tested. But the *methodology* (purged CV, Clark-West, bootstrap Sharpe, phase sweep) is **directly applicable** to our M1 ORB work.  
- Cost model (17 bps/side) is realistic for crypto spot; our CFD costs are similar or higher.  
- `historical_mean` = always long = buy-and-hold. Any strategy that doesn’t beat this on net Sharpe **has no alpha**.

**Survives costs?** **No.** The only positive net-Sharpe settings are either buy-and-hold in disguise or have bootstrap CIs including zero. **No ML forecaster produces a tradeable edge on daily crypto after costs.**

**Next step:** **Adopt this repo’s evaluation framework wholesale** for our ORB + meta-labeling research:  
- Purged walk-forward CV with embargo (our `splits.py` should mirror `walk_forward_splits`).  
- Clark-West as primary test (not DM).  
- Bootstrap Sharpe CI + PSR/DSR.  
- Phase-sensitivity sweep for any multi-bar horizon.  
- Always include `historical_mean` / buy-and-hold as explicit benchmark row.  
- Report Holm and BH adjusted p-values.

---

## Good places for future searches
- https://github.com/nkonts/barrier-method — clean vectorised multi-barrier labelling engine; adapt to vol-scaled barriers, drop `center=True`.
- https://github.com/AhmedElkhateeb11/afml-multi-stock-pipeline — full AFML pipeline (labelling, meta-labeling, bet sizing, purged CV, CPCV); read `backtesting.py` and `notebooks/11_backtesting.ipynb` for cost model.
- https://github.com/aurelien-gentile/crypto-meta-labeling-pipeline — dollar-bar + MCPT feature selection + mlfinlab triple-barrier + meta-labeling flow; re-implement MCPT in Python.
- https://github.com/ITheClixs/crypto-return-predictability — **gold standard for evaluation discipline**; copy `splits.py`, `targets.py`, `backtest/costs.py`, statistical tests (`evaluate/stats.py`), report renderer. MIT licence allows reuse.
- https://github.com/mchiuminatto/triple_barrier — López de Prado’s original labelling (referenced in known.md); compare barrier-sizing defaults.
- https://github.com/dreyhsu/Meta_Labeling — AFML meta-labeling reference implementation.
- https://github.com/fracdiff/fracdiff — fractional differentiation (used in AhmedElkhateeb11 repo); consider for M1 stationarity.