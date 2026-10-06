# repo-quantinveststrats-trend
Searched: GitHub REST API + raw source (no web search needed). Result: 5 items. Blocked or empty sites: none — `api.github.com` and `raw.githubusercontent.com` both answered plain fetch. Note: `C:/.../knowledge/failed.md` is a Windows path absent on this machine, so it could not be read; deduped against `known.md` + the failed list inline in `researcher.md` instead.

## 1 · STRATEGY · EWM vol-targeted trend (European LS(250,20), vol span 33)
**Rules:** daily closes. Per-period EWM vol σ_t of log returns, span 33, second moment about zero, ZERO seed (point-in-time). Vol-target weight = `vol_target / (sqrt(vol_af) × σ_t)`, defaults 15% annual / AF 252. Signal = EWM of vol-normalised returns at span `tf`, ZERO seed, unit-variance scaled (×sqrt((1+λ)/(1−λ)), λ=1−2/(span+1)). Position = signal × vol-target weight, applied lagged one period (no same-bar fill). Reference grids sweep tf spans 7–520 days; headline config LS(250,20) = long 250 / short 20 with vol span 33.
**Source:** Artur Sepp, QuantInvestStrats (MIT) + TrendFollowingSystems (GPL-3.0, see licence note §6): `examples/portfolios/strats/qis_delta1.py` (`simulate_trend_strats`, read in full), `examples/portfolios/vol_target_and_trend.py`, `src/trendfollowing/systems/european.py`, `docs/tsmom_system.md`, `docs/ewma_filters.md`, `docs/case_study_futures_evidence.md`.
**Evidence:** 84 liquid futures, 7 asset classes, daily Jul 1959–10 Jul 2026 (continuous USD excess returns); grids 1 Jan 1997–10 Jul 2026, 8×8 span grids. SG comparison 31 Dec 1999–10 Jul 2026, net of volume costs + 2/20 fees: Sharpe 0.47 (European) / 0.50 (American) / 0.55 (TSMOM) vs 0.47 SG Trend; Ledoit–Wolf p = 0.96/0.82/0.62. European realised costs 1.7%/yr. Vol-norm turnover 300–400%/yr (European/TSMOM), 125–200% (American); notional ~2000%. Costs = one-way volume schedule per Hurst–Ooi–Pedersen 2017 Ex. B1, NO market impact. Attribution in-sample by design.
**Critique:** grid maximum overstates OOS (paper cites Sullivan–Timmermann–White itself); no multiple-testing correction; Sharpe is arithmetic on excess returns, gross of fees except SG panel; daily futures ≠ our M1 CFD book; no spread/commission/swap as CFDs pay them.
**Survives costs?** Unknown on our book. 1.7%/yr on futures says nothing about M1 CFD spreads + swaps; turnover 300–400%/yr at intraday spreads is the first gate to test.
**Next step:** replicate LS(250,20)/vol-33 on daily closes of XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD with lag-1 fills, vol-norm turnover accounting, and our CFD cost stack; report gross AND net Sharpe.

## 2 · STRATEGY · TSMOM L=M=10 (near-duplicate of known `tsmom_12m` — new evidence only)
**Rules:** Moskowitz–Ooi–Pedersen time-series momentum: sign of past-L-period return, vol-scaled, holding M periods; paper's best grid point L=M=10 with 33-day EWMA vol. `src/trendfollowing/systems/tsmom.py`, `backtest_tsmom_grid` defaults [3,6,9,13,16,20,23,27].
**Source:** same as §1, plus `docs/case_study_futures_evidence.md` §TSMOM + `papers/tf_systems/replication/grid_search_systems.py`.
**Evidence:** same 84-futures study: net Sharpe 0.55 vs 0.47 index (p=0.62, fail-to-reject ≠ equivalence); closed-form predicts TSMOM realised Sharpe at corr 0.89 / slope 0.73 (≈ Gaussian-sign benchmark 0.80). Realised European medians 0.48→0.39 across spans, 4–14% below prediction, worst gap at short spans.
**Critique:** `known.md` already tests `tsmom_12m` — test this ONLY as confirmation/falsification with their gates (turnover, bear Sharpe, LW test), not as a new strategy. In-sample attribution; OOS value of estimated inputs untested (paper says so).
**Survives costs?** Same as §1: futures costs do not transfer; short-span gap (realised 4–14% below prediction, largest at short spans) is exactly where our costs bite hardest.
**Next step:** run L=M=10 beside `tsmom_12m` on identical data/costs; keep only if it beats the incumbent net of costs with LW p < 0.05 either way.

## 3 · RULE · Vol-target sizing + turnover/cost gates
**Rules:** size = `target / (sqrt(AF) × σ_EWM33)`; report vol-normalised turnover (expect 300–400%/yr continuous, 125–200% discrete/American-style) and realised cost/yr (futures benchmark 1.7%/yr). EWM conventions to lift: ZERO seed, DEFLATED_FFILL across gaps for second moments (keeps PSD), warmup mask (~first 250 days / 21 obs), weights applied lagged one bar.
**Source:** `qis_delta1.py:simulate_vol_target_strats*` (defaults vol_span 21, target 15%, AF 252; report uses vol_span 33, AF 260, spans 7–520), `src/qis/models/linear/ewm.py` header (recursion `s_t=(1−λ)x_t+λs_{t−1}`, λ from span), `docs/turnover_and_net_sharpe.md`, `docs/volatility_normalisation.md`.
**Evidence:** BTC-USD 31Dec2015–21Jun2023 (target 50%, AF 360) and SPY 31Dec2019–15Aug2024 (target 15%, AF 260) report demos in `vol_target_and_trend.py` — NO Sharpe/trade counts quoted in code; Yahoo-sourced (free data, not tradeable per `known.md` rules — hypothesis only).
**Critique:** demos, not results; vol-targeting mechanically sells into vol spikes (buys back after) — convexity, not alpha.
**Survives costs?** As a sizer it reduces crash exposure but adds turnover; net effect on our spreads unknown.
**Next step:** adopt the sizing formula + turnover/cost reporting as standard harness for every trend test; reject any variant whose vol-norm turnover exceeds 400%/yr before cost modelling.

## 4 · FORMATION · Trend-crash test: bear Sharpe in worst 16% of 60/40 quarters
**Rules:** classify quarters by 60/40 benchmark returns (quantiles 0/0.16/0.84/1.0, `regime_classifier`, freq QE); compute trend Sharpe inside the worst-16% bucket ("bear Sharpe", reported for every grid cell alongside total Sharpe and realised costs). This is the directly testable version of our untested rule "trend following crashes after a fall plus a volatility spike".
**Source:** `docs/case_study_futures_evidence.md` (study design + "what it does/does not show"), `src/trendfollowing/backtests.py` (`backtest_span_grid`, `regime_classifier`, `PERF_PARAMS` arithmetic Sharpe), `docs/regime_conditional_performance.md` (qis side).
**Evidence:** paper reports bear Sharpe per grid cell (figures only — cell values not quoted in text I read: unknown); headline: LS(250,20) "reasonable long-term performance at moderate turnover"; median autocorr channel falls 0.55 (5d) → 0.33 (2y), drift adds ≤0.08 growing with span; lag-1 autocorr of vol-norm returns decayed ~0.04 (1990s) → ~0.01 (post-2010).
**Critique:** bear bucket is defined on 60/40 quarters, not on our symbols' own fall+vol-spike events; in-sample; no per-cell numbers captured (figures untranscribed).
**Survives costs?** This is a measurement rule, not a trade — cost-free to adopt; it will likely HURT long-span trend proposals on our data, which is the point.
**Next step:** for any 1–12m trend candidate, require bear-bucket Sharpe reported beside full-sample; kill candidates that earn everything outside the worst-16% bucket.

## 5 · NOT-TO-TRADE (hurdle) · Autocorrelation pre-test: no autocorr, no trend trade
**Rules:** before backtesting any trend span on a symbol, estimate sample autocorrelation (to 780 lags on vol-norm returns, ≥6y history, skip first 250 days) + drift; predict Sharpe from the European closed form (`trendfollowing.compute_annualised_sharpe`); backtest only if predicted Sharpe clears costs. Median realised runs 0.48→0.39 across spans.
**Source:** `docs/case_study_futures_evidence.md` (attribution: pooled corr 0.99/slope 0.96 European; 0.89/0.73 TSMOM; 0.92/0.61 American >1m), `src/trendfollowing/analytics/{sharpe,expected_return,autocorrelation}.py`, `docs/predict_sharpe_from_acf.md`, `papers/tf_systems` frozen grid cache.
**Evidence:** on 84 futures the closed form ranks realised Sharpe almost perfectly IN-SAMPLE; out-of-sample value of estimated inputs explicitly untested; inputs drift over decades (0.04→0.01 lag-1), paper recommends rolling windows + debiased drift.
**Critique:** in-sample ranking ≠ forecast; M1 microstructure autocorr (bid-ask bounce, stale quotes) is not daily futures autocorr — resample to daily+ before estimating.
**Survives costs?** Saves costs by preventing doomed backtests; not a trade itself.
**Next step:** build the hurdle on daily bars per symbol; publish the predicted-vs-realised scatter for our book; do not promote any trend variant whose prediction already sits inside costs.

## 6 · Licence, verdict, engineering loot
- QuantInvestStrats: **MIT** (API-verified, 641★) — rules/formulas quotable, code reusable with attribution. TrendFollowingSystems: **GPL-3.0** (31★, copyleft) — methodology described in own words above; do NOT paste its code into our stack without a licence decision.
- Verdict: best-run methodology repo seen for trend/vol-target (closed-form Sharpe from ACF+drift, LW Sharpe-difference test, turnover/net-Sharpe accounting, frozen replication caches). Zero intraday content, zero gold/oil/FX/BTC-specific numbers (committed futures CSVs are ES1/GC1/TY1 — index/gold/bonds samples, no per-instrument Sharpe captured this pass), Yahoo demos elsewhere. Take the method + gates, not a trade.
- Lift regardless of strategy outcome: EWM engine conventions (ZERO seed, DEFLATED_FFILL, unit-vol scaling, warmup), arithmetic-Sharpe convention note (their Sharpe ≠ ours unless conventions match), turnover conventions (`docs/turnover_conventions.md` + `turnover_and_net_sharpe.md`), Ledoit–Wolf test (`analytics/sharpe_test.py`), regime-conditional reporting, frozen-cache replication pattern.

## Good places for future searches
- https://github.com/ArturSepp/TrendFollowingSystems — GPL-3.0; unread this pass: `docs/american_system.md`, `docs/futures_universe_and_costs.md`, `docs/turnover_and_net_sharpe.md`, `docs/aggregated_skewness.md`, `src/trendfollowing/systems/{american,tsmom}.py`, committed ES1/GC1/TY1 CSVs.
- https://github.com/ArturSepp/QuantInvestStrats/blob/main/docs/convexity_premium.md — 73KB vol-targeting convexity-premium doc, unread (budget); likely the crash/convexity evidence for rule 4.
- https://github.com/ArturSepp/QuantInvestStrats/blob/main/examples/factsheets/momentum_indices.py — CTA/momentum-index factsheets, unread (budget); possible published index-level Sharpe/periods.
- https://arxiv.org/abs/2607.19497 — Sepp & Lucic (2026) working paper behind the futures evidence; for per-asset-class (gold/oil/FX/indices) numbers without burning GitHub budget.
