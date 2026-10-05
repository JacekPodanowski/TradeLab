# github-session-open-repos
Searched: GitHub search (ORB / London breakout / gold ORB / WTI session) + REST API trees, READMEs, source files. Result: 5 items. Blocked or empty sites: s4g4cr/nq-or-backtest (404), 2d2f/ORB_backtest (404) — search excerpts only, repos do not exist; no 403s, no rate-limit hit.

## 1 · STRATEGY · NQ ORB retrace into volume-profile level (dws-data)
**Rules:** NQ E-mini, 1m. OR 09:30–09:45 ET; VAH/POC/VAL from OR bars. Entry: 1m close beyond OR extreme + threshold, then retrace touch of VP level inside range; stop at OR extreme; target beyond OR extreme; EOD force-close + entry cutoff; 1% risk/trade, compounding from $100k. Long/short variants.
**Source:** dws-data/nas-orb-backtester, https://github.com/dws-data/nas-orb-backtester — licence unknown (no LICENSE in tree). Numbers from README table, produced by `backtest/engine.py` + `strategies/orb_retrace.py` (charts in `public_charts/`).
**Evidence:** NQ.v.0 continuous (Databento, not included), 2021–2026, filtered: long 198 trades WR 42.9% exp +0.417R (+13.8 R/yr); short 80 trades WR 42.5% exp +0.558R (+7.4 R/yr); 278 combined (+21.2 R/yr). Costs: unknown (R-based, no commission/spread seen in `engine.py`). No OOS split, no placebo/slippage-sweep stated. Engine notes: target cannot fire on entry bar (only stop), MFE/MAE in R, day context pre-computed, ET-day grouping.
**Critique:** R-expectancy hides spread/commission/swap; no committed trade CSV (only PNGs); data paid/not included so not reproducible here; no multiple-testing count; Sharpe/DD not given.
**Survives costs?** Unknown — 0.4–0.5R expectancy could survive NQ costs if real, but costs are unmodelled so treat as hypothesis.
**Next step:** Re-implement OR-retrace-to-VP-level on our NAS100 M1 with next-bar-open fill, spread+commission+swap, same-bar-SL-wins rule; test long/short separately.

## 2 · STRATEGY · ES 15-min ORB with fixed/dynamic SL-TP grids (Wojtek0110)
**Rules:** ES E-mini, 1m, America/New_York. OR 09:30–09:44; signal window 09:45–10:59; first close beyond OR high/low; 1 trade/day; entry at open of first bar ≥ signal+1min. Fixed (sl/tp points) or dynamic (risk = OR size × orb_ratio, reward = risk × rr) modes; TP/SL checked per bar; EOD flat; same-bar TP+SL = stop-loss; optional breakeven move; optional premarket (03:00–09:29) filter: all / trend_aligned / range_only. Roll: most-liquid-contract per day (`src/continuous_contract.py`), no back-adjust (intraday flat).
**Source:** Wojtek0110/opening_range_breakout_backtest, https://github.com/Wojtek0110/opening_range_breakout_backtest — licence unknown. Rules from `docs/orb_rules.md`; engine `src/orb_strategy.py`; numbers in `outputs/sample_results/*.csv` (e.g. `orb_selected_strategy_performance_summary.csv`).
**Evidence:** Sample/synthetic ES 1m (`data/sample/synthetic_es_1m_sample.csv`) + parameter grids (fixed SL/TP, BE threshold, dynamic OR-ratio RR). Costs: explicitly NOT included (no commission/slippage/market impact). No live/OOS; grid search = overfit risk.
**Critique:** Synthetic data = not tradeable evidence; grids without deflated-Sharpe/multiple-testing correction; metric definitions in `src/metrics.py` (check daily vs trade-PnL Sharpe before quoting).
**Survives costs?** No read on real edge — value is engineering, not the numbers.
**Next step:** Lift the conventions only: next-bar-open entry, same-bar-SL-worst-case, OR-completeness day filter, volume-based continuous-contract select, premarket trend_aligned as a filter to test on NAS100/XTIUSD.

## 3 · STRATEGY · Tokyo-range London breakout, GBPUSD (YixunQuan)
**Rules:** GBPUSD M5 (MT5 demo export, GMT+8). Tokyo range 08:00–16:00 high/low (code: `8 <= hour < 16`, ≥90 bars else skip day); at ORDER_TIME place BuyStop @ high + SellStop @ low (size = 95% cash/close); first fill cancels other; conflicting next-day direction closes position; trail: once +TRAIL_TRIGGER_PIPS in favour, SL → entry ± TRAIL_START_PIPS then tracks (see `strategy.py:manage_trailing_stop`); `config.py` holds ORDER_TIME + trail pips.
**Source:** YixunQuan/London-Breakout, https://github.com/YixunQuan/London-Breakout — MIT (per search excerpt; LICENSE present). Numbers from `trades_result.csv`, produced by `backtest.py` + `strategy.py` + `config.py`.
**Evidence:** 2 months MT5 M5 GBPUSD, 34 trades, WR 64.71%, avg win 451.19 / avg loss 505.89, PF 0.89, final 102,865 on 100,000. Costs: unknown (no commission/spread line in `strategy.py`; backtrader defaults). No OOS/placebo/slippage-sweep. Author notes >80% WR only "in favourable conditions", DD can eat 30 wins.
**Critique:** Tiny losing sample (PF<1); 95%-cash sizing; trail math nonstandard; timezone GMT+8 needs UTC mapping; no costs.
**Survives costs?** No — PF 0.89 before costs.
**Next step:** Test the session window only (Tokyo-range → London-break with conflict-exit) on GBPUSD/EURUSD M1 with real spread+swap; replace 95%-cash sizing with fixed-R.

## 4 · STRATEGY · ORB15 momentum on large-cap stocks, long-only (jefrnc)
**Rules:** Large-cap stocks (NVDA/TSLA/AMD/AAPL/MSFT/GOOGL), market orders. Beast mode: OR 15min, SL −0.8%, TP +4.5%, window 09:45–13:00, ≤6 trades/day ≤3 concurrent; scalping mode: OR 5min, SL −0.5%, TP +1.5%, 09:35–11:30. Risk-based sizing 1–5%/trade by profile; daily/weekly/monthly loss gates; no-trade on VIX>45, SPY gap>3%, FOMC day, first-15/last-30 min (from `configs/orb_balanced_config.json`).
**Source:** jefrnc/strategy-orb15-momentum, https://github.com/jefrnc/strategy-orb15-momentum — MIT (LICENSE read). Claims in `PERFORMANCE.md`; generator `backtest_real_polygon_yearly.py` + `run_real_backtest.py` → `monthly_results.json`/`all_trades.csv` (not committed).
**Evidence:** Polygon 1m, Jan 2023–Aug 2024 (380 days), costs $0.005/sh + 0.05% slippage: WR 58.2%, PF 2.31, Sharpe 1.87, max DD −8.3%; by-cap ~1,423 trades (487/612/324). Walk-forward claimed, no split/folds shown, no trade CSV committed. Universe ≠ ours (stocks, long-only).
**Critique:** No committed trades/bars = numbers unverifiable; Sharpe grid undefined; config says 3% risk yet README modes say 1–2%; stock edge need not transfer to NQ/CFDs.
**Survives costs?** Costs modelled but edge is stock-long-only; transfer to NAS100 unknown.
**Next step:** Borrow only the 15-min ORB + 09:45–13:00 window + VIX/gap/FOMC gates + daily-loss circuit breaker as filters on nas100_orb_retrace / us_open_orb.

## 5 · FORMATION · London-sweep → FVG → MSS → 0.618 retrace entry (EURUSD)
**Rules:** EURUSD 5m. Asian range = accumulation; London sweep of Asian high/low = manipulation; entry only if sweep runs into HTF fair-value gap AND 5m/15m market-structure shift confirms, at 0.618 retrace of impulse leg; SL beyond sweep extreme; TP at opposing liquidity (Asian range/HTF imbalance); NY = distribution. 0.5% risk/trade, one position, next-price fills on bid/ask.
**Source:** aldenleeSMU/EURUSD-2025-backtest, https://github.com/aldenleeSMU/EURUSD-2025-backtest — licence unknown. Rules+results from README; engine `eurusd_backtest_clean.py` per README (tree not verified); report `EURUSD Quantstats 2025.pdf` + `EURUSD_2025_backtest.ipynb`.
**Evidence:** Dukascopy bid/ask 5m, Jan–Dec 2025: Sharpe 2.06, max DD −8.0%, WR 46%, expectancy 0.151R. Trade count, bar count, OOS split unknown. Costs: spread only (bid/ask); no commission/slippage/latency (author admits). No placebo/slippage-sweep.
**Critique:** FVG/MSS detection "simplified"; no event filter (FOMC/NFP); 2025-only single regime; Sharpe basis (daily vs trade) unstated — >2 with 46% WR needs the trade count before trusting.
**Survives costs?** Possibly thin — 0.151R with spread-only costing leaves little room for commission+slippage+swap on CFDs.
**Next step:** Code Asian-sweep + 0.618-retrace + opposing-liquidity TP as a formation on EURUSD/GBPUSD M1 with full CFD costs; add FOMC/NFP day-exclusion and volatility-regime split (author's own suggested filter).

## Good places for future searches
- https://github.com/dws-data/nas-orb-backtester — NQ ORB-retrace engine with correct entry-bar rule + MFE/MAE; re-check for committed trades/costs later.
- https://github.com/Wojtek0110/opening_range_breakout_backtest — ES ORB convention reference (next-bar entry, same-bar-loss, roll handling); `src/metrics.py` for Sharpe/DD definitions.
- https://github.com/YixunQuan/London-Breakout — smallest complete Tokyo→London session-break repo with `trades_result.csv`; re-read `config.py`/`backtest.py` for trail pips + commission.
- https://github.com/aldenleeSMU/EURUSD-2025-backtest — only session-sweep repo with bid/ask fills; verify trade count + notebook if revisited.
- https://github.com/jefrnc/strategy-orb15-momentum — ORB15 risk-gate battery (VIX/gap/FOMC/daily-loss tiers) reusable as filters.
- https://github.com/Kalash-Somnathe/wti-opening-range-breakout — WTI session-aware ORB + VWAP/MFE-MAE, results withheld (NOT-TO-TRADE until numbers appear); check back for results file.
- https://tick-stream.xyz/blog/does-opening-range-breakout-work-backtest-nq — 7y NQ ORB matrix (breakout vs fade vs 81%-WR variant) with train/holdout + placebo follow-up; methodology only, not a repo.
- https://fxabsolute.com/research — EURUSD/GBPUSD/XAUUSD London/Asian-range fixed-window studies on ~1.3k days / ~1.9M M1 candles with hashes; vendor, rules thin, but useful base rates.
- Screened out (do not re-read): vedntp/pj_orb_backtester (Indian stocks, no results); sam-bateman/trading-orb (already in known.md); s4g4cr/nq-or-backtest + 2d2f/ORB_backtest (404 — search hallucinations).
