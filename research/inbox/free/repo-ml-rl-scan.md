# repo-ml-rl-scan

Searched: GitHub (7 repos via API + raw file reads). Result: 7 items. Blocked or empty sites: none.

## 1 · NOTHING · Yvictor/TradingGym
**URL:** https://github.com/Yvictor/TradingGym  
**Licence:** MIT  
**Verdict:** Gym environment for training RL agents (backtest_v0.py, backtest_v1.py). No published OOS results, no cost model, no leakage-safe CV. Pure framework — no strategy to test. No intraday breakout filter features.

## 2 · NOTHING · gaurav1086/dl-algo-trader
**URL:** https://github.com/gaurav1086/dl-algo-trader  
**Licence:** none (null)  
**Verdict:** Minimal RL demo (dl-agent.py, env_market.py) on simulated stochastic prices. No real data, no backtest output, no cost model, no OOS validation. Learning exercise only.

## 3 · NOTHING · amin-sharifi-github/quant-rl-trading-agent
**URL:** https://github.com/amin-sharifi-github/quant-rl-trading-agent  
**Licence:** MIT  
**Verdict:** RL agent (PPO + attention) with a fairly comprehensive backtester.py (30+ metrics, transaction costs, slippage, Monte Carlo). However: evaluates on 5-min bars with a single train/test split; no purged/walk-forward CV, no embargo, no multiple-testing correction. Benchmarks are buy-hold and SMA crossover — not intraday breakouts. No feature usable as an intraday breakout filter.

## 4 · NOTHING · kimtth/agent-quant-stock-invest
**URL:** https://github.com/kimtth/agent-quant-stock-invest  
**Licence:** MIT  
**Verdict:** Microsoft Agent Framework wrapper that lets LLMs write and backtest technical strategies. Backtest lives in chart-cli/signal_agent/backtest.py — simple vectorised simulation, no purged CV, no cost model disclosed, no OOS protocol. Research-oriented, not a validated strategy.

## 5 · LEAD · mirror29/inalpha
**URL:** https://github.com/mirror29/inalpha  
**Licence:** AGPL-3.0 (network copyleft — see note)  
**Verdict:** Professional quant agent framework with **genuine anti-overfitting engineering**:  
- Combinatorial Purged CV (purge + embargo) via `POST /backtest/cv`  
- Deflated Sharpe, bootstrap Sharpe 95% CI, parameter-neighbourhood sensitivity  
- Point-in-time fundamentals (Baostock publication-date filter)  
- FRED macro with release-lag table  
- Factor timing: ranks factors by time-series Rank IC (`factor.timing`) — **this is a usable filter concept** (could be adapted to gate intraday breakouts by requiring the breakout-direction factor to have positive current IC)  
- Strategy evolution with frozen-data evaluation and explicit holdout  
- Cost model in paper engine (fees, slippage, staggered execution)  

**Critique:** No published OOS performance numbers for a specific strategy — it's a framework, not a strategy. AGPL-3.0 means any network service exposing modified code must release source; TradeLab can read/describe methodology but cannot copy code verbatim into a proprietary stack.

**Survives costs?** The engineering (CPCV, PIT, cost model, factor timing) survives and is directly reusable. The factor-timing gate (Rank IC > 0) is the only concrete filter candidate for intraday breakouts.

**Next step:** Extract the CPCV implementation (`services/paper/.../engine/robustness.py`), the factor-timing Rank IC logic (`services/factor`), and the cost model (`services/paper/.../execution`) for TradeLab's own backtest harness. Test Rank IC of breakout-direction factors (e.g., opening-range volatility, relative volume) as a pre-trade filter.

## 6 · NOTHING · anxxos/sp500-prediction-sentiment-xgboost
**URL:** https://github.com/anxxos/sp500-prediction-sentiment-xgboost  
**Licence:** CC BY-NC-SA 4.0 (non-commercial)  
**Verdict:** Master's thesis — daily S&P 500 sentiment + XGBoost with triple-barrier labels and meta-labeling. No purged/walk-forward CV (single split), no transaction costs in the notebook, daily bars only. Not intraday, not testable on M1 data.

## 7 · LEAD (engineering only) · sachahuberty/Portfolio-Optimization-Machine-Learning
**URL:** https://github.com/sachahuberty/Portfolio-Optimization-Machine-Learning  
**Licence:** none (null)  
**Verdict:** Cross-sectional monthly-rebalance equity engine (S&P 500). **Only repo with both:**  
- **Leakage-safe split:** CPCV with explicit purging (removes train obs whose triple-barrier window overlaps test) and embargoing (5-day buffer) — `src/modeling/cpcv_pipeline.py`  
- **Cost-aware backtest:** staggered execution (t+1 fill), transaction costs (bps/side), square-root market impact, sector/name caps — `src/backtest/execution_sim.py`  

**Critique:** Monthly cross-sectional, not intraday. No published OOS Sharpe/return numbers (academic project). No intraday breakout filter features — neutralization is cross-sectional (sector/beta), not a breakout gate.

**Survives costs?** The CPCV code and execution simulator are directly reusable. The neutralization logic (sector/beta) could be adapted as a regime filter but is not an intraday breakout filter.

**Next step:** Adopt `cpcv_pipeline.py` and `execution_sim.py` into TradeLab's validation harness. They are the cleanest public implementations of purged/embargoed CV and realistic cost modelling seen in this scan.

## Good places for future searches
- https://github.com/mirror29/inalpha — CPCV, Deflated Sharpe, factor timing (Rank IC), PIT fundamentals, cost model, strategy evolution harness. AGPL-3.0: describe only, don't copy.
- https://github.com/sachahuberty/Portfolio-Optimization-Machine-Learning — clean CPCV + execution sim (staggered fill, impact, costs). No licence declared; assume proprietary until clarified.
- https://github.com/amin-sharifi-github/quant-rl-trading-agent — backtester.py has 30+ metrics and Monte Carlo; useful metric definitions but no purged CV.
- https://github.com/Yvictor/TradingGym — Gym env with backtest_v1.py; useful for RL environment structure only.