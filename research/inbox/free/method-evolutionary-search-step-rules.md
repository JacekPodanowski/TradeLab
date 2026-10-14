# method-evolutionary-search-step-rules
Searched: GitHub repos on evolutionary search for trading + overfitting literature (falsify-quant/falsify, TenseUp/overfit-gauntlet, jayadevrana/mt5-london-breakout-research-agent, Bailey et al noise ceiling, de Prado CSCV/purged CV). Result: 5 items. Blocked or empty sites: none.

## 1 · LEAD · Falsify: 7-leg validation battery for search procedures
**Rules:** 
- Leg 1 - Lookahead: fail if any future data used in signal construction at decision time (static linter).
- Leg 2 - Exact break-even cost = gross PnL / turnover (must be computable from trades; if not, fail). Edge must survive costs.
- Leg 3 - Deflated Sharpe: adjust for multiple testing / search count K (compute realized Sharpe against distribution of best-of-K on noise) rather than naive in-sample Sharpe.
- Leg 4 - CSCV (Combinatorially Symmetric Cross-Validation) over many splits (12870 in corpus) with purging/embargo to avoid leakage; report distribution of OOS scores.
- Leg 5 - Search-on-100-structureless-histories: run same search procedure on 100 synthetic series with same marginals but destroyed dependence; count how often procedure finds "significant" result by chance.
- Leg 6 - Universe-selection null: randomize asset selection; procedure must not exploit universe choice.
- Leg 7 - Regime spread: test across regimes; fail if performance concentrated in single regime or driven by one period.

**Source:** falsify-quant/falsify (AGPL-3.0). README + corpus/FINDINGS.md. https://github.com/falsify-quant/falsify

**Evidence:** 1,016 verdicts on 18 published rules; per-leg kill rates reported; median 3.8/100 survive all legs; 51% fail costs. Code implements CSCV and battery; concrete testable criteria.

**Critique:** AGPL-3.0 is fine (we read, describe in own words, cite). Focuses on validation of any search procedure (including evolutionary/stepwise), not prescribing GA mutation rates. Battery is computationally heavy (CSCV 12870 splits) but methodologically sound.

**Survives costs?** N/A - validation methodology, not a trade. But Leg 2 explicitly enforces exact break-even cost; this is directly applicable to our cost model.

**Next step:** For any evolutionary/stepwise parameter search (GA/grid/random), run same battery: count K (variants tried), apply deflated Sharpe (Leg 3), CSCV with embargo (Leg 4), and search-on-noise (Leg 5). Record K explicitly.

**File:** (none - validation rule set, not a tradable STRATEGY/FORMATION; vocabulary cannot express the full battery as a single tsf)

## 2 · RULE · Overfit Gauntlet: concrete pass/fail bars for search results
**Rules:** 
- PSR (Profitability Streak Ratio) > 0.95 and DSR (Drawdown Streak Ratio) > 0.95 (consistency across OOS folds/windows)
- Permutation p < 0.05 vs structureless/null
- Mean OOS Sharpe > 0.5 (minimum risk-adjusted threshold)
- Cost breakeven multiple >= 1.0 (performance >= costs * factor)
- Minimum OOS sample size / trades per parameter (>= ~100 OOS trades per parameter implied)
- Static lookahead linter must pass

**Source:** TenseUp/overfit-gauntlet (MIT). https://github.com/TenseUp/overfit-gauntlet

**Evidence:** Published pass bars; includes lookahead linter and concrete numeric thresholds. MIT license allows reuse of method description.

**Critique:** Explicit, implementable pass criteria. Good complement to falsify - sets minimum bars rather than just relative ranks. For evolutionary search, generation count/population size must not inflate K without penalty.

**Survives costs?** N/A. Cost breakeven multiple >=1.0 directly maps to our costs (must cover spread+commission+slippage+swaps).

**Next step:** When evaluating best candidate from evolutionary search, require all pass bars on true OOS (walk-forward/nested) with trades>=100 per parameter, count K in multiple-testing adjustment.

**File:** (none)

## 3 · RULE · Multiple testing correction for number of variants tried (K)
**Rules:**
- Track K = total configurations evaluated during search (population * generations, including discarded candidates) - not just final survivors. If unknown, treat as upper bound or fail.
- Deflated Sharpe / noise ceiling: E[best of K random strategies] = SE * sqrt(2*ln K) where SE is standard error of Sharpe (approx). Naive Sharpe must exceed this noise ceiling for statistical significance (Bailey et al framework).
- Minimum OOS trades per free parameter: >=100 OOS trades per parameter (pragmatic rule from literature) to avoid fitting noise.
- Plateau ratio >= 0.6 (performance stable under small perturbations of params) suggests not overfit to point optimum.
- Use Holm-Bonferroni or FDR control when testing multiple hypotheses; report adjusted p-values.

**Source:** Bailey, Borwein, de Prado, Zhu (2014) "The Probability of Backtest Overfitting" framework; Harvey, Liu (2015) multiple testing. Implementation guidance: yusuf-gadelrab.github.io/guides/backtest-overfitting.html (worked numbers). https://yusuf-gadelrab.github.io/guides/backtest-overfitting.html

**Evidence:** Worked arithmetic shows sqrt(2*ln K) scaling; plateau ratio and >=100 OOS trades per parameter recommended. Matched random-entry benchmark (1000 draws) to isolate signal.

**Critique:** Critical for evolutionary search - GA can evaluate thousands of variants. Without counting K, headline Sharpe is meaningless. Easy to compute if K tracked.

**Survives costs?** N/A. Must be applied to net-of-cost performance.

**Next step:** For any evolutionary run: log K at every generation (including rejected). Compute noise ceiling and require adjusted Sharpe>0 on OOS; require >=100 OOS trades per parameter.

**File:** (none)

## 4 · LEAD · Robust validation splits: CSCV, purged CV, embargo, walk-forward
**Rules:**
- Avoid single 50/50 split (boundary leakage). Use k-fold CV with embargo between train/test (purged k-fold CV) to prevent serial correlation leakage.
- Combinatorially Symmetric Cross-Validation (CSCV) when feasible: generates many train/test combinations to get distribution of OOS performance (robust to split choice). Prefer over single split.
- Walk-forward: fit on rolling window, test on out-of-window; require multiple WF windows (>=3) all profitable, not just aggregate. "Walk-forward that fits once" is insufficient.
- Embargo period between train and test (e.g. bars corresponding to max holding period) to purge overlapping information.
- Time-consistent splits (no future leakage across bars). Respect trading calendar/session boundaries.
- For parameter search, use nested CV (inner for tuning via evolution, outer for validation) to avoid selection bias.

**Source:** de Prado, M. "Machine Learning for Asset Managers" and "Advances in Financial Machine Learning" (CSCV, purged CV). GitHub implementations: falsify-quant/falsify (CSCV), eslazarev/purged-cross-validation, quantskills/skill-backtest-overfit. https://github.com/falsify-quant/falsify, https://github.com/eslazarev/purged-cross-validation

**Evidence:** Purged/embargo CV prevents leakage in time series; CSCV gives distributional view. falsify implements CSCV at scale.

**Critique:** Evolutionary search must tune inside training folds only; fitness evaluated on validation set never used for selection. Nested structure prevents overfitting to validation set.

**Survives costs?** N/A. Apply to cost-adjusted returns.

**Next step:** For GA, use nested validation: outer walk-forward/purged k-fold; inner evolution searches params on training fold, fitness is OOS score on validation fold (separate). Never let evolution see outer test.

**File:** (none)

## 5 · LEAD · Practical evolutionary search step rules (with early stopping & acceptance)
**Rules:**
- Population size: modest (e.g. 20-50) to limit K; larger populations multiply K quadratically in effect - must be counted.
- Generations: cap (e.g. 20-50) with early stopping - stop if validation fitness plateaus (no improvement > ε over last N generations, e.g. N=5) and plateau ratio>=0.6.
- Mutation/crossover: use Gaussian mutation with step size decreasing over generations (annealing) to avoid jumping; or self-adaptive. Constrain search space to plausible ranges.
- Elitism: keep best N from previous generation (prevents regress), but elites still count toward K.
- Selection: tournament/roulette; avoid selecting purely on in-sample fitness. Always evaluate fitness on validation set (out-of-sample to selection).
- Parameter-plateau check: small perturbations (±10-30%) of best params must yield similar OOS performance (no sharp cliff) - acceptance gate.
- Acceptance battery (6-gate example): OOS PF>=1.15, >=60% profitable WF windows, MC p95 DD<=0.20, cost-stress PF>=1.05, sample>=200, parameter-plateau check. Rewrite in own words (avoid copying code).
- Staged de-risking: only proceed if passes all gates; otherwise reject.

**Source:** jayadevrana/mt5-london-breakout-research-agent (optimizer.py has 6-gate acceptance battery). https://github.com/jayadevrana/mt5-london-breakout-research-agent (README describes gates; code in repo). Also general GA practice for trading.

**Evidence:** Concrete 6-gate battery with numeric thresholds; staged de-risking. Explicitly mentions parameter-plateau check and cost-stress.

**Critique:** Gates are specific (PF-based). Map to risk-adjusted (Sharpe/expectancy) and our costs. Repo is paid product context but gates described/readable; we describe method in own words. Count K across all populations/generations (incl. rejected). Step size annealing prevents over-exploration.

**Survives costs?** N/A. cost-stress PF>=1.05 means survives cost increases - directly relevant.

**Next step:** Implement nested evolution: inner GA tunes on train, fitness = mean OOS score on validation (purged CV/WF). Early stopping on validation fitness plateau. After search ends, best candidate must pass full acceptance battery on outer test with K properly deflated Sharpe.

**File:** (none)

## Good places for future searches
- https://github.com/falsify-quant/falsify: corpus/FINDINGS.md + CSCV implementation - best single source for validation battery and counting variants.
- https://github.com/TenseUp/overfit-gauntlet: concrete pass bars (PSR/DSR, permutation p, mean OOS Sharpe>0.5, cost breakeven multiple>=1) + lookahead linter.
- https://yusuf-gadelrab.github.io/guides/backtest-overfitting.html: worked arithmetic for noise ceiling E[best of K]=SE*sqrt(2*ln K), plateau ratio, >=100 OOS trades per parameter.
- https://github.com/jayadevrana/mt5-london-breakout-research-agent: optimizer.py 6-gate acceptance battery + parameter-plateau check, staged de-risking.
- https://github.com/eslazarev/purged-cross-validation: reference implementation of purged CV/embargo for time series backtests.
