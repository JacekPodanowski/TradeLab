# github-support-resistance-backtests
Searched: GitHub API (api.github.com) — search queries: "support resistance backtest forex", "support resistance backtest xauusd", "support resistance breakout gold", "S/R backtest forex", "swing high low backtest", "order block backtest forex", "fibonacci backtest forex", "donchian support resistance backtest". Result: 8 items with substance. Blocked or empty sites: johnp643/gold-sr-breakout-ea (README only), jasgin/backtrader-backtests (no cost model in StochasticSR, no published results).

## 1 · STRATEGY · kilogrampaliwa/support_resistance_strategy_analysis_datapart
**Rules:** Pivot high/low detection across multiple lookbacks (50/100/200/all bars) + price-frequency histograms → support/resistance levels. Three independent trend filters (linear regression slope on weighted close, quadratic regression, candlestick pattern scoring) each output UP/DOWN/NEUTRAL. Entry: at candle close when direction ≠ NEUTRAL. TP/SL: 3rd S/R level above/below current price (configurable per timeframe). H1 settings: back_window=336 bars (14d), pivot_window=48, strong_freq_bin=0.00015, strong_thresh=1, simple_freq_bin=0.0005, simple_thresh=5, merge_margin=0.002. D1 settings: back_window=365, pivot_window=61, strong_bin=0.002, simple_bin=0.003, merge_margin=0.01. Fallback: percentage-based (1% per level index). Max hold: 7 days. Both LONG and SHORT evaluated every candle.
**Source:** kilogrampaliwa, "Support & Resistance Strategy Analysis", https://github.com/kilogrampaliwa/support_resistance_strategy_analysis_datapart (MIT licence)
**Evidence:** Bachelor thesis project. Pipeline runs on 6 forex pairs (EURUSD, GBPUSD, etc.) at H1 and D1. No published aggregate metrics (win rate, PF, expectancy, trade count, period) in repo; DB schema stores per-candle outcomes for SQL analysis. Cost model: **none** (no spread/commission/swap/slippage in code). Fill assumption: signal on bar close, fill at next bar open not implemented.
**Critique:** No cost model → edge likely vanishes after spread+commission. Same-bar SL/TP resolution not defined (code scans future high/low; if both hit same bar, SL prioritised — good). No out-of-sample split shown. 7-day max hold caps winners. Fallback to percent levels when S/R missing inflates trade count.
**Survives costs?** No — no cost model at all. Spread on major FX pairs ~0.5–1 pip; TP/SL at 3rd S/R level often < 10 pips on H1 → most trades would be negative expectancy after costs.
**Next step:** Add realistic round-trip cost model (spread + commission + slippage per pair). Run walk-forward with embargo. Report PF, expectancy, Sharpe per pair and combined. Test whether direction agreement (2/3 or 3/3 methods) improves edge.

## 2 · STRATEGY · sameepkulkarni/liquidity-hunt-and-run
**Rules:** Swing high/low detection via centered rolling window (window=2×lag+1). Liquidity grab: price breaks swing low (bearish grab) or swing high (bullish grab). Entry: next M15 candle after grab — bullish engulfing for longs (after bearish grab), bearish engulfing for shorts (after bullish grab). SL: engulfing candle extreme (low for long, high for short). Exit: SL hit, or opposite signal reverses position (no fixed TP). Lag and window params swept: lag 1–12, window 1–8 (centered half-window). Gold (XAUUSD) M15 data.
**Source:** sameepkulkarni, "Liquidity Hunt and Run", https://github.com/sameepkulkarni/liquidity-hunt-and-run (no licence declared)
**Evidence:** Backtest results CSV (Summary/Backtesting_results_without_scaling.csv) — 39,244 rows of parameter combinations. Best config (lag=1, window=1): 32,067 trades, 43.6% win rate, net PnL 38,257 points, profit factor ~7.8, Sharpe-like 0.88, max DD 24.5 pts, expectancy 1.19 pts/trade. Period: unknown (data file gold.csv 11 MB, likely multi-year M15). Cost model: **none** — no spread, commission, swap, or slippage. Fill: entry at open of signal candle, SL/TP checked intrabar via high/low (same-bar resolution: SL prioritised if both hit).
**Critique:** No cost model → results inflated. Gold spread ~$0.30–0.50 (3–5 pts); commission ~$0.70–1.00 RT per lot. Average win ~7 pts, avg loss ~3 pts — most profits < 10 pts, so costs consume >30% of gross. No OOS split, no walk-forward. Parameter sweep over 100+ combos with no multiple-testing correction. Same-bar SL/TP resolution conservative (SL first). Reversal exit (no TP) means winners cut short.
**Survives costs?** Unlikely — avg win ~7 pts, gold RT cost ~10–15 pts on many brokers. Would need raw spread < 0.5 pip + commission < $0.50/lot to survive.
**Next step:** Apply realistic gold cost model (spread 0.3–0.5 pip, commission $0.70 RT, slippage 0.5 pt). Re-run best params on OOS period (e.g., 2023–2024). Test fixed TP (1:2 or 1:3) vs reversal exit.

## 3 · STRATEGY · Sahil-Maurya-19/XAUUSD_EMA_BACKTEST
**Rules:** XAUUSD 5m. EMA(9) / EMA(21) crossover for trend. Supply/demand zones: rolling 20-bar high/low (supply/demand). Entry: bullish EMA cross + price near demand zone (low ≤ demand × 1.001) → long; bearish cross + near supply (high ≥ supply × 0.999) → short. SL: just outside zone (buffer 0.05%). TP: fixed 1:2 R:R. One trade at a time.
**Source:** Sahil-Maurya-19, "XAUUSD EMA Backtest with Supply/Demand", https://github.com/Sahil-Maurya-19/XAUUSD_EMA_BACKTEST (no licence declared)
**Evidence:** Single script, runs on included xauusd_5m_clean.csv (4.2 MB). No published trade count, period, win rate, PF, or net PnL in repo. Cost model: **none** — simulate_trades uses raw high/low for SL/TP, no spread/commission. Fill: entry at signal candle close.
**Critique:** No results published — cannot verify. No cost model. 5m gold spread often 0.3–0.5 pip; 20-bar zone ~$5–10 range; 1:2 target ~$10–20; costs ~$10–15 RT → edge doubtful. Single pair, single timeframe, no OOS.
**Survives costs?** Unknown — no numbers. Structure suggests marginal after costs.
**Next step:** Run on 2+ years 5m gold data with realistic costs. Report trade count, win rate, PF, expectancy, max DD. Test zone width filter (only trade if zone > 4× RT cost).

## 4 · STRATEGY · jasgin/backtrader-backtests — StochasticSR
**Rules:** EURUSD H1. Stochastic(14,3,3): short when %D crosses down through 80, long when crosses up through 20. SL: dual — max loss 0.002 (20 pips) OR Donchian channel (period=14) high/low as trailing SR stop (OCO). Exit: long closes when %D ≥ 70, short when %D ≤ 30. Fixed size 10k units.
**Source:** jasgin, "Stochastic with Support/Resistance", https://github.com/jasgin/backtrader-backtests (MIT licence)
**Evidence:** Code only. No backtest results file, no trade count, no period, no metrics. Commission set to 0 in run.py. Fill: backtrader default (next bar open).
**Critique:** No published results — cannot evaluate. No cost model in run (commission=0). Donchian SL is a real SR stop but max-pip stop dominates (20 pips vs typical Donchian width). Stochastic mean-reversion on H1 EURUSD known to have low win rate (~35–40%).
**Survives costs?** Unknown — no evidence.
**Next step:** Run 5+ years H1 EURUSD with spread 0.8 pip + commission $7 RT/lot. Report metrics.

## 5 · STRATEGY · NadirAliOfficial/price-trap-backtester
**Rules:** "Price Trap" — H1 range detection (12-bar lookback, 20–30 pip range, ≥60% candles inside, touches both extremes). Breakout: H1 candle body closes outside range. M15 confirmation: engulfing candle in breakout direction (min 3 pip body, engulfs prior). Entry: Fibonacci 61.8% retrace of engulfing body. SL: 78.6% extension beyond body. Dual target: TP1 at 2R, TP2 at 4R (second lot moves to BE after TP1). Max 5 concurrent setups. Session filter: 07:00–21:00 UTC. Optional D1 trend filter (EMA50). Pairs: 13 FX majors/crosses. Period: 2023-01-01 to 2024-12-31.
**Source:** NadirAliOfficial, "Price Trap Backtester", https://github.com/NadirAliOfficial/price-trap-backtester (no licence declared)
**Evidence:** Backtester code + CSV data for 13 pairs H1/M15/D1. Report script outputs win rate, total RR, avg RR/trade, per-pair RR. No published aggregate numbers in repo (CSV results not committed). Cost model: **none** — simulate_trade uses raw high/low, no spread/commission. Fill: limit entry at fibo level (waits for price to touch), SL/TP intrabar.
**Critique:** No results published — must run to verify. No cost model. Fibonacci entry at 61.8% means waiting for pullback; limit fill may miss. 2R+4R targets ambitious for range-breakout follow-through. Session filter excludes Asian range (good). D1 trend filter reduces trades but may improve quality.
**Survives costs?** Unknown — need to run with costs. Typical FX spread 0.5–1.5 pip; SL ~engulfing body × 0.786 (often 10–20 pips); TP1 2R (20–40 pips). Costs ~1–2 pip RT → may survive if win rate > 40%.
**Next step:** Run full backtest with per-pair spread/commission. Report combined and per-pair metrics. Test D1 filter vs no-filter. Add slippage on limit entry (entry at next open + spread).

## 6 · LEAD · kilogrampaliwa/support_resistance_strategy_oneday_standalone
**Rules:** Same S/R detection and direction methods as #1, but standalone (no DB, single CSV). Per-candle: detect levels → guess direction → set TP/SL at 3rd level → scan forward for hit. Config identical.
**Source:** kilogrampaliwa, https://github.com/kilogrampaliwa/support_resistance_strategy_oneday_standalone (no licence)
**Evidence:** No results published. Same codebase as #1, lighter deployment.
**Critique:** Same as #1 — no cost model, no results.
**Survives costs?** No.
**Next step:** Same as #1.

## 7 · NOT-TO-TRADE · jayadevrana/pinescript-range-breakout-*-strategy (4 repos)
**Rules:** TradingView Pine Script strategies mixing RSI, breakout, trend, S/R. No backtest code, no results, no cost model. Licence: "Other" (NOASSERTION) — likely not open source.
**Source:** jayadevrana, multiple repos (e.g., pinescript-range-breakout-for-long-strategy)
**Evidence:** None — descriptions only.
**Critique:** AI-generated clone farm pattern (same owner, similar descriptions, no substance). Skip.
**Survives costs?** N/A.

## 8 · NOT-TO-TRADE · tanishkkumar466/supplyanddemandrahulclient
**Rules:** XAUUSD MMA indicator (Pine v6) — supply/demand zones from pivot high/low + ATR(14) width. Retest entry: price must fully leave zone then re-enter. Trend filter: swing structure match.
**Source:** tanishkkumar466, https://github.com/tanishkkumar466/supplyanddemandrahulclient (no licence)
**Evidence:** Description only — no backtest results, no Python backtester, no cost model.
**Critique:** Pine script only, no testable Python code, no published metrics.
**Survives costs?** Unknown.

## Good places for future searches
- https://github.com/kilogrampaliwa/support_resistance_strategy_analysis_datapart — full S/R pipeline with per-candle DB, good engineering (timezone inference, data QC), but no cost model or published results
- https://github.com/sameepkulkarni/liquidity-hunt-and-run — gold M15 liquidity-grab + engulfing, large parameter sweep with MAE/MFE, results CSV published, but no cost model
- https://github.com/NadirAliOfficial/price-trap-backtester — detailed range-breakout + fibo entry + dual-target, 13 pairs, 2yr data included, MQL5 EA provided, but no cost model in Python backtester
- https://github.com/giovannibrusco/nq-intraday-breakout — (from known.md) bias audit showing fill convention alone = −15.7% PnL; best practice reference for cost-aware backtesting
- https://github.com/sam-bateman/trading-orb — (from known.md) 10y, 4,292 trades, PF 1.31, Sharpe 2.47, costs $0.03/sh RT, relative-volume gate — methodology for cost-gated ORB
- https://github.com/anas1412/orb-backtest-script — (from known.md) M1 XAUUSD, UTC offset detection, same-bar SL+TP resolved as loss, cost model disabled by default
- https://github.com/n30dyn4m1c/gold-pro-scalper — (from known.md) XAUUSD M1 exact match, cost gate: trade only when StdDev ≥ 3× and target ≥ 4× RT cost