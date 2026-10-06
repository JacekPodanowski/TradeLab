# repo-triple-barrier-meta-labeling
Searched: GitHub REST API (4 repos: tree + source files + audit/results). Result: 4 items. Blocked or empty sites: none (no 403s; notebook outputs for aurelien not read in full).
Note: all four were already listed as unverified leads in known.md/researcher.md; this pass reads the code.

## 1 · RULE · Volatility-sized triple barrier as an ORB exit/time-stop (Ahmed recipe)
**Rules:** At signal bar t0, set upper = close_t0*(1+pt*σ_t0), lower = close_t0*(1-sl*σ_t0), σ = EWMA-span-50 std of log returns; pt_sl=[1.0,1.0] default; vertical barrier t1 = t0+max_hold (10 daily bars there; for our ORB use session end / N M1 bars). Exit at first touch; label = sign(ret to first barrier). Code: `src/labeling.py:get_daily_vol/add_vertical_barrier/apply_triple_barrier/get_bins`.
**Source:** AhmedElkhateeb11/afml-multi-stock-pipeline, https://github.com/AhmedElkhateeb11/afml-multi-stock-pipeline (licence: none declared; no LICENCE file in tree)
**Evidence:** NVDA daily 2005-2025 (5,114 rows → 195 CUSUM events; labels +1:114/-1:81, no zeros). Tuned RF CV acc 0.628±0.072, XGB 0.646±0.080 vs baseline 0.585. Full-pipeline backtest (5 bps/unit turnover): ann ret 1.89%, vol 6.44%, Sharpe 0.29, PSR 0.91, DSR(N=50) 0.17, maxDD 23.6%, TUW 1004d, PF 1.11, hit 52.5%. Leakage: PurgedKFold + embargo + sample weights; audit flags sequential-bootstrap anomaly and must-not-use full-fit model for OOS.
**Critique:** Daily bars, single illiquid-sample stock (n=195, ~13 samples/feature), tuned margin <1σ over baseline; DSR computed on CV accuracy not returns; costs (5 bps) far below our CFD round trip.
**Survives costs?** Unknown on our costs — the barrier machinery is the payload, not the NVDA numbers. Likely needs wider multiples (1.5-3× vol) to clear spread+commission+slippage.
**Next step:** Test on index_orb/us_open_orb: replace fixed stop/target with ±k×ATR(M1, e.g. 50-bar) and time-stop at session end; sweep k in {1,1.5,2,3}, vertical = {60,120,240 M1 bars}.

## 2 · RULE · Meta-label filter: skip weak ORB signals, size by confidence (Ahmed recipe)
**Rules:** Primary model gives side (-1/+1) via purged-CV OOS predictions only (never full-fit). meta_label = 1 iff ret*side > 0 else 0. Meta features = 15 primary features + side (16 total; do NOT add primary probability). Meta model = shallow RF (n_est 100, max_depth 3, min_leaf 20, balanced) via PurgedKFold OOS; trade only if P(profit)>threshold, size m = 2P-1, signal = side*|m|, divide by avg_active_signals for overlaps. Code: `src/meta_labeling.py` (FEATURE_COLS_15 + side), `src/bet_sizing.py`.
**Source:** same repo/licence as §1.
**Evidence:** Same NVDA setup; meta-stage notebooks exist (10_meta_labeling) but no separate meta-lift numbers quoted in audit; backtest stats as §1 (DSR 0.17 = weak).
**Critique:** If primary is near-random (untuned RF 0.524 vs 0.585 baseline), meta learns noise; 195 samples for two stacked models is fragile.
**Survives costs?** This is the mechanism most likely to help us: skipping trades saves the full round-trip cost each time. Worth testing even if sizing is set to 0/1.
**Next step:** Build meta-label on ORB signals: features = session/volatility/range-position features + side; shallow RF or logistic; gate = trade only top-half P; measure PF/trade-count change net of our real costs.

## 3 · NOT-TO-TRADE · Supervised return-prediction ML does not beat buy-and-hold net of costs (ITheClixs)
**Rules:** n/a (negative result). Study: BTC/ETH/SOL, horizons 1d/7d, expanding WF train 504d/test 63d/embargo 5d, OOS 2020-07-23→2026-07-17; unit positions on non-overlapping schedule; costs 17 bps/side (fee 10 + slip 5 + half-spread 2, charged on turnover); always-long control on same schedule.
**Source:** ITheClixs/crypto-return-predictability, https://github.com/ITheClixs/crypto-return-predictability (licence: LICENCE file present, terms not read; code: `src/cryptoforecast/backtest/{costs,strategy,engine}.py`, `config.py`, `reports/results.md` regenerated 2026-07-28)
**Evidence:** 18 ML settings: 0 beat random walk (Diebold-Mariano p<0.05; 7 worse); Clark-West 5/18 raw p<0.05 vs 0.9 expected → 0 survive Holm, 2 survive BH (ridge/elastic_net BTC-1d, one with negative R²_oos). 0/18 Pesaran-Timmermann timing. Net Sharpes mostly CI-includes-zero (e.g. ridge BTC-1d 0.51 [-0.18,1.23]); best DSR 0.87 is buy-and-hold-like historical_mean. Stats/predictors disjoint = noise signature. Relevant to us: BTCUSD is our symbol.
**Critique:** Daily horizon, linear/GBM models only — not ORB, not meta-labeling; but the validation battery is the point.
**Survives costs?** No — that is the finding. Do not trade daily return-prediction ML on crypto as a signal.
**Next step:** Adopt as GATE, not signal: any ORB variant or ML filter must pass purged+embargo WF + BH correction + phase-sharpes + turnover-cost + buy-and-hold control before we believe it.

## 4 · LEAD · Multi-threshold barrier labels + transition stats as ORB features (nkonts)
**Rules:** Fixed-% (NOT volatility) symmetric barriers at ±k×barrier (k=1..n_barriers, e.g. barrier=0.1, n=lookahead bars); label = first-crossed level, 0 if none; extras: time_since_last_crossing and label transition probabilities as model features. Center option demeans by expanding mean (leak-adjacent — disable). Code: `src/barrier_method/{barrier_method,barrier_conditions}.py`.
**Source:** nkonts/barrier-method, https://github.com/nkonts/barrier-method (licence: none declared; 56 stars; Jupyter-only evidence, no costs, no results files)
**Evidence:** None usable: notebooks only, no bar/trade counts, no costs, no OOS split. Barrier sizing is fixed-% so it is NOT the AFML volatility recipe — do not copy as exits.
**Critique:** Centering with expanding mean + first_valid_index/idxmin tricks are fragile; fixed-% barriers on M1 CFD will over-trigger in high-vol regimes.
**Survives costs?** Unknown/no. Reuse ideas only: multi-level labels and transition-probability features.
**Next step:** Test one idea: label ORB outcomes {-2,-1,0,+1,+2} by ATR-multiple reached first; use transition probs as a filter feature. Keep Ahmed's volatility sizing for actual exits.

## 5 · LEAD · Crypto meta-label pipeline shape: dollar bars + permutation-tested features + calibrated meta-model (aurelien)
**Rules:** Hourly BTC → dollar bars → technical/structural features screened by Monte-Carlo permutation test (midas) → triple-barrier labels via mlfinlab (volatility-sized) → uniqueness weights → PCA → bagged-trees/XGB with PurgedKFold → meta-classifier with probability calibration (isotonic/beta) → mlfinlab bet sizing → backtest. Code: `Cross_Validation.py`, `Sample_Weights.py`, `midas/`, notebook `meta_labeling_pipeline.ipynb`.
**Source:** aurelien-gentile/crypto-meta-labeling-pipeline, https://github.com/aurelien-gentile/crypto-meta-labeling-pipeline (licence: none declared; 0 stars; data BTC hourly; no committed results — notebook regenerates artifacts)
**Evidence:** No numbers committed (no results files in tree; notebook not fully read). Methodology-only.
**Critique:** mlfinlab dependency, TA-Lib install, PCA before trees, BTC-hourly ≠ our M1 CFD; no cost model found.
**Survives costs?** Unknown. Take the two cheap parts: permutation-test feature screening and meta-probability calibration before sizing.
**Next step:** If §2 meta-model is overconfident, add isotonic calibration + permutation-screened features; skip dollar bars/PCA for now.

## Good places for future searches
- https://github.com/ITheClixs/crypto-return-predictability — validation battery to copy (phase_sharpes, BH, turnover costs, buy-and-hold control).
- https://github.com/AhmedElkhateeb11/afml-multi-stock-pipeline — labelling.py + meta_labeling.py + backtesting.py (PSR/DSR) source recipes.
- https://github.com/nkonts/barrier-method — multi-level label/transition-prob feature ideas only.
- https://github.com/mchiuminatto/triple_barrier — named in Tested sources, not read this pass; read next for a second barrier implementation.
- https://github.com/dreyhsu/Meta_Labeling — named in Tested sources, not read this pass; read next for a second meta-label implementation.
