# multi-timeframe-trend-alignment-evidence
Searched: web (CoinQuant, QuantPedia, MQL5 blogs, GitHub backtests, IndicatorEdge, FXCM-cited study, ShopForexEA). Result: 7 items. Blocked: SSRN paper (403).

## 1 · STRATEGY · BTC/USDT 4H RSI Mean-Reversion + 1D 200MA Trend Filter
**Rules:** entry on 4H RSI(14) cross below 30 (oversold pullback); exit on 4H RSI(14) cross above 70; **trend filter**: daily close > 200-period SMA (only longs allowed). Timeframe: 4H entry, 1D filter. Symbol: BTCUSDT. Fees: 0.1%/side.
**Source:** CoinQuant blog (Jun 5 2026), backtest on Binance/Kaiko data, Jan 2024 – May 2026.
**Evidence:** period 2.4y, 18 trades (filtered) vs 23 (unfiltered). Filtered: return 34.81%, max DD 23.54%, PF 1.78, Sharpe 0.58, win rate 61.1%. Unfiltered: return 27.18%, max DD 42.42%, PF 1.34, Sharpe 0.46, win rate 65.2%. Filter removed 5 net-losing counter-trend trades; return +7.63%, DD −18.88%, PF +0.44.
**Critique:** small trade count (18); single asset/period; 0.1% fees low for CFDs; no OOS or walk-forward reported.
**Survives costs?** Yes — filter improved PF from 1.34 to 1.78 and halved drawdown; at 0.1% fees the edge is clear. At typical CFD costs (spread+comm ~0.04–0.06% RT) expectancy would shrink but likely stay positive given PF > 1.5.
**Next step:** test on TradeLab M1–H1 data with realistic CFD costs; add OOS split; test filter variants (EMA200 vs SMA200, 1D vs 4H bias).

## 2 · STRATEGY · Bitcoin D1H1 MACD Trend Filter (QuantPedia)
**Rules:** daily MACD(12,26,9) line > signal line = uptrend bias; hourly MACD cross up = long entry; close on hourly MACD cross down. Long-only. Timeframe: 1H entry, 1D filter. Symbol: BTCUSD (Gemini).
**Source:** QuantPedia (David Mesíček, Nov 2025), backtest Dec 2018 – Nov 2025.
**Evidence:** Pure 1H MACD: 2,262 trades, ann. return 4.6%, Sharpe 0.33, max DD −23.9%, Calmar 0.19. With D1H1 filter: ~1,000 trades, ann. return 6.6%, Sharpe 0.80, max DD −12.4%. Trade count cut ~56%; Sharpe +142%, DD −48%.
**Critique:** long-only on crypto bull market (2018–2025); holding period fixed 1 bar (suboptimal); no costs shown; no OOS.
**Survives costs?** Unknown — no cost model disclosed. PF not reported. Needs cost-inclusive re-test.
**Next step:** replicate on TradeLab BTCUSD M1–H1 with spread/comm/swap; test trailing exits (as in QuantPedia step 3); walk-forward across regimes.

## 3 · STRATEGY · XAUUSD H4 Trend-Following + Daily Alignment Filter (MQL5 blog)
**Rules:** H4 trend-following (EMA/ADX/ATR-based); **Filter 1 (Daily Trend Alignment)**: EMA50_D1 > EMA200_D1 AND distance ≥ 0.3×ATR_D1 for longs (inverse for shorts). Additional filters: ATR range 200–2500 pts, ADX_H4 > 20, session 07–18 GMT skip 12:00, MA200_D1 slope > 0 over 20 bars. Timeframe: H4 entry, D1 filter. Symbol: XAUUSD.
**Source:** Cristóbal Camberos Padilla, MQL5 blog (May 20 2026), 8-year backtest Jan 2018 – May 2026.
**Evidence:** 339 trades (~42/yr), PF 1.72, Sharpe 29.87, max DD 21.08%, win rate 47.2%, net profit +$29,147 on $10k. **Filter 1 alone eliminates ~40% of false signals** (counter-trend H4 trades against daily trend). H4 ADX median 29.3 vs M15 <22, M1 <18.
**Critique:** Sharpe 29.87 implausibly high (likely trade-PnL Sharpe, not daily); long-only bias; vendor EA ($299); spread modelled 0.30 pts (live spikes 5–15 pts); no OOS embargo reported.
**Survives costs?** Likely — PF 1.72 at modelled 0.30 spread; but live spread spikes during news could erode edge. Filter 1 (daily alignment) is the key survivor.
**Next step:** isolate Filter 1 on TradeLab XAUUSD M1–H4 with realistic CFD costs; test EMA50/200 vs SMA50/200; add news-session spread widening.

## 4 · FORMATION · Multi-Timeframe Confirmation Win-Rate Uplift (FXCM study, cited)
**Rules:** entries with alignment across daily, 4H, 1H (moving averages, S/R, momentum) vs single-timeframe entries. Symbols: EURUSD, GBPUSD, USDJPY.
**Source:** ShopForexEA.com (Apr 24 2026), citing FXCM study of 10,000 trades.
**Evidence:** multi-frame confirmation: 62% win rate vs single-frame 45% (+17 pp). USD/JPY: 35% → 55% (+20 pp). GBP/USD: MA alignment on D1/4H/1H increases setup success. MT4 backtests show MTFA cuts losing trades by ~40%.
**Critique:** secondary source (blog citing FXCM); no raw data, period, costs, or PF disclosed; likely marketing-inflated.
**Survives costs?** Unknown — no cost model.
**Next step:** request FXCM white paper; replicate on TradeLab FX majors with MTFA rules (EMA50/200 alignment D1/4H/1H).

## 5 · FORMATION · XAUUSD PDH/PDL Sweep Across Timeframes (GitHub: ikeawesom/xauusd-backtest)
**Rules:** previous day high/low sweep + reversal entry; daily bias filter (bullish/bearish). Tested 1m through 4H. Symbol: XAUUSD (Kaggle 2004–2024).
**Source:** GitHub repo ikeawesom/xauusd-backtest (README.md), Jupyter notebook backtest.
**Evidence:** win rate by timeframe: 1m 7,181 trades 69.31%; 5m 5,619 trades 70.85%; **15m 4,547 trades 71.17%** (best); 30m 3,704 trades 70.57%; 1h 2,761 trades 69.21%; 4h 1,097 trades 61.44%. Win rate drops sharply at 4H as daily bias filter weakens.
**Critique:** no costs, no PF, no expectancy, no drawdown; win-rate-only metric; Kaggle data quality unknown; PDH/PDL sweep is a known formation (already in known.md #59, #120).
**Survives costs?** Unknown — high win rate but unknown R:R; 15m best win rate but highest trade frequency = highest cost drag.
**Next step:** run with TradeLab cost model; compare 15m vs 30m vs 1H net of spread/comm/swap.

## 6 · STRATEGY · NAS100/QQQ 4H EMA Crossover + Multi-Indicator Confluence (IndicatorEdge)
**Rules:** primary: EMA 13/48 cross on 4H chart; best confluence: Random Walk Index + Vortex agreement (both long). Long-only. Timeframe: 4H. Symbol: QQQ (NAS100 proxy).
**Source:** IndicatorEdge.io (Aug 26 2026), backtest ~3.9y, 382 indicators tested, costs included, OOS validated.
**Evidence:** EMA 13/48 Cross 4H: 15 trades, 14.3% CAGR, Sharpe 1.25, max DD −10.4%, win rate 40%, PF 3.4, −4.1% vs B&H. Multi-indicator combo (RWI + Vortex): 50 trades, 9.7% CAGR, Sharpe 0.65, win rate 60%, PF not shown, −1.1% vs B&H. 4H timeframe selected as optimal over 1H/1D.
**Critique:** QQQ not NAS100 CFD (dividends, hours differ); long-only in bull market; only 15 trades for single-indicator; OOS method not detailed.
**Survives costs?** Yes — costs included in backtest; PF 3.4 gives wide cost margin.
**Next step:** test EMA 13/48 on TradeLab NAS100 M1–H4 with CFD costs; add daily trend filter (EMA50/200) as MTFA layer.

## 7 · RULE · ADX Trend-Strength Filter as MTFA Gate (Noon Barbari methodology)
**Rules:** MA crossover entry (any timeframe) **only when ADX > threshold on same or higher timeframe**. Backtest with and without filter; compare Sharpe, DD, PF, trade count.
**Source:** Noon Barbari blog (Jun 28 2026), crypto backtesting framework (visual designer + walk-forward).
**Evidence:** methodology only — no published numbers. Principle: "good filter cuts trade count substantially while raising Sharpe and shrinking drawdown — fewer, better trades. If ADX removes half your trades and barely moves risk-adjusted metrics, it isn't earning its place."
**Critique:** no concrete results; framework description only.
**Survives costs?** N/A — methodology for testing, not a result.
**Next step:** adopt this with/without comparison protocol for TradeLab MTFA research; apply to ADX on H4/D1 as filter for M15/H1 entries.

## Good places for future searches
- https://www.coinquant.ai/blog/multi-timeframe-rsi-strategy-4h-entry-1d-trend-filter-on-bitcoin — clean with/without filter comparison, exact rules, costs, trade counts
- https://quantpedia.com/how-to-design-a-simple-multi-timeframe-trend-strategy-on-bitcoin — step-by-step D1H1 MACD, trade counts, Sharpe/DD before-after
- https://www.mql5.com/en/blogs/post/770260 — XAUUSD H4 8-year backtest, 5 filters quantified, Filter 1 (daily EMA alignment) = 40% false-signal reduction
- https://indicatoredge.io/assets/qqq — 382-indicator NAS100 backtest, costs + OOS, 4H optimal, EMA 13/48 + multi-indicator confluence
- https://github.com/ikeawesom/xauusd-backtest — multi-timeframe PDH/PDL sweep win rates across 1m–4H (2004–2024)
- https://www.backtrex.com/en/blog/multi-timeframe-backtesting-guide — MTF backtest methodology, 100-trade minimum, bar sync, lookahead bias checklist
- https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6683818 — SSRN paper: MTF confirmation on ETH 5m/15m, 1,969 trades → 9 trades, PF 0.106 → 0.722 (blocked 403, try archive.org)