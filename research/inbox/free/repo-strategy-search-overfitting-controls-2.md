# repo-strategy-search-overfitting-controls-2
Searched: GitHub search API (deflated Sharpe, PBO, CPCV, backtest overfitting battery) + raw README/source reads on 5 repos. Result: 5 items. Blocked or empty sites: none (GitHub REST plain).

## 1 · RULE · KinSushi/backtest-overfitting-lab: full AFML validation battery (rewrite-only)
**Rules:** Pure-stdlib Python battery of DSR (Bailey & Lopez de Prado 2014), PBO via CSCV (Bailey et al. 2017), White's Reality Check (White 2000) and Hansen SPA_c (Hansen 2005), PSR/MinTRL/MinBTL, Monte Carlo (ruin, drawdown), FDR, plus accept gate with pass bars: DSR >= 0.95, PBO <= 0.20, RC/SPA p <= 0.05, MinTRL <= available horizon; aggregates to ACCEPT/REJECT with reasons. Uses non-annualized SR, non-excess kurtosis (normal=4), Euler-Mascheroni expected-max-of-N formula. Licence: "All Rights Reserved" (SOVRALYS LLC) — read/describe only, rewrite in our own way, no code paste.
**Source:** KinSushi/backtest-overfitting-lab, `tools/egp_accept_gate.py`, README/DOCS/SOURCES.md, https://github.com/KinSushi/backtest-overfitting-lab
**Evidence:** 52 modules, 382 passing tests (10 skipped), zero third-party deps, CI on Linux/Windows/macOS py3.10-3.12, SHA-256 file manifest. Synthetic demo returns A/B/C = REJECT, D = model adds value. No real market data or live results published.
**Critique:** Restricted licence means we must rewrite; values are synthetic-demo only; accept bars (DSR 0.95, PBO 0.20) are author defaults, not calibrated to our symbols; parser only exposes aggregate MT5 metrics unless deals CSV is wired.
**Survives costs?** N/A as a strategy; the battery must be run on net-of-cost per-trade returns (spread+commission+slippage+swap) to be meaningful — gross PnL would flatter. KinSushi's own real gate does the gross/net/costs decomposition.
**Next step:** Rewrite the accept-gate battery (DSR/PBO/RC/SPA/MinTRL) in our own code, run on our net-of-cost trade series, calibrate pass bars on our symbols.

## 2 · RULE · Aliipou/backtest-audit: DSR with Newey-West + MC + walk-forward + regime + robustness
**Rules:** DSR (Bailey & LdP 2014) correcting for n_trials, skew/kurtosis, and serial correlation via Newey-West lag-1 variance ratio (V = 1 + 2*rho1*(1-1/T)); benchmark SR* = sqrt(2)*erfinv(1-1/n_trials). Monte Carlo permutation test (White 2000 RC) on shuffled returns (p = fraction null >= observed). Walk-forward: n_splits IS/OOS windows, OOS hit rate, IS/OOS SR correlation. Regime audit (EWMA vol regimes, DSR+MC per regime, consistency score). Robustness: 7 stress scenarios (subsampling, noise, tail amp, DD extension, regime shift, cost friction, zero-edge shuffle), survive if SR retention >= 50%. Economic significance: Cohen's d, MDE, break-even transaction cost in bps. Optional PBO (CPCV) and parameter-sensitivity plateau check. Single PASS/WARN/FAIL verdict + risk score.
**Source:** Aliipou/backtest-audit, `src/backtest_audit/deflated_sharpe.py`, `monte_carlo.py`, README, https://github.com/Aliipou/backtest-audit
**Evidence:** MIT (pyproject). 40 files, tests under tests/, optional FastAPI. Alpha 0.1.0. No committed backtest results; break-even cost bps directly ties to costs.md.
**Critique:** DSR benchmark uses sqrt(2)*erfinv (not the Euler-Mascheroni Gumbel form) — a different, coarser null; serial-correction lag-1 only; stress thresholds (50% retention) are author defaults; no committed empirical results to verify.
**Survives costs?** Cost friction is one of the 7 stress scenarios and break-even cost is reported in bps, so it can be checked directly against costs.md round trips; serial correlation correction matters for our M1 bars.
**Next step:** Port the Newey-West DSR + break-even-cost bps + 7-scenario stress into our audit; compare pass rates to KinSushi battery on same net-of-cost series.

## 3 · RULE · manavmishra-cloud/sharpecheck: DSR/PBO/haircut with PurgedKFold and false-discovery demo
**Rules:** DSR via Gumbel expected-max of N (Euler-Mascheroni, cross-sectional Sharpe dispersion across trials). PBO via CSCV (Bailey et al. 2017) with documented noise (single PBO is one draw from wide distribution, range 0.27-0.77 on pure noise). Harvey & Liu (2015) multiple-testing haircut (Bonferroni/Holm/BHY, BHY for arbitrary dependence) scaling Sharpe by t-stat ratio. PurgedKFold + CombinatorialPurgedCV (Lopez de Prado 2018 ch.7: purge overlapping labels, embargo buffer). Minimum backtest length (closed form + 2*ln(N)/SR^2 approx). audit() one-call verdict. MIT.
**Source:** manavmishra-cloud/sharpecheck, `src/sharpecheck/{dsr,pbo,minbtl,haircut,cv}.py`, README, https://github.com/manavmishra-cloud/sharpecheck
**Evidence:** MIT. 25 files, tests. Demo: 1000 zero-Sharpe trials over 1260 days produced best annualised SR 1.518, PSR 0.9997 but DSR 0.5295 (FAIL vs 0.95) — shows why trial count must be passed in.
**Critique:** PBO single-estimate variance is large (author discloses); haircut evaluated at most favourable position (lower bound); PurgedKFold requires label_end_times; no committed results on real markets.
**Survives costs?** Method is cost-agnostic but must be fed net-of-cost returns; the demo shows selection bias dominates even before costs.
**Next step:** Use sharpecheck audit() as a second-opinion validator alongside KinSushi; feed full trial matrices (all params tried) not just winners.

## 4 · RULE · meacreatio/causal-quant: search-adjusted FDR (Lopez de Prado 2026) + matched-null placebo
**Rules:** Type-A/B/C spuriosity taxonomy. Search-adjusted FDR (Lopez de Prado & Fabozzi 2026, ADIA Lab No.24): single-trial FDR (Eq.6), familywise alpha/beta (Eq.17/18), search-adjusted FDR (Eq.10), identification condition (Eq.13), Fermi lower bound (defaults reproduce 54%), MLE calibration over K-grid (Table 2). Matched-null placebo: timing (circular-rotate in-market mask, preserve block lengths/exposure), sign (keep |r|, flip sign), cross-section (random eligible pick) — asks path-luck vs search-luck. DSR/PBO for owned strategy (not field-level FDR). MIT.
**Source:** meacreatio/causal-quant, `causalquant/{overfitting,fdr,matched_null}.py`, README, https://github.com/meacreatio/causal-quant
**Evidence:** MIT. 218 files, examples 01-19, RUNBOOK A->B->C evidence-ceiling protocol. Causal graph + HAC significance for factor claims.
**Critique:** Field-level FDR needs a cross-section of others' reported stats (not our own single strategy); matched-null is a base permutation primitive, not a multi-layer placebo; causal graph overhead for pure price rules.
**Survives costs?** Matched-null permutes return series; must use net-of-cost returns or the placebo null is mis-specified; FDR inputs are reported stats, cost-agnostic.
**Next step:** Apply matched-null (timing/sign) to our surviving strategies to separate path luck from search luck; use search-adjusted FDR when comparing our rules against published literature.

## 5 · RULE · mnemox-ai/deflated-sharpe: DSR + min backtest length + BH FDR + regime-decay detector
**Rules:** DSR (Bailey & LdP 2014) with Gumbel expected-max (sqrt(2*ln M) correction), returns (dsr, p_value). min_backtest_length (binary search for T such that DSR>0). Benjamini-Hochberg FDR. RegimeDecayDetector: triple-confirmation (Bayesian win-rate decay, DD exceedance >1.5x backtest MDD, Mahalanobis OOD on market features), 2/3 signals, min 20 trades, cooling period 5, Bonferroni alpha=0.05/N. Apache-2.0.
**Source:** mnemox-ai/deflated-sharpe, `src/deflated_sharpe/{gates,regime}.py`, README, https://github.com/mnemox-ai/deflated-sharpe
**Evidence:** Apache 2.0. 27 tests passing, PyPI, zero required deps. Case study: 19,200-param grid on BTCUSDT 1H WF (23 periods) rejected every strategy with Sharpe>1.5 — trade count was the binding constraint, not search method.
**Critique:** Regime decay is a live-monitoring tool, not a backtest control; BH (not BHY) assumes independence (too optimistic for shared data); case study is a single author's grid, not replicated.
**Survives costs?** DSR is cost-agnostic but must be fed net-of-cost Sharpe; regime-decay baseline MDD should be measured net of costs; case study shows trade count dominates search method.
**Next step:** Use min_backtest_length to gate which of our strategies even have enough trades to be testable; deploy RegimeDecayDetector on any live candidate with net-of-cost baseline.

## Good places for future searches
- https://github.com/esvhd/pypbo — canonical Python PBO/CSCV (AGPL-3.0); pbo.py + perf/metrics.py (PSR/DSR/MinTRL/MinBTL); good reference impl.
- https://github.com/Aliipou/streaming-pbo — online O(1) CPCV/PBO + streaming DSR with serial-correlation correction + ConsensusAudit (DSR∧PBO); MIT.
- https://github.com/bettyguo/agent-backtest-lab — leakage firewall + MC + multiple-testing + calibration + reward-hacking detection for agent frameworks; Apache-2.0.
- https://github.com/ninja-otaku/cpcv-py — CPCV + DSR + HRP; small.
- https://github.com/TenseUp/overfit-gauntlet — MIT, published pass bars (PSR/DSR>0.95, permutation p<0.05, mean OOS Sharpe>0.5, cost breakeven >=1) + static lookahead linter.
- https://github.com/falsify-quant/falsify — seven-leg battery + corpus/FINDINGS.md (1,016 verdicts); AGPL-3.0.