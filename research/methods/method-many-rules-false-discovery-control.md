# method-many-rules-false-discovery-control
Searched: GitHub (DSR / Reality-Check / SPA / haircut implementations), primary-paper excerpts, one controlled study repo. Result: 5 items, all RULE/method — no draft files: none is a price pattern, and the engine vocabulary cannot hold a statistical gate. Blocked or empty sites: none new (SSRN/ScienceDirect known).

## 1 · RULE · Deflated Sharpe Ratio (Bailey & López de Prado 2014)
**Rules:** All per-observation, NOT annualised. PSR = Φ( (SR̂ − SR*)·√(T−1) / √(1 − γ3·SR̂ + ((γ4−1)/4)·SR̂²) ), with γ4 the NON-excess kurtosis (normal = 3). DSR = PSR evaluated at the deflated benchmark SR0 = E[max SR | no skill over N independent trials] = √V · [ (1−γ)·Z⁻¹(1 − 1/N) + γ·Z⁻¹(1 − 1/(N·e)) ], where γ = Euler–Mascheroni 0.5772156649, e = 2.71828, and V = variance of the N trial Sharpe estimates (NOT the variance of one strategy's returns). Pass if DSR > 0.95.
**Inputs:** N (independent trials), Var{trial SRs}, selected SR̂, sample length T, sample skew γ3, sample non-excess kurtosis γ4. Only N and the trial-SR dispersion encode how much searching was done.
**Source:** Bailey & López de Prado (2014), JPM 40(5):94–107; authors' PDF davidhbailey.com/dhbpapers/deflated-sharpe.pdf. Code: github.com/abhinay/skepsis (**Apache-2.0**, `skepsis/core/psr.py`); github.com/mnemox-ai/deflated-sharpe (**Apache-2.0**, stdlib-only); github.com/OutOfSampleLab/oos-lab (**MIT**).
**Evidence:** The paper's own numerical example is reproduced exactly by skepsis's golden test (`tests/golden/test_dsr_paper_example.py`): N=100, V=1/(2·250)=0.002, T=1250, skew −3, kurt 10, best annualised SR 2.5 → SR0 = 0.1132, DSR = 0.9004 (< 0.95 → not significant); with only 46 trials DSR = 0.9505. suenot's null calibration (M=2000 zero-skill trials, α=0.05): naive single-test false-discovery rate 1.000 vs DSR 0.001.
**Critique:** Assumes the N trials are independent and returns iid; the wrong kurtosis convention (excess vs non-excess) or a wrong N flips the verdict. Correlated searches need an effective N (item 5), or DSR over-deflates.
**Survives costs?** Not a trade — it is the gate deciding whether a rule's edge clears our ~4× round-trip bar. No cost model inside.
**Next step:** Implement as a unit-tested gate over TradeLab's own sweeps, anchored to the 0.9004 / 0.9505 reference numbers; feed it an effective N, not the raw count.

## 2 · RULE · White's Reality Check (White 2000)
**Rules:** Compare k candidate rules against a benchmark. Let f_{k,t} = rule-k return minus the benchmark at t (raw returns if the benchmark is "no skill", else excess). Test statistic V = max_k √T · mean_t(f_{k,t}); null H0: max_k E[f_k] ≤ 0. Evaluate V's distribution by the stationary bootstrap (Politis–Romano 1994): draw blocks of geometric mean length (default √T) with circular wrap, RECENTER each bootstrapped series by its own full-sample mean so the null holds by construction, recompute V on each draw; p = fraction of bootstrap V ≥ observed V.
**Inputs:** the whole (T × k) **return matrix** — the trial count is NOT needed; block length (default √T). Correlation across candidates is preserved automatically.
**Source:** White (2000), Econometrica 68(5):1097–1126. Code (MIT): github.com/flox-foundation/flox → `whites_reality_check(returns, num_bootstrap=10000, avg_block_size=0.0)` (0 ⇒ √T); github.com/bonnie-mcconnell/backtesting-engine → `reality_check.py`, walk-forward, tested against both a cash and a buy-and-hold null; github.com/suenot/deflated-sharpe-search → `scripts/deflate.py:reality_check`.
**Evidence:** suenot controlled study, 640 correlated MA-crossover trials on T=755 daily bars, 5000 resamples: pure-noise best annualised SR 0.81 → RC p = 0.570; planted-signal best annualised SR 3.92 → RC p = 0.0024. Null-calibration false-discovery rate 0.0225 at α=0.05.
**Critique:** Needs the full candidate return matrix, and the block length matters; but it handles correlated trials correctly and, unlike DSR, needs no honest trial count.
**Survives costs?** Gate only.
**Next step:** Add as the second gate after DSR — it cleanly separates the noise winner (p 0.57) from the genuine edge (p 0.0024) with no trial count to get wrong.

## 3 · RULE · Hansen's Superior Predictive Ability test (Hansen 2005)
**Rules:** Same differential setup as White's Reality Check, with two modifications: (1) studentise each rule by its own standard error, T_SPA = max_j √n·d̄_j/σ̂_j, so noisy irrelevant variants do not swamp the max; (2) use a sample-dependent null — pre-screen out clearly inferior rules with the threshold d̄_j < −σ̂_j·√(log log n / n), recentre only the survivors, stationary-bootstrap, p = fraction of bootstrap statistics ≥ observed.
**Inputs:** (T × k) loss/return differentials; no trial count; block length; a studentise flag. arch also exposes `nested` and upper/lower/consistent p-values.
**Source:** Hansen (2005), JBES 23(4):365–380. Code: github.com/bashtage/arch → `arch.bootstrap.SPA(benchmark, models, reps=1000, bootstrap="stationary", studentize=True, block_size=√T)` (canonical; license is **NCSA/BSD-style**, GitHub tags it NOASSERTION, not MIT); github.com/DataZooDE/polars-statistics (**MIT**) → `spa_test(benchmark_loss, *model_losses, n_bootstrap=999, block_length=5.0)`; github.com/suenot/deflated-sharpe-search (**MIT**) → `reality_check(studentized=True)` (SPA-type); github.com/quantskills/agent-quantspace (**GPL-3.0**) → `hansen_spa_test`.
**Evidence:** suenot, same two 640-trial searches: studentised SPA p = 0.5689 (noise) vs 0.0038 (signal) — almost identical to the Reality Check, certifying/rejecting the same winners. The primary source reports SPA more powerful than RC when the search contains poor/irrelevant alternatives.
**Critique:** The pre-selection threshold is a tuning choice; on this data it barely differed from RC. Studentisation helps most when the sweep is full of junk.
**Survives costs?** Gate only.
**Next step:** Use SPA rather than RC only when a sweep contains many clearly bad candidates; otherwise RC is simpler and equivalent here.

## 4 · RULE · Harvey–Liu(–Zhu) Sharpe haircut / t-hurdle
**Rules:** Convert each strategy's Sharpe to a t-stat, t = SR·√T (per-observation SR, T observations). Sort the M one-sided p-values ascending and adjust: **Bonferroni** p_i·M; **Holm** running max of (M−j+1)·p_(j); **BHY** with the Benjamini–Yekutieli constant c(M)=Σ_{j=1..M} 1/j, which MULTIPLIES (raw = p_(i)·M·c(M)/i), valid under arbitrary dependence. Map the adjusted p back to t_adj, then SR_haircut = t_adj/√T and haircut = 1 − SR_adj/SR_orig. At rank 1 BHY is the MOST conservative of the three.
**Inputs:** all M trial Sharpes, T, one significance level; correlation among trials enters via the BY c(M) choice.
**Source:** Harvey & Liu (2015), "Backtesting", JPM 42(1):13–28 (people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF); Harvey, Liu & Zhu (2016), RFS, "…and the Cross-Section of Expected Returns" (NBER w20592). Code: github.com/OutOfSampleLab/oos-lab (**MIT**) → `haircut_sharpe(sharpes, n_obs, method="holm"|"bhy", alpha=0.05)`; github.com/suenot/deflated-sharpe-search (**MIT**) → `haircut(sr_all, T, method="bonferroni"|"holm"|"bhy")`; github.com/braverock/quantstrat (**GPL**, algorithm readable) → `R/haircut.Sharpe.R`; Duke Matlab `Haircut_SR.m` (people.duke.edu/~charvey/backtesting/).
**Evidence:** HL paper: the familiar "haircut Sharpe by 50%" is wrong and nonlinear — haircut exceeds 50% when annualised SR < 0.4 and is at most 25% when SR > 1.0. HLZ 2016: 316 published factors, ~1,290–1,300 estimated tested; recommended hurdle t > 3.0 (FDR) / ~3.9 (FWER), or 3.18 once ~71% unpublished tests are counted. suenot planted-signal run: haircut_holm = 0.148, haircut_bhy = 0.198 (noise winner: haircut 1.0).
**Critique:** The t = SR·√T link assumes iid-normal returns; serial correlation needs a separate correction, and the assumed M and average correlation dominate the result.
**Survives costs?** Gate only.
**Next step:** Adopt the plain t > 3.0 screening hurdle first (cheap, conservative); use oos-lab's BY variant when the sweep's trials are correlated.

## 5 · RULE · Effective number of trials for correlated searches (the correlated-grid trap)
**Rules:** Never hand DSR the raw trial count when the variants are correlated. Use N_eff = N / (1 + (N−1)·ρ̄), ρ̄ = mean pairwise correlation of the trial return streams. No single estimator is authoritative, so compute and report the whole band: avg-corr N_eff; participation ratio (Σλ)²/Σλ²; PCA-95 (#eigenvalues to 95% variance); Kaiser (#eigenvalues > 1); Cheverud–Nyholt 1+(K−1)(1−Var(λ)/K). Accept a discovery only where the verdict holds across the band. Bootstrap tests (RC/SPA) sidestep this by resampling the search jointly.
**Inputs:** the (T × K) trial return matrix (its correlation structure), K.
**Source:** github.com/suenot/deflated-sharpe-search (**MIT**) → `scripts/deflate.py:n_eff_estimators`, `effective_n_trials`, `dsr_neff_crossing`; Bailey & López de Prado (2014) Appendix 3 ("how N is determined when trials are not independent").
**Evidence:** suenot, 640 correlated MA trials (ρ̄ ≈ 0.61–0.62), T=755 daily bars: the raw trial count makes DSR wrongly reject a genuine edge (DSR 0.748 < 0.95, though its SR is 3.92 and RC p is 0.0024). The same matrix gives N_eff = 1.6 (avg-corr), 2.4 (participation), 16–17 (PCA-95), 21–22 (Kaiser), 370–380 (Cheverud–Nyholt) — a two-order-of-magnitude spread. The real edge is retained at every N_eff < 144.8; the noise winner is rejected at every N_eff.
**Critique:** At the smallest estimators (1.6–2.4) the deflation is nearly inert, so "survives" can be inherited from the raw p-value rather than earned; Cheverud–Nyholt over-counts under strong equicorrelation. There is genuinely no single right N.
**Survives costs?** Gate only.
**Next step:** For any TradeLab sweep, compute the N_eff band and trust a verdict only where all five estimators agree; pair it with RC/SPA so the trial count stops being the weak link.

## Good places for future searches
- github.com/suenot/deflated-sharpe-search (MIT): self-contained DSR / Harvey-Liu / Reality-Check / SPA code, a committed `results.json` of a reproducible 4-experiment study, and `paper/FORMULAS.md` with primary-source equation provenance. Best single source found.
- github.com/abhinay/skepsis (Apache-2.0): clean PSR/DSR/PBO, golden tests against the paper's exact numbers, and a daily BTC golden-cross walkthrough (`notebooks/deflating-the-golden-cross.py`).
- github.com/OutOfSampleLab/oos-lab (MIT): paired docs + code for PSR, Deflated Sharpe, PBO/CSCV, Harvey-Liu haircut, CPCV.
- github.com/flox-foundation/flox (MIT): White's Reality Check with the stationary bootstrap; how-to at flox-foundation.github.io/flox/how-to/whites-reality-check/.
- github.com/bonnie-mcconnell/backtesting-engine (MIT): walk-forward + Reality Check vs cash and vs buy-and-hold, plus a real slippage/cost model and the "recentre the bootstrap" gotcha.
- github.com/bashtage/arch: canonical `arch.bootstrap.SPA` / `RealityCheck` (NCSA/BSD-style license).
- github.com/DataZooDE/polars-statistics (MIT): `spa_test` with block bootstrap.
