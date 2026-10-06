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

(none yet; taking: the placebo method, audit A-26, built 2026-10-06; the repos below decide once its jobs answer)

## Under research

Lifted from the owner's GitHub scan (research/inbox/free/github-search-results-report.md, 2026-10-05).
Topic ids in brackets; ★ = expected most useful, read first when the answer comes back.

**Validation and overfitting** (audit A-26, PLAN.md improvements 1-2, direction 7)
- ★ eslazarev/purged-cross-validation (MIT), landtml/purgedcv (MIT) · reviewed 2026-10-06 → **taking**: CPCV for the evolver (audit A-27, TODO.md); martex-dev/purged-cv · dropped (PurgedKFold only, the two above cover it)
- quantskills/skill-backtest-overfit (GPL-3.0) · reviewed 2026-10-06 → method only: DSR, PBO (we have both in the holdout exam), the Harvey-Liu haircut and MinTRL (not yet: audit A-27's next step)
- Aliipou/backtest-audit (no licence on GitHub, the agent said MIT) · reviewed 2026-10-06 → method only: its permutation test became our placebo (A-26, built our own way)
- AhmedElkhateeb11/afml-multi-stock-pipeline (no licence) · reviewed 2026-10-06 → an idea: meta-labelling as a filter (IDEAS.md, ideas for later); nkonts/barrier-method, aurelien-gentile/crypto-meta-labeling-pipeline · dropped (no results, no costs); ITheClixs/crypto-return-predictability (MIT) · a negative result (daily crypto ML loses after costs; its validation battery = what we already run)
- Placebo and plateau code (topic github-placebo-and-plateau-code, reviewed 2026-10-06): CyberTraderX/overfit-detector (MIT) → taking the plateau score (A-27); falsify-quant/falsify (AGPL), Joevue123/parameter-sensitivity-overfitting-auditor, strix-systems/permutation-testing-tutorial (no licence), Sarru991/backtest-audit-toolkit (all rights reserved) → methods only (A-26 built, A-27)

**Fills and costs** (audit A-02, A-24, A-25)
- mementum/backtrader, cloudQuant/backtrader (GPL-3.0) · reviewed 2026-10-06 → nothing new: next-open fills, gap-aware stops and swaps are ours already (A-01, A-24); dropped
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

**Strategy repos** (topics github-gold-fx-intraday-repos, github-support-resistance-backtests, reviewed 2026-10-06)
- JuliusScheuerer/tsmom-backtest (MIT) · **taking** → strategy xauusd_london_continuation (backfill)
- wa2s95/goldlab, hoangduong6210/Independent-Backtest-Audits (MIT), ilahuerta-IA/backtrader-pullback-window-usdjpy (MIT) · negative results: gold M15-H4 families fail the deflated Sharpe; a 6-month start shift moves PF 44% (we already require 5Y and 10Y to agree); dropped
- eamonnkennedy93-blip/GoldEA (no licence) · sweep-and-reclaim with a naive-entry control, no costs: our ny_sweep_london_range_reversal formation tests the core; dropped
- S/R repos (kilogrampaliwa x2, sameepkulkarni, Sahil-Maurya-19, jasgin, NadirAliOfficial, jayadevrana, tanishkkumar466) · none with a cost model and a published result; dropped
- S/R detectors (pablobrocal/pkg-support-resistance MIT, fortunato/pymarket-structure MIT, ednunezg/pytrendline MIT, Reed-Schimmel/support_resistance_finder) · ideas for detectors v2 (T-56: a close-confirmed break, flip and expiry; a double-touch strength score); not taken yet

**Reviewed earlier** (the first scan, 2026-10-05; leads under test, not proven)
- giovannibrusco/nq-intraday-breakout, zarattini-2023-orb-qqq, nas-orb-backtester · reviewed → nas100_orb_retrace
  and index_orb filter candidates (backfill running)
- LiquiditySweep · reviewed → a formation candidate (NY sweeps London's low)

## Dropped

(one line each: date · repo · why)
