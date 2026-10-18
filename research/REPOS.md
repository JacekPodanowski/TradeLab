# REPOS.md: the GitHub repos we research and the ones we trust

GitHub repos are our top research source (PLAN.md direction 0, owner 2026-10-05). This file is the register:
every repo we look at has one line here, from the first scan to its verdict. `research/SOURCES.md` stays the
raw log of places the agents found; this file holds the decisions.

## How a repo moves

1. **queued** · a free agent scans it (its topic in `research/topics.yaml`; the result lands in
   `research/inbox/free/<topic id>.md`, each repo answered in the same short form: licence, verdict, the file).
2. **reviewed** · the Executor read the agent's answer. Verdict `nothing` → **dropped** (one line, below).
   Verdict `take` or `maybe` → the Executor opens the repo itself (only the files the answer names) and decides.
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

**Validation and overfitting** (audit A-26, A-27, A-28, PLAN.md improvements 1-2, direction 7)
- ★ eslazarev/purged-cross-validation · reviewed 2026-10-06 → **take** (MIT, checked): `src/purgedcv/_cpcv.py`
  (combinatorial purged CV + `_paths.py` path rebuild), `_metrics.py` (PSR, DSR, MinTRL, `effective_n_trials`),
  `_pbo.py`; the reference for the evolver's CPCV (A-28) and an effective trial count for our DSR
- landtml/purgedcv · reviewed 2026-10-06 → take-lite (MIT): CPCV only, `_splitter.py` `_train_mask` (purge +
  embargo anchored at the label end); second reference for A-28
- quantskills/skill-backtest-overfit · reviewed 2026-10-06 → method only (GPL-3.0): DSR, PBO (CSCV 16 blocks),
  Harvey-Liu haircut Sharpe, MinTRL; we have DSR, PBO and BH already; the haircut/MinTRL are the only new parts
- nkonts/barrier-method, AhmedElkhateeb11/afml-multi-stock-pipeline, aurelien-gentile/crypto-meta-labeling-pipeline
  (no licence: methods only), ITheClixs/crypto-return-predictability (MIT) · reviewed 2026-10-06 → nothing for us
  now (daily stock/crypto ML; a vol-scaled ±k·ATR exit for the ORB families is the one idea, see the inbox note)
- ★ CyberTraderX/overfit-detector · reviewed 2026-10-06 → **take** (MIT, checked): `params.py`
  `parameter_stability` (plateau: neighbours within 1.5 grid steps, ratio ≥ 0.7), `montecarlo.py` (White's
  Reality Check with a stationary bootstrap, trade-order permutation); for the evolver (A-27)
- falsify-quant/falsify (AGPL-3.0), strix-systems/permutation-testing-tutorial (no licence),
  Joevue123/parameter-sensitivity-overfitting-auditor (no licence), Sarru991/backtest-audit-toolkit (all rights
  reserved) · reviewed 2026-10-06 → **methods only** for A-26/A-27: search-on-noise (rerun the whole sweep on
  shuffled prices), the OHLC-shape bar shuffle, IS/OOS Spearman rank gate, count-matched random-entry baseline
- charbelkassab/pyrite (MIT, Go) · found 2026-10-06 → maybe: a null-strategy distribution and CPCV per run
  (`cmd/pyrite/audit.go`, `cpcv.go`); read only if A-26's design needs a second reference

- AhmedElkhateeb11/afml-multi-stock-pipeline (no licence): meta-labelling as a filter is an idea for later (IDEAS.md)
- Aliipou/backtest-audit (no licence on GitHub, the agent said MIT) · its permutation test can't fail (dropped.jsonl);
  our own random-direction placebo was built instead (A-26, done 2026-10-06)

**Fills and costs** (audit A-02, A-24, A-25)
- mementum/backtrader, cloudQuant/backtrader (GPL-3.0) · reviewed 2026-10-06 → nothing new: next-open fills, gap-aware stops and swaps are ours already (A-01, A-24); dropped
- kernc/backtesting.py (AGPL-3.0) · reviewed 2026-10-06 → nothing new: next-open fills, stop before target when one bar
  touches both, a gapped stop at the open are ours already (backtest/fills.py); dropped
- quantopian/zipline, quarkfin/qf-lib · reviewed 2026-10-06 → nothing for us: volume-share and square-root impact
  slippage are for size that moves a market, not our CFD lots; dropped

**Search and robustness** (the evolver, direction 7)
- nieledran/backtesting-engine · reviewed 2026-10-06 → maybe (licence to check): purged walk-forward folds with a PASS
  rule (≥ 3 profitable OOS folds, 2 in a row, median degradation > −40%, mean DSR > 0.6): a reference for T-59 (A-28)
- TonyMa1/walk-forward-backtester, zachisit/july-backtester, warren618/AlphaForge · reviewed 2026-10-06 → nothing
  beyond A-28's references (no costed OOS results); dropped
- freqtrade lookahead-analysis (GPL-3.0), titouannwtt/freqtrade-ultimate, shoemoney/shoemoneyx · reviewed 2026-10-06 →
  methods only: a whole-strategy lookahead check (recompute each signal on data cut at its bar: audit A-30), the
  never-reset trial count (ours: the evidence ledger, A-11), an IS/OOS rank check (T-58)
- Roboquant-AI/tradingview-optimizer, zhangsensen/etf-rotation-strategy · reviewed 2026-10-06 → nothing new (rolling
  windows and a shuffle placebo: A-28, A-26); dropped

**Live and backtest parity** (the Trader ↔ Lab mirror test)
- barter-rs/barter-rs, Lumiwealth/lumibot, blankly-finance/blankly, coding-kitties/investing-algorithm-framework,
  Drakkar-Software/OctoBot · reviewed 2026-10-06 → nothing to take: our Trader and backtester already run one
  engine (strategy/engine.py, one reading of stops and fills); dropped

**Strategies and analytics**
- ArturSepp/QuantInvestStrats (MIT; TrendFollowingSystems GPL-3.0) · reviewed 2026-10-06 → maybe: an EWM, vol-scaled
  trend signal (long 250 / short 20 days) is tsmom_12m's next version if its 10Y holds (84 futures, net Sharpe
  0.47-0.55, no CFD costs); its bear-quarter Sharpe is the check for K-trends-005
- santoshlite/EigenLedger, eliasswu/AlphaPurify, eryk/squant, FLOX-Foundation/flox, cinar/indicator,
  cinar/indicatorts, goldspanlabs/optopsy · reviewed 2026-10-06 → nothing we need now (metrics and indicators no
  strategy asks for; cross-sectional factor tests); dropped

**Quick scans** (low expectation: a validation tool or a costed result on our symbols, else dropped)
- OpenByteInc/QuantDinger, Superalgos/Superalgos, chrisleekr/binance-trading-bot, diogomatoschaves/MyCryptoBot,
  TheFourGreatErrors/alpha-rptr, ZENALC/algobot, idanya/algo-trader, 51bitquant/howtrader, constverum/Quantdom ·
  reviewed 2026-10-06 → nothing (no validation tool, no costed result on our symbols); dropped
- ricequant/rqalpha, fasiondog/hikyuu, zvtvz/zvt, akfamily/akquant, itriones/AI-Quant-Framework,
  YuminQuant/YuminQuant · reviewed 2026-10-06 → nothing (A-share cost rules; next-open fills we have); dropped
- Yvictor/TradingGym, gaurav1086/dl-algo-trader, amin-sharifi-github/quant-rl-trading-agent,
  kimtth/agent-quant-stock-invest, mirror29/inalpha, anxxos/sp500-prediction-sentiment-xgboost,
  sachahuberty/Portfolio-Optimization-Machine-Learning · reviewed 2026-10-06 → nothing to trade; mirror29/inalpha and
  sachahuberty (`cpcv_pipeline.py`) are extra CPCV references for T-59 (licences to check); the rest dropped

**Strategy and S/R repos** (reviewed 2026-10-06; leads to test on our data, never their numbers)
- JuliusScheuerer/tsmom-backtest · reviewed → **take the rule** (MIT, results files checked): session
  continuation on M1 (XAUUSD London +27% at their high fee, 1,860 trades, Sharpe 0.36; Asian and US lose):
  a formation candidate
- eamonnkennedy93-blip/GoldEA · reviewed → method only (no licence): sweep-and-reclaim of session levels on
  XAUUSD M15 vs a naive-entry control (PF 1.30 vs 1.09 on 183 OOS trades, no costs): folds into the
  pwh_pwl_sweep / pdh_pdl sweep formations
- ilahuerta-IA/backtrader-pullback-window-usdjpy (MIT) · reviewed → a lesson, not a strategy: moving the start
  date 6 months moved PF 2.04 → 1.15 (zero costs); supports A-29 (two start windows)
- hoangduong6210/Independent-Backtest-Audits-… (MIT) · reviewed → the audit order (costs deducted first, then
  sizing, then statistics) and the "costs computed but never deducted" check
- fortunato/pymarket-structure, ednunezg/pytrendline, pablobrocal/pkg-support-resistance (MIT),
  laclance/go-sr (Apache-2.0) · reviewed → maybe: level-detection references for sr_levels (double rule within
  0.3 ATR, no-lookahead S/R); capitafix/Price-Action-Zones-Indicator is GPL-3.0 (method only)
- JuliusScheuerer/tsmom-backtest (MIT) · **taking** → strategy xauusd_london_continuation (owner session, backfill) and
  formation xauusd_london_session_continuation (Executor) test the same lead
- S/R detectors (pablobrocal/pkg-support-resistance MIT, fortunato/pymarket-structure MIT, ednunezg/pytrendline MIT, Reed-Schimmel/support_resistance_finder) · ideas for detectors v2 (T-56: a close-confirmed break, flip and expiry; a double-touch strength score); not taken yet

**Reviewed earlier** (the first scan, 2026-10-05; leads under test, not proven)
- giovannibrusco/nq-intraday-breakout, zarattini-2023-orb-qqq, nas-orb-backtester · reviewed → nas100_orb_retrace
  and index_orb filter candidates (backfill running)
- LiquiditySweep · reviewed → a formation candidate (NY sweeps London's low)

## Dropped

(one line each: date · repo · why)
- 2026-10-06 · martex-dev/purged-cv (MIT) · a minimal purged K-fold only; eslazarev and landtml cover it
- 2026-10-06 · Aliipou/backtest-audit (MIT in pyproject, no LICENSE file) · its "Monte Carlo permutation test"
  shuffles the return order, which leaves the mean and std (so the Sharpe) unchanged: useless as a placebo;
  DSR/PBO we already have
- 2026-10-06 · mementum/backtrader, cloudQuant/backtrader (GPL-3.0) · our backtester already fills market orders
  at the next open, a gapped-through stop at the open and charges swaps (A-24); nothing new
- 2026-10-06 · wa2s95/goldlab (no licence) · negative result only: gold donchian/fib/pullback/meanrev on M15-H4
  fail DSR after 342 trials; nothing to build
- 2026-10-06 · kilogrampaliwa/support_resistance_strategy_* (no licence), sameepkulkarni/liquidity-hunt-and-run,
  Sahil-Maurya-19/XAUUSD_EMA_BACKTEST, NadirAliOfficial/price-trap-backtester (no licence), jasgin/backtrader-backtests
  (MIT) · S/R strategies with no cost model and no or implausible published results (PF 7.8 in raw points)
- 2026-10-06 · Reed-Schimmel/support_resistance_finder (no licence) · fractal(2,2) + mean-range merge; ours is
  stronger (0.25 ATR zones)
