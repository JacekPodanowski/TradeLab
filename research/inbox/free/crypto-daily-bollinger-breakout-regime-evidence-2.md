# crypto-daily-bollinger-breakout-regime-evidence-2
Searched: Tickfloor, Stratmill, Stratsemble, YouPattern, SettingScout, SSRN (abstract), SleepWell; Bollinger breakout/squeeze on crypto daily. Result: 5 items. Blocked: SSRN full text (Cloudflare), quant-signals.com (525), stratmill strategy page (503).

## 1 · NOT-TO-TRADE · Plain daily Bollinger breakout momentum on crypto
**Rules:** Long when daily close > 20-day SMA + 2σ; exit when daily close < 20-day SMA. Daily bars, 18 crypto pairs (BTCUSDT, BNBUSDT, XRPUSDT, ADAUSDT, ...). Long only.
**Source:** Tickfloor, "Bollinger Band Breakout: does it work?", https://tickfloor.com/research/claims/bollinger-band-breakout
**Evidence:** 18 crypto pairs, 2017-08-18 to 2025-03-14, 695 completed trades, costs 0.10-0.17% per side, +9.3 pts/yr vs equal-weight benchmark, unadjusted p=0.406, BH-adjusted q=1.000. Rule code: https://github.com/tickfloor/tickfloor-strategy-research/blob/main/research/hunt2/strategies/t1010-bbbreak-c.mjs
**Critique:** In-sample discovery, no OOS split; benchmark pays no costs; multiple testing across 1,083 strategies; harness predates Testing Standard v2.
**Survives costs?** No — raw edge is not significant after BH correction; costs already included.
**Next step:** Do not test the plain 20,2 daily breakout. If revisited, use Tickfloor's code and add a multiple-testing correction.
**File:** none

## 2 · NOT-TO-TRADE · BTC daily Bollinger-band squeeze breakout
**Rules:** 20-bar BB (SMA ±2σ), normalized width; squeeze when width is the 120-bar minimum; arm a bracket; long on close > upper band ×1.002, short on close < lower band ×0.998 within 10 bars; exits on 1.5×ATR stop, 3×ATR target, mid-band revert, or 20-bar time stop. BTCUSDT daily perps, long/short.
**Source:** Stratmill, "BTC Single-Asset Bollinger Band Squeeze Breakout Long-Short on BINANCE Daily", https://stratmill.com/research/en/strategies/e832f3a4-4526-49e7-a761-76cf0ead1bc6
**Evidence:** 6.5 years, 18 trades (10 long/8 short), PF 0.61, Sharpe -1.00 (CI -3.76 to 1.25), total -4.8%, win rate 27.8%, max DD 8.3%, negative in 4 of 6 years. Costs modelled (stratmill).
**Critique:** Only 18 events in 6.5 years — too sparse to tune; breakouts overwhelmingly reverted (tail_ratio 0.014). Same volatility-compression family as an already-abandoned ATR-ratio sibling.
**Survives costs?** No — PF 0.61 after costs.
**Next step:** Do not test daily BB squeeze breakouts on BTC. Revisits the failed squeeze-release / vol-squeeze lines with a formal cost model.
**File:** none

## 3 · FORMATION · Bollinger-band squeeze breakout (bandwidth at 6-month low)
**Rules:** 20-period, 2σ Bollinger bandwidth falls to its 120-bar (≈6-month) minimum on the previous bar; current bar closes beyond the upper or lower band. Claim: continuation in that direction over the next 8 bars (2.2:1 target, 1-ATR stop). BTCUSD, ETHUSD, SOLUSD, XRPUSD, H4.
**Source:** YouPattern, "Bollinger Band Squeeze Pattern — Full Backtest", https://youpattern.com/backtests/bollinger-band-squeeze/
**Evidence:** 445 occurrences, BTC/ETH/SOL/BNB, Jan 2018-Jun 2026, daily + 4h. Baseline success 61.7%; daily 64.5% (n=200) vs 4h 59.2% (n=245). With all 3 filters (prior trend, confirmation candle, volume ≥20-period avg) success 78.9% on 80 occurrences. Trend-aligned 66.8%, counter-trend 57.5%, sideways 54.1%.
**Critique:** Gross only — no fees, slippage or liquidity; 2.2:1 target/1-ATR stop means the 61.7% figure is not cost-adjusted; small sample after filters (80). Revisits the failed squeeze-release family (new evidence: 6-month low definition, volume filter, timeframe split).
**Survives costs?** Uncertain — gross edge; crypto daily/4h round trips on our book are large relative to the 2.6% average loss; cost-adjusted result unknown.
**Next step:** Test the formation on H4 with costs; apply the volume and trend filters.
**File:** formations/bb_squeeze_breakout_6m_low.yaml

## 4 · STRATEGY · Bollinger-band state breakout (TradeChartist), 4h
**Rules:** Stop-and-reverse: close above the upper band turns bullish (long), close below the lower band turns bearish (short), price inside the bands keeps the previous state. Default 55-period SMA basis, 1.0-std bands. BTCUSD, ETHUSD, SOLUSD, XRPUSD, H4. A 6-ATR safety stop is added; source has no stop.
**Source:** SettingScout, "BB Breakout Best Settings for 4h: Default vs Top Settings Backtested (Fees Included)", https://settingscout-en.blogspot.com/2026/10/bb-breakout-settings-backtest-4h.html
**Evidence:** 90 days, 10 coins, 0.11% fee per trade, fills at next bar open. Default 55·1 positive on 7 of 10 coins; 4h positive share 64% vs 15m 24%; 4h default avg return +7.72%; avg 10 trades per 90 days. Per coin (4h): HYPE +47.91%, SOL +19.61%, BTC +5.58%, XRP +1.08%, ETH -2.54%.
**Critique:** 90-day sample only; top settings are paywalled; selection across 1,960 combinations on 10 coins with no multiple-testing correction; regime dependence likely.
**Survives costs?** Maybe on some coins — costs already in the 0.11% figure; 4h has few trades so cost drag is small, but 90 days is too short to judge.
**Next step:** Test the state machine on H4 across the four coins; keep the 55·1 default before tuning.
**File:** strategies/bollinger_state_breakout_4h/v1.tsf.yaml

## 5 · LEAD · Per-asset optimized daily Bollinger breakout (SleepWell)
**Rules:** Buy when the close breaks above the upper band of an n-day average (k × volatility); sell when the close falls back to the n-day middle average. Daily. Optimized per asset: BTC n=37, k=1.6; ETH n=38, k=1.2; XRP n=11, k=2.2 (also Samsung n=143,k=1.4; Apple n=130,k=1.5). Costs 0.5%.
**Source:** SleepWell Trade, "Bollinger band breakout — trading rules and backtests across 5 assets", https://sleepwelltrade.com/en/blog/strategy/bollinger/
**Evidence:** In-sample, full history to 2026-10-23. BTC 60 trades, CAGR 81.7% vs hold 42.7%, Sharpe 1.71, max DD -41.5%; ETH 74 trades, CAGR 93.6%, Sharpe 1.55; XRP 136 trades, CAGR 114.2%, Sharpe 1.38. Costs 0.5%; 2 tunable params.
**Critique:** In-sample: the same data chose and scored the parameters, so figures sit above live. Revisits the failed XRP D1 BB breakout family with a shorter band (11) and higher multiple (2.2) and a middle-band exit. No OOS split.
**Survives costs?** Plausibly — 0.5% is 5× our crypto round-trip on BTC, and the rule still shows high Sharpe; but in-sample.
**Next step:** No draft filed: the engine has no D1 trading timeframe (D1 is context only), so a daily-close trigger cannot be coded exactly. Bring back as an H4 approximation only if the Manager wants it.
**File:** none

## Good places for future searches
- https://stratmill.com/research — practitioner backtests with exact rules and cost models; the BTC squeeze page is the template for a NOT-TO-TRADE write-up.
- https://tickfloor.com/research/claims — family pages with frozen parameters and code links (bollinger-band-bounce is the sibling to test).
- https://stratsemble.com/strategy/bollinger-breakout — honest next-open fills on 91 assets; useful for per-asset baseline.
- https://youpattern.com/backtests/ — gross pattern backtests with exact detection rules and volume filters.
- https://settingscout-en.blogspot.com — nightly 90-day grids with fees; paywalled top settings.
- https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5775962 — Arda 2025, Bollinger breakout vs mean reversion across BTC regimes (abstract only; full text blocked).

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (EXECUTOR.md task 4). Items without a draft: review as usual.

- item #3 `bb_squeeze_breakout_6m_low` (formation): Imported: `formations/bb_squeeze_breakout_6m_low.yaml`, untested; the Lab tests it by itself
- item #4 `bollinger_state_breakout_4h` (strategy): Imported: `strategies/bollinger_state_breakout_4h/v1.tsf.yaml`, untested; the Lab tests it by itself
