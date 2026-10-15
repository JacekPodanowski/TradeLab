# method-shuffled-paths-robustness-test

Searched: MQL5 (two articles), Jesse docs, Build Alpha, GitHub (5 robustness repos). Result: 5 items.
Blocked or empty sites: none.

Note: all 5 items are RULE/LEAD (a validation method, not a price strategy). The engine vocabulary
cannot express an equity-path/portfolio test, so no draft file is written for any item (brief/how.md
allows this). The method is meant to run in the Lab around an existing backtest, after costs.

## 1 · RULE · Trade-order shuffle Monte Carlo — the method, inputs and significance rule

**Rules (steps):**
1. Run the strategy once on real data; export the **chronological list of closed-trade net P&L** (one signed
   value per trade; equivalently R × risk-per-trade). This trade list is the only input.
2. For s = 1..N draw a uniform random **permutation of the trade list without replacement** (every trade
   once). N ≥ 1,000 (Jesse); the best study uses 10,000.
3. Rebuild the equity path: cumulative sum of the shuffled trades from the starting balance.
4. Per path record the **path-dependent** metrics: max peak-to-trough drawdown (from the running peak,
   % of peak or of starting balance), longest losing streak, bars/trades-to-recovery.
5. Report p5/p50/p95 of each and the **observed value's percentile rank** in the shuffled distribution.

**Significance rule:** the shuffle leaves the trade multiset intact, so **order-invariant metrics do not move
at all** (total P&L, profit factor, win rate, trade-set Sharpe, Sortino). Only path metrics vary — this is the
whole point (MQL5 23125 says exactly that a shuffling permutation test on an order-independent statistic has a
constant null and tests nothing). Read the observed **max-drawdown rank**: if it sits at/under P5 (only 5% of
orderings did better), the good drawdown came from lucky sequencing; near the median is "representative/robust".
Jesse states the gate as: original "better than Best 5%" = **likely overfitting warning**; near median = ideal.
Build Alpha computes the share of shuffles whose drawdown ≥ the observed one (their SMH case: 38%).

**Source:** MQL5 "CSV Data Analysis (Part 7)" (i.orkumbulushana) https://www.mql5.com/en/articles/23125 ;
MQL5 "Stress Testing Trade Sequences with Monte Carlo" (Duy Van Nguy) https://www.mql5.com/en/articles/22291 ;
Jesse docs https://docs.jesse.trade/docs/monte-carlo/trade-order-shuffling and /interpreting-results ;
Build Alpha https://www.buildalpha.com/properly-funding-a-strategy-with-monte-carlo ;
code: https://github.com/aleks-drozy/Trading-Strategy-Monte-Carlo-Simulation (mc/reshuffle.py).

**Evidence (real strategies, published code + results):**
- aleks-drozy, real optimised **NQ futures** strategy, 72 trades (TradingView export): observed +$28,400,
  PF 1.70, neither of which moves on reshuffle; max DD $8,740. 10,000 reshuffles (seed 0): max DD p5 $5,065,
  **p50 $7,570, p95 $12,255**; longest losing streak p50 4, p95 7. Observed DD sits just above median, well
  below p95. Full numbers in `results.json`; code is numpy `rng.permutation` + peak-to-trough DD.
- MQL5 22291, real trend EA on **GOLD H1**, 182 trades Jan–Apr 2026, 1,000 sims: median max DD **15.1%**,
  stress (95th-pct) DD **30.6%** (= 2.03×), P(20% ruin) 25.4%. Intro example: EURUSD M30, 200 trades, ~12%
  of orderings hit margin call before trade 80.
- Build Alpha, SMH daily, 1,000 reshuffles: observed DD 15.6%; **~38%** of shuffles reached ≥15.6%; 95% of
  orderings ≤30%.

**Critique:** shuffle treats trades as i.i.d. and keeps the set, so it cannot see serial correlation / regime
clustering (it *understates* clustered drawdown risk); it never re-runs the strategy, so it cannot test the
logic; the "top 5% = overfit" reading confuses a lucky sequence with a curve-fit; needs ≥ ~200 trades for
stable percentiles (MQL5 22291); and because total P&L is identical on every path, any "share of shuffles whose
total beats the real one" is trivially 0% or 100% (ties) — that metric is meaningless for a pure shuffle.
**Survives costs?** Not a trade — it is a Lab gate. Its drawdown number must be computed on **net-of-cost** per
trade R, since our spread/commission/slippage is a per-trade drag that widens the real path risk.
**Next step:** add to the Lab: for every backtest export trade-by-trade net R, run 10,000 permutations, report
observed max-DD rank + p95 max-DD; flag a strategy if rank ≤ 5% or p95 DD exceeds the risk budget.
**File:** none (method, not expressible in the vocabulary).

## 2 · RULE · A shuffle cannot test the edge — use bootstrap + sign-randomization for expectancy

**Rules:** to test whether the *edge* (total P&L / PF / expectancy) is real, not whether the path was lucky:
(a) **Bootstrap resample with replacement** N times, recompute the metric, report **P(PF ≤ 1)** and
**P(total ≤ 0)** (MQL5 22291, MQL5 23125 `bootstrap_ci`, ROKNYUTON `monte_carlo(bootstrap=True)`); (b)
**sign-randomization permutation test**: on each iteration multiply each trade by +1/−1 with p=0.5, recompute the
statistic, p-value = share of null ≥ observed (MQL5 23125 `permutation_test`, stratevo `p_value_vs_random`).
Threshold 0.05 (0.05–0.10 marginal, >0.10 indistinguishable from no edge).
**Source:** https://www.mql5.com/en/articles/23125 ; https://www.mql5.com/en/articles/22291 ;
https://github.com/K2024/stratevo (stratevo/evolution/monte_carlo.py) ;
https://github.com/ROKNYUTON/robustness-engine (robustness_engine/monte_carlo.py).
**Evidence:** aleks-drozy 10,000 bootstraps: **P(PF≤1) = 1.97%, P(total≤0) = 1.97%**; PF 5–95% range
[1.11, 2.67], total [+$5.5k, +$51.5k]; the writeup explicitly warns that "observed sits at the median of its
own bootstrap" is true by construction and is *not* evidence of edge. ROKNYUTON ships both bootstrap and shuffle.
**Critique:** bootstrap also assumes i.i.d. and its median equals the observed statistic by design; sign-flip
assumes symmetric null. Neither tests the strategy logic.
**Survives costs?** N/A (gate); run on net-of-cost trades.
**Next step:** the Lab should report both: shuffle (path risk) and bootstrap/sign-flip (edge vs luck) separately.
**File:** none.

## 3 · RULE · Block bootstrap to preserve serial correlation (the fix for items 1–2)

**Rules:** instead of resampling single trades, draw **contiguous blocks** and concatenate: choose a random
start, take `block_size` consecutive daily returns (wrap around at the end), repeat until length n, recompute
the metric; CI = 2.5/97.5 percentiles. Defaults from a working repo: **block_size = 21 trading days (~1 month)**,
**1,000 resamples**, 95% CI, seed 42. MQL5 22291 recommends blocks of **5–10 consecutive trades** for trade-level
data as "the upgrade we'd make first".
**Source:** https://github.com/FrancoisRost1/strategy-robustness-lab (src/bootstrap.py, block_bootstrap) ;
https://www.mql5.com/en/articles/22291 (Limitations / Extensions).
**Evidence:** these sources give the method and defaults but **no published block-bootstrap result numbers
(unknown)**; it is presented as the correction for the i.i.d. limitation above.
**Critique:** block length is a free parameter (too short ≈ i.i.d., too long ≈ too few effective blocks);
does not fix regime shifts.
**Survives costs?** N/A (gate).
**Next step:** run both i.i.d. and block (block 5–10 trades) on our R streams; a large gap between the two p95
drawdowns is itself a fragility signal.
**File:** none.

## 4 · RULE · Empirical planning rule — budget the p95 shuffled drawdown, ~1.4–2.5× the observed

**Rules:** size to the **95th-percentile Monte-Carlo drawdown**, not the backtest's single-path drawdown.
Published multiples: MQL5 22291 reports 95th-pct MC drawdown **1.5–2.5×** the original backtest drawdown across
trend-following systems on GOLD, EURUSD, NAS100 H1 (their own run 2.03×); aleks-drozy p95/observed = 12,255/8,740
= **1.40×**; Build Alpha SMH 15.6% observed → 30% at 95% (**1.92×**). A "share of shuffles ≥ observed" near or
above ~30–40% is a warning the observed drawdown was the *good* case.
**Source:** https://www.mql5.com/en/articles/22291 ; https://github.com/aleks-drozy/Trading-Strategy-Monte-Carlo-Simulation ;
https://www.buildalpha.com/properly-funding-a-strategy-with-monte-carlo.
**Evidence:** as above (real GOLD H1 182 trades; real NQ 72 trades; SMH daily). FXNX's MT5 guide gives an
illustrative 7.4% → 22% (~3×), vendor, unverified.
**Critique:** rule of thumb from three cases; the multiple is regime- and strategy-dependent and grows with
serial correlation (the i.i.d. shuffle *understates* it). Not a substitute for the tests themselves.
**Survives costs?** N/A (gate); compute on net R.
**Next step:** as a first-pass screen, TradeLab can flag any strategy whose observed max DD × 2 would breach its
risk limit, then confirm with the full shuffle (item 1).
**File:** none.

## 5 · LEAD · Monte Carlo Permutation Test (Masters) — shuffle the price series and re-run the strategy

**Rules (steps):** (1) convert the OHLC series to bar **log returns** (intrabar moves too, if the strategy trades
them); (2) **permute** the order of the returns; (3) rebuild a synthetic OHLC series by cumulative sum +
exponentiation; (4) **re-run the entire strategy** from scratch on each synthetic series, 1,000+ times, recording
net profit / PF / Sharpe; (5) p-value = (# permuted results ≥ real result) / N. Gate: p < 0.05 (strict ≤ 0.01);
Build Alpha's UI threshold example is "must beat 90% of permuted results" (1,000 is the floor; 10,000 for p<0.001).
The synthetic series keeps the marginal return distribution (volatility, skew, kurtosis) but destroys trends,
gaps, autocorrelation and volatility clustering.
**Source:** Build Alpha (David Bergstrom; Timothy Masters method) https://www.buildalpha.com/monte-carlo-permutation ;
Masters, *Permutation and Randomization Tests for Trading System Development*.
**Evidence:** vendor page, **no real-strategy numbers** — its worked examples are illustrative (breakout trend
strategy sits top 2%, p=0.02, passes; over-parameterised strategy p=0.48, fails). Distinction it draws:
reshuffle/resample/randomized operate on the post-backtest trade list; **MCPT is the only variant that re-runs
the strategy logic** (it tests "structure" vs mere "exposure" to drift/fat tails). No independent replication.
**Critique:** vendor-sourced and unverified; preserves fat tails so it is weaker for mean-reversion edges;
destroying volatility clustering can make trend results look *better* than they are; it is not a
multiple-testing correction (selection bias survives); needs thousands of bars.
**Survives costs?** N/A (gate).
**Next step:** TradeLab could implement log-return permutation on our H1/D1 series and re-run a candidate
strategy to get a real p-value — the strongest of the three methods, and the only one that tests the logic.
**File:** none.

## Good places for future searches
- https://github.com/aleks-drozy/Trading-Strategy-Monte-Carlo-Simulation — best real-strategy MC study found:
  72 NQ trades, bootstrap + order-reshuffle + drawdown-breach sweep, `results.json`, honest writeup, tests.
- https://docs.jesse.trade/docs/monte-carlo/interpreting-results — exact "top 5% = likely overfitting" reading.
- https://github.com/ROKNYUTON/robustness-engine — ready shuffle + bootstrap + cost-stress + IS/OOS suite.
- https://github.com/FrancoisRost1/strategy-robustness-lab — block bootstrap (block_size 21) + CSCV/PBO + DSR.
- https://www.buildalpha.com/monte-carlo-permutation — Masters MCPT steps and the p-value rule.
- https://www.mql5.com/en/articles/22291 and /23125 — full MQL5/Python code with real GOLD H1 results.
- https://github.com/K2024/stratevo — stdlib-only MC validator (shuffle, bootstrap, sign-randomization).
