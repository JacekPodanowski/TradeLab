# GitHub Repositories for Algorithmic Trading & Automated Training - Comprehensive Report

*Generated on 2026-10-05*

This report compiles a wide search of GitHub repositories relevant to algorithmic trading, automated training, backtesting, and statistical validation (AFML/overfitting detection). Each entry includes the repository link, star count, and a description of its utility for our work.

---

## 1. Core Backtesting & Algorithmic Trading Frameworks

These frameworks form the foundation for strategy development, simulation, and performance evaluation.

| Repository | Stars | Description |
|---|---|---|
| [quantopian/zipline](https://github.com/quantopian/zipline) | 20,137 | Classic event-driven Python backtesting library. Well-documented, academically referenced, and ideal as a baseline for building reproducible backtests. |
| [mementum/backtrader](https://github.com/mementum/backtrader) | 23,396 | Highly flexible Python backtesting engine with rich strategy building, indicators, and plotting. Excellent for rapid prototyping. |
| [kernc/backtesting.py](https://github.com/kernc/backtesting.py) | 9,011 | Clean, vectorized/iterative hybrid backtester with an intuitive API. Great for fast iteration and validating simple-to-mid complexity strategies. |
| [ricequant/rqalpha](https://github.com/ricequant/rqalpha) | 6,809 | Modular, extensible Python algorithmic backtest and trading framework supporting multiple asset classes with strong component separation. |
| [zvtvz/zvt](https://github.com/zvtvz/zvt) | 4,310 | Modular quantitative trading framework with integrated data handling, factor research, and backtesting capabilities. |
| [fasiondog/hikyuu](https://github.com/fasiondog/hikyuu) | 3,550 | High-performance C++/Python hybrid quant framework focused on strategy analysis and ultra-fast backtesting. Excellent for performance-sensitive workloads. |
| [quarkfin/qf-lib](https://github.com/quarkfin/qf-lib) | 971 | Event-driven backtesting library with broad asset coverage (crypto, stocks, futures) and high-quality quant utilities. |
| [51bitquant/howtrader](https://github.com/51bitquant/howtrader) | 965 | Crypto-focused quant framework supporting backtesting, live trading, and TradingView/webhook integration via simple POST requests. Works with Binance, OKX, etc. |
| [constverum/Quantdom](https://github.com/constverum/Quantdom) | 772 | Python-based backtesting framework with a GUI. Useful for interactive strategy exploration and analysis. |
| [barter-rs/barter-rs](https://github.com/barter-rs/barter-rs) | 2,330 | Event-driven Rust framework for live trading and backtesting. Strong choice when low latency and correctness matter. |
| [cinar/indicator](https://github.com/cinar/indicator) | 1,845 | High-performance technical analysis indicators and backtesting framework in Go with zero external dependencies. |
| [cinar/indicatorts](https://github.com/cinar/indicatorts) | 478 | TypeScript equivalent of the Go indicator library. Zero dependencies, performant, useful for TS-based research tooling. |
| [cloudQuant/backtrader](https://github.com/cloudQuant/backtrader) | 193 | Actively maintained fork of backtrader with performance improvements (45%+ faster in claims), 50+ indicators, AI-native workflow (MCP server/agents), and web platform. |
| [itriones/AI-Quant-Framework](https://github.com/itriones/AI-Quant-Framework) | 41 | Event-driven quantitative backtesting framework with native AI integration. Useful for ML-assisted strategy development. |
| [YuminQuant/YuminQuant](https://github.com/YuminQuant/YuminQuant) | 25 | Lightweight, focused backtesting framework designed for clarity and extensibility. |

---

## 2. Automated Trading Platforms & Complete Systems

Full-stack platforms covering research, backtesting, optimization, deployment, and live/paper trading.

| Repository | Stars | Description |
|---|---|---|
| [OpenByteInc/QuantDinger](https://github.com/OpenByteInc/QuantDinger) | 12,461 | Open-source AI Trading OS with Jev System One integration. Supports research, backtesting, paper/live trading across crypto, stocks, and forex. Includes multi-tenant SaaS scaffolding (auth/billing/payments/settlement). |
| [Drakkar-Software/OctoBot](https://github.com/Drakkar-Software/OctoBot) | 6,679 | Free, open-source crypto trading bot automating AI, Grid, DCA, and TradingView strategies across 15+ exchanges with a simple UI. |
| [Superalgos/Superalgos](https://github.com/Superalgos/Superalgos) | 5,674 | Visual, node-based platform for designing crypto trading bots with integrated charting, data mining, backtesting, paper trading, and multi-server deployments. |
| [chrisleekr/binance-trading-bot](https://github.com/chrisleekr/binance-trading-bot) | 5,572 | Pluggable-strategy Binance trading bot with historical backtesting, live execution, and a live web dashboard. Well-structured for extension. |
| [blankly-finance/blankly](https://github.com/blankly-finance/blankly) | 2,479 | Unified API to build, backtest, and deploy algo strategies across stocks, crypto, and forex in just a few lines of code. |
| [coding-kitties/investing-algorithm-framework](https://github.com/coding-kitties/investing-algorithm-framework) | 2,156 | End-to-end quantitative trading framework covering strategy development, backtesting, and deployment of automated trading bots/algorithms. |
| [Lumiwealth/lumibot](https://github.com/Lumiwealth/lumibot) | 2,102 | Multi-broker platform (12+ brokers) supporting stocks, options, futures, forex, crypto, and prediction markets. Offers real backtests and AI agents that can place trades. |
| [akfamily/akquant](https://github.com/akfamily/akquant) | 2,392 | High-performance Rust+Python quant framework for research, backtesting, and trading. Good for combining speed with Python ergonomics. |
| [ZENALC/algobot](https://github.com/ZENALC/algobot) | 947 | Crypto trading bot with GUI, simulation/backtesting, optimization, and live trading modes. |
| [idanya/algo-trader](https://github.com/idanya/algo-trader) | 869 | Modular automated trader with realtime trading, backtesting, and extensive support for custom strategies. |
| [TheFourGreatErrors/alpha-rptr](https://github.com/TheFourGreatErrors/alpha-rptr) | 702 | Python-based automated algorithmic trading bot for Binance Futures, Bybit, BitMEX, and FTX. |
| [diogomatoschaves/MyCryptoBot](https://github.com/diogomatoschaves/MyCryptoBot) | 141 | Open-source crypto trading platform focused on automating custom trading strategies with a clean architecture. |

---

## 3. Statistical Validation, AFML & Overfitting Detection (Lopez de Prado)

Critical for leakage prevention, realistic performance assessment, and guarding against overfitting. Directly relevant to the validation battery mentioned in your brief.

| Repository | Stars | Description |
|---|---|---|
| [eslazarev/purged-cross-validation](https://github.com/eslazarev/purged-cross-validation) | 38 | scikit-learn-compatible implementation of purging, embargo, Combinatorial Purged CV (CPCV), and Deflated Sharpe Ratio (DSR). Highly practical for time-series/financial ML. |
| [quantskills/skill-backtest-overfit](https://github.com/quantskills/skill-backtest-overfit) | 39 | Reference implementation covering DSR, Probability of Backtest Overfitting (PBO/CSCV), and purged/embargoed cross-validation. Excellent for building a validation battery. |
| [Aliipou/backtest-audit](https://github.com/Aliipou/backtest-audit) | 7 | Statistical backtest audit toolkit: DSR, PBO, and Monte Carlo permutation tests to detect multiple-testing/selection bias. |
| [anxxos/sp500-prediction-sentiment-xgboost](https://github.com/anxxos/sp500-prediction-sentiment-xgboost) | 23 | Implements Triple-Barrier Method (TBM) and Meta-Labeling with XGBoost on S&P500 sentiment data. Concrete example of AFML labeling in practice. |
| [sachahuberty/Portfolio-Optimization-Machine-Learning](https://github.com/sachahuberty/Portfolio-Optimization-Machine-Learning) | 16 | S&P 500 cross-sectional strategy using TBM + meta-labeling + purged CV. Explicitly leakage-aware with sector/beta neutralization and cost-aware backtesting. |
| [nkonts/barrier-method](https://github.com/nkonts/barrier-method) | 56 | Extensions and practical implementations of Lopez de Prado's Triple-Barrier Method. Useful for labeling design experiments. |
| [ITheClixs/crypto-return-predictability](https://github.com/ITheClixs/crypto-return-predictability) | 3 | Statistically rigorous out-of-sample martingale test (BTC/ETH/SOL). Includes Clark-West MSPE (fixing nested-model bias), Holm + Benjamini-Hochberg FDR/FWER control, stationary bootstrap, and DSR. One of the most careful public implementations seen. |
| [AhmedElkhateeb11/afml-multi-stock-pipeline](https://github.com/AhmedElkhateeb11/afml-multi-stock-pipeline) | 1 | End-to-end AFML pipeline: dollar bars, fractional differentiation, TBM, purged CV, meta-labeling, bet sizing, and backtesting. |
| [aurelien-gentile/crypto-meta-labeling-pipeline](https://github.com/aurelien-gentile/crypto-meta-labeling-pipeline) | 0 | AFML-style meta-labeling pipeline on Bitcoin (Advances in Financial ML). Covers dollar bars, permutation-tested features, TBM, uniqueness weights, purged-CV, calibration, and bet sizing. Matches the high-value items from your scan. |
| [landtml/purgedcv](https://github.com/landtml/purgedcv) | 2 | Minimal, sklearn-compatible CPCV with embargo. Includes formal no-leakage proof and independent empirical validation against ~98 years of market data. |
| [martex-dev/purged-cv](https://github.com/martex-dev/purged-cv) | 2 | Clean, minimal purged K-fold CV with embargo. Good for auditing/understanding implementation details. |

---

## 4. Walk-Forward, Optimization & Robustness

Tools for out-of-sample validation across time, hyperparameter robustness, and regime-aware testing.

| Repository | Stars | Description |
|---|---|---|
| [zhangsensen/etf-rotation-strategy](https://github.com/zhangsensen/etf-rotation-strategy) | 101 | A-share ETF rotation research/backtesting platform supporting walk-forward, vectorized, and event-driven validation workflows. |
| [Roboquant-AI/tradingview-optimizer](https://github.com/Roboquant-AI/tradingview-optimizer) | 57 | Free Chrome-based TradingView strategy optimizer with grid search, walk-forward analysis, and heatmaps. Bridges TV strategies with robust validation. |
| [warren618/AlphaForge](https://github.com/warren618/AlphaForge) | 37 | End-to-end factor-driven quant system for crypto perpetuals. Includes factor mining, statistical evaluation, combo search, and walk-forward backtesting. |
| [titouannwtt/freqtrade-ultimate](https://github.com/titouannwtt/freqtrade-ultimate) | 26 | Production-grade Freqtrade fork adding PlateauSampler hyperopt, walk-forward with CPCV, custom hyperopt losses, liquidation detection, and 32+ enhancements (Hyperliquid focus). |
| [shoemoney/shoemoneyx](https://github.com/shoemoney/shoemoneyx) | 25 | SMX paper-trading desk with backtest farm, walk-forward optimizer, built-in AI agent, and support for 110+ exchanges. |
| [nieledran/backtesting-engine](https://github.com/nieledran/backtesting-engine) | 18 | NautilusTrader-based engine for end-to-end quant research. Features market data validation, microstructure calibration, single-asset/stat-arb, walk-forward optimization, and portfolio-of-strategies backtesting. |
| [TonyMa1/walk-forward-backtester](https://github.com/TonyMa1/walk-forward-backtester) | 12 | Clean Python implementation of Walk-Forward Optimization (WFO) with Bayesian Optimization support. Easy to adapt to custom backtesters. |
| [zachisit/july-backtester](https://github.com/zachisit/july-backtester) | 10 | Full-featured US equity backtester with point-in-time/survivorship-free universes, Monte Carlo + block bootstrap, walk-forward analysis, regime heatmaps, PDF tearsheets, and ML-ready exports. |

---

## 5. RL, Automated Training & Agentic Research

Repositories oriented toward automated training loops, reinforcement learning, and agent-based strategy discovery.

| Repository | Stars | Description |
|---|---|---|
| [Yvictor/TradingGym](https://github.com/Yvictor/TradingGym) | 1,921 | OpenAI Gym-style trading environment for training RL agents or rule-based algos with integrated backtesting. Strong base for automated training pipelines. |
| [gaurav1086/dl-algo-trader](https://github.com/gaurav1086/dl-algo-trader) | 88 | Trains RL/DQN agents to make automated trading decisions in a simulated stochastic market environment. Good starting point for policy learning. |
| [mirror29/inalpha](https://github.com/mirror29/inalpha) | 43 | Open-source professional quant agent framework. Agents select factors, write strategies, and evolve them in a sandbox with machine approval on order paths (LLM not on order path). Audit-grade design. |
| [kimtth/agent-quant-stock-invest](https://github.com/kimtth/agent-quant-stock-invest) | 34 | Agent-based quant CLI providing real-time terminal dashboard and backtesting interface. Useful for automated research workflows. |
| [amin-sharifi-github/quant-rl-trading-agent](https://github.com/amin-sharifi-github/quant-rl-trading-agent) | 30 | End-to-end RL trading framework using PPO with self-attention, custom Gym environment, and advanced backtesting. Well-structured for automated training experiments. |

---

## 6. Additional Useful Libraries & Research Utilities

Smaller, pragmatic codebases useful for lifting specific components (options, portfolio, factor cleaning, data/indicators).

| Repository | Stars | Description |
|---|---|---|
| [goldspanlabs/optopsy](https://github.com/goldspanlabs/optopsy) | 1,487 | Nimble Python library for options research, strategy development, and backtesting. Useful if expanding into derivatives. |
| [santoshlite/EigenLedger](https://github.com/santoshlite/EigenLedger) | 1,084 | Open-source portfolio backtesting engine focused on simplicity and reproducibility for multi-asset portfolios. |
| [ArturSepp/QuantInvestStrats](https://github.com/ArturSepp/QuantInvestStrats) | 641 | Tools for performance analytics, portfolio backtesting, risk analysis, and factsheet/report generation. Great for reporting pipelines. |
| [eliasswu/AlphaPurify](https://github.com/eliasswu/AlphaPurify) | 586 | Extremely fast factor cleaning and backtesting library built on Polars. Excellent for scaling large factor universes. |
| [FLOX-Foundation/flox](https://github.com/FLOX-Foundation/flox) | 226 | AI-native framework for building trading systems with polyglot bindings. Flexible foundation for hybrid systems. |
| [eryk/squant](https://github.com/eryk/squant) | 195 | Scala-based quant toolbox providing A-share/FX data (Docker) and an efficient backtesting/trading framework. Useful if working in JVM ecosystem. |

---

**Selection note:** This list prioritizes substantive, reusable implementations (frameworks, validation/AFML, walk-forward, RL/training automation). Known clone-farm patterns and black-box repos with non-reproducible rules were excluded in line with the screening guidance.