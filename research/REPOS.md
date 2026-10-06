# REPOS.md: the GitHub repos we research and the ones we trust

GitHub repos are our top research source (PLAN.md direction 0, owner 2026-10-05). This file is the register:
every repo we look at has one line here, from the first scan to its verdict. `research/SOURCES.md` stays the
raw log of places the agents found; this file holds the decisions.

## How a repo moves

1. **queued** · a free agent scans it (its topic in `research/topics.yaml`; the result lands in
   `research/inbox/free/<topic id>.md`, each repo answered in the same short form: licence, verdict, the file).
2. **reviewed** · the Manager read the agent's answer. Verdict `nothing` → **dropped** (one line, below).
   Verdict `take` or `maybe` → the Manager opens the repo itself (only the files the answer names) and decides.
3. **taking** · something from it is being built into our app (a TOOLS_AUDIT item, a PLAN.md improvement, a
   formation or strategy). Licence first: MIT/BSD/Apache may be adapted with credit in the code; GPL/AGPL,
   paid or "no AI" → describe the method and write our own.
4. **proven source** · what we took passed our own tests (the tool's tests and a re-run that changed or
   confirmed a result, or a strategy idea that passed the backfill). Its next updates are worth a look; list
   it under Proven with what we took and the commit. A repo's own numbers never prove it: our tests decide.

## Proven sources

(none yet)

## Under research

Lifted from the owner's GitHub scan (research/inbox/free/github-search-results-report.md, 2026-10-05).
Topic ids in brackets; ★ = expected most useful, read first when the answer comes back.

**Validation and overfitting** (audit A-26, PLAN.md improvements 1-2, direction 7)
- ★ eslazarev/purged-cross-validation, landtml/purgedcv, martex-dev/purged-cv · queued (repo-purged-cv)
- ★ quantskills/skill-backtest-overfit · queued (repo-backtest-overfit)
- ★ Aliipou/backtest-audit · queued (repo-backtest-audit)
- nkonts/barrier-method, AhmedElkhateeb11/afml-multi-stock-pipeline, aurelien-gentile/crypto-meta-labeling-pipeline,
  ITheClixs/crypto-return-predictability · queued (repo-triple-barrier-meta-labeling)

**Fills and costs** (audit A-02, A-24, A-25)
- ★ mementum/backtrader, cloudQuant/backtrader · queued (repo-backtrader-broker-model)
- ★ kernc/backtesting.py · queued (repo-backtestingpy-fills-optimize)
- quantopian/zipline, quarkfin/qf-lib · queued (repo-zipline-qflib-cost-models)

**Search and robustness** (the evolver, direction 7)
- TonyMa1/walk-forward-backtester, nieledran/backtesting-engine, zachisit/july-backtester, warren618/AlphaForge ·
  queued (repo-walk-forward-engines)
- ★ titouannwtt/freqtrade-ultimate, Roboquant-AI/tradingview-optimizer, shoemoney/shoemoneyx,
  zhangsensen/etf-rotation-strategy · queued (repo-optimizers-robustness)

**Live and backtest parity** (the Trader ↔ Lab mirror test)
- barter-rs/barter-rs, Lumiwealth/lumibot, blankly-finance/blankly, coding-kitties/investing-algorithm-framework,
  Drakkar-Software/OctoBot · queued (repo-live-backtest-parity)

**Strategies and analytics**
- ArturSepp/QuantInvestStrats · queued (repo-quantinveststrats-trend; knowledge rules K-trends-001/005, K-algo-006)
- santoshlite/EigenLedger, eliasswu/AlphaPurify, eryk/squant, FLOX-Foundation/flox, cinar/indicator,
  cinar/indicatorts, goldspanlabs/optopsy · queued (repo-analytics-indicators)

**Quick scans** (low expectation: a validation tool or a costed result on our symbols, else dropped)
- OpenByteInc/QuantDinger, Superalgos/Superalgos, chrisleekr/binance-trading-bot, diogomatoschaves/MyCryptoBot,
  TheFourGreatErrors/alpha-rptr, ZENALC/algobot, idanya/algo-trader, 51bitquant/howtrader, constverum/Quantdom ·
  queued (repo-trading-platforms-scan)
- ricequant/rqalpha, fasiondog/hikyuu, zvtvz/zvt, akfamily/akquant, itriones/AI-Quant-Framework,
  YuminQuant/YuminQuant · queued (repo-china-frameworks-scan)
- Yvictor/TradingGym, gaurav1086/dl-algo-trader, amin-sharifi-github/quant-rl-trading-agent,
  kimtth/agent-quant-stock-invest, mirror29/inalpha, anxxos/sp500-prediction-sentiment-xgboost,
  sachahuberty/Portfolio-Optimization-Machine-Learning · queued (repo-ml-rl-scan)

**Reviewed earlier** (the first scan, 2026-10-05; leads under test, not proven)
- giovannibrusco/nq-intraday-breakout, zarattini-2023-orb-qqq, nas-orb-backtester · reviewed → nas100_orb_retrace
  and index_orb filter candidates (backfill running)
- LiquiditySweep · reviewed → a formation candidate (NY sweeps London's low)

## Dropped

(one line each: date · repo · why)
