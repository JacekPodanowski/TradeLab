# crypto-eth-sol-xrp-h4-d1-published-rules

Searched: web (H4/D1 ETH/SOL/XRP backtest rules), GitHub API + raw, TradingView script pages, Stratmill, SleepWellTrade, BitcoinMACD. Result: 5 items. Blocked or empty sites: CoinQuant/anarchy pages partially gated; AnnyTrade rules hidden behind Premium (••••); TradeSearcher premium; gainscrypt uses DCA/doubling (rejected).

## 1 · STRATEGY · XRP daily Bollinger-band breakout (11, 2.2), exit at the 11-day mid
**Rules:** XRPUSD, daily. Long when the daily close breaks above the upper Bollinger band of the 11-day mean, width 2.2σ; exit when the daily close falls back to the 11-day middle band. No stop in the source (draft adds a 4×ATR safety stop only because the engine requires one). Long only.
**Source:** SleepWellTrade, "XRP (Ripple) backtest — 10 trend-following strategies compared (2017–2026)", https://sleepwelltrade.com/en/backtest/ripple/
**Evidence:** Upbit(KRW) daily bars 2017-09-25→2026-09-19 (3,263 bars), 0.5% costs, 136 trades, 22% time in market: CAGR 115.8%, maxDD −42.2%, Sharpe 1.40, Calmar 2.74, total ~1000.7× vs B&H 9.5×. Site's own caveat: parameters were optimized over the full history ("read as a relative ranking, not a return target"). Not replicated, no OOS split.
**Critique:** full-sample parameter choice + a 10-strategy menu = data-mining; a KRW venue; total return dominated by XRP's 2017–18 and 2020–21 explosions; no stop in the original so the drawdowns are unbounded by design.
**Survives costs?** Unknown until tested. Our XRPUSD round trip ≈ spread 0.005 + slippage 0.003 ≈ 0.008 (~1.6% at $0.5) plus swap −0.0013/night, versus the source's 0.5%; average hold ~5 days. At ~2.4%+ per trade the 4× bar is ~9.6% — this needs a big per-trade move to pay, so test with our costs before trusting the ranking.
**Next step:** backtest exactly as drafted on XRPUSD H4 with D1 context; if it degrades, sweep bb_len/bb_mult and report the plateau, and split 2017–21 vs 2022–26 to expose the front-loaded return.
**File:** strategies/xrp_d1_bb_breakout/v1.tsf.yaml

## 2 · STRATEGY · XRP daily ADX/DI directional (period 8, ADX ≥ 37)
**Rules:** XRPUSD, daily. Long when +DI(8) > −DI(8) and ADX(8) ≥ 37 on the daily close; exit when the direction flips or ADX(8) < 37. Long only. Draft adds a 4×ATR safety stop (engine requirement).
**Source:** SleepWellTrade, same XRP page (2nd of 10), https://sleepwelltrade.com/en/backtest/ripple/
**Evidence:** same dataset/costs; 124 trades, 24% time in market: CAGR 106.9%, maxDD −55.2%, Sharpe 1.31. Same full-sample-optimization caveat.
**Critique:** ADX ≥ 37 is an extreme in-sample threshold; −55% DD; only the direction (DI) is a characteristically stable signal, the 37 level is not.
**Survives costs?** Same cost problem as item 1. −55% DD on a 1.6%-per-trade cost base is a hard ask for our book.
**Next step:** test with our costs and check the ADX threshold as a plateau (30–45), not the single 37 cell; treat as a confirmation of item 1's family, not an independent edge.
**File:** strategies/xrp_d1_adx_directional/v1.tsf.yaml

## 3 · STRATEGY · SOL 1H trend-pullback inside a SOL+BTC 4H trend regime
**Rules (from the code):** SOLUSDT 1H closed bars; SOL 4H + BTC 4H context. LONG requires 4H regime TREND_UP: close > EMA50 > EMA200, close > VWAP(42), ADX(14) ≥ 20, (EMA50−EMA200)/ATR ≥ 0.30, EMA50 slope over 3 bars ≥ 0.015×ATR, +DI > −DI, and not SHOCK (ATR percentile(120) ≥ 0.97 or true-range/ATR ≥ 2.8). Pullback: within the last 3 closed 1H bars a low ≤ max(EMA20,VWAP24)+0.45×ATR while close ≥ EMA50−0.60×ATR; then the signal bar reclaims: close > EMA20, close > open, close > prior close, low ≤ EMA20+0.45×ATR. Confirmation exactly 4 of 5 votes: body ≥ 0.30×range AND close-location ≥ 0.62; ΔRSI(14) ≥ 0; +DI > −DI and DI-spread ≥ prior bar's; ΔADX ≥ −1.5; volume ≥ 0.80× its 24-bar mean. Extra filter: close-location ≤ 0.70 and (EMA20−EMA50)/ATR ≥ 0.80. Short is the mirror (TREND_DOWN, close-location ≤ 0.38, ΔRSI ≤ 0, ADX ≥ 24). Exit: stop 1.75×ATR, TP1 1.50R close 40%, TP2 2.50R, post-TP1 stop lock +0.10R, 10-bar time stop. Risk ~6% of equity/trade, leverage 1–3×.
**Source:** kboranyldz, "SOL Systematic Trading Research" (MIT-style research repo, code `src/sol_pullback_core_v9.py`), https://github.com/kboranyldz/sol-trading-research
**Evidence:** no committed returns file. README + RESEARCH_JOURNAL: 2023–2025 development R-expectancy positive, 2022 out-of-sample ≈ break-even (13 trades), 2026 YTD positive but tiny (6 trades); the repo documents rejected siblings with numbers (sweep/reclaim 2023: ~163 trades, ~−0.36R, PF ~0.50). No costs figures published; same-bar SL/TP handled conservatively.
**Critique:** authors mark it "frozen baseline, not a profitability claim"; the 4-of-5 vote set and the 1.75/1.5R/2.5R geometry were selected on 2023–25 data (2022/2026 are the only OOS, and they are tiny); flow inputs (taker ratio, open interest, funding) were used in scoring and are not in our data.
**Survives costs?** Plausible: SOL 1H stops are multi-percent, so a 1.5R/2.5R geometry can clear our ~0.5%-per-trade round trip + swap if the regime-timed edge is real.
**Next step:** TradeLab's engine has no volume series, so the 5th confirmation vote and the flow features cannot be coded here; test the expressible core — 1H pullback trigger + regime filter + the 4 non-volume votes + ATR/TP geometry — and treat the volume vote as unmodelled.
**File:** none (rules above; volume and flow inputs are outside the engine's vocabulary)

## 4 · NOT-TO-TRADE · ETH 4H 12-bar Donchian breakout + rising-trend filter
**Rules:** ETHUSDT, 4H, long only. Enter when close > prior 12-bar high AND SMA50 now > SMA50 20 bars ago AND close > SMA50; exit on close < 8-bar low, or an 8% hard stop, a 30% take-profit, or a 90-bar time stop.
**Source:** Stratmill, "ETH 4H Donchian Channel Breakout with Rising Trend Filter Long-Only", https://stratmill.com/research/en/strategies/244c3472-a063-41bf-9634-f10141ee1246
**Evidence:** 165 longs: PF 1.30, win rate 36%, Sharpe 0.766 with CI low −0.356 (straddles zero, before a 225-trial deflation penalty), +$411/trade, positive in 6 of 7 years but front-loaded (kurtosis 32.5, skew 4.49, 2020–21), 2023 +0.65, 2026 −4.6, rolling Sharpe −1.41. Same mechanism scored 5.95 (BNB) and 2.41 (ADA, CI low 0.99). Abandoned at backtest review without optimizing.
**Critique:** honest gatework (CI, deflated Sharpe, recent-window holdout, kurtosis), but the family's own best Sharpe (5.95) is implausible-tight and the "best-validated" label comes from the same factory's sweep, so family-level multiple-testing is unstated. For us the value is the negative, not the BNB number.
**Survives costs?** It is a no: even before our costs the ETH edge is statistically indistinguishable from zero. Revisits our failed `crypto_donchian_trend` / `donchian20_breakout_continuation`; the new evidence is a named ETH 4H operationalisation with a published CE, which agrees with the failure.
**Next step:** don't re-run Donchian breakouts on ETH 4H; if anything, use the 8%/30%/90-bar exit geometry as a trade-management arm, not as an entry edge.
**File:** none (NOT-TO-TRADE)

## 5 · NOT-TO-TRADE · SOL daily long-only MACD(12,26,9) + ADX(14) > 20
**Rules:** SOLUSD daily. Long only, while MACD(12,26,9) line > signal AND ADX(14) > 20; flat otherwise. Site's bearish signal uses the same MACD on 4H.
**Source:** BitcoinMACD, "Solana MACD Signals", https://www.bitcoinmacd.com/coin/sol
**Evidence:** Q2 2021–Q1 2026 (20 quarters): mean quarterly alpha −7.1%, beats buy-and-hold in only 50% of quarters, Sharpe-like ratio −0.11, worst quarter −192.5% (Q4 2023). By contrast, in falling quarters the MACD profit factor is 2.55, and its 4H bearish cross flagged ~89% of major crashes ~5 days early. Site labels it "Tier 2 — a systematic exit plan, not a trading edge."
**Critique:** proprietary signal vendor; no absolute returns, trade counts or fee assumptions published; the "89% of crashes" stat has no stated definition or sample, so treat it as a hypothesis.
**Survives costs?** As a long-only SOL daily alpha it does not; costs only worsen −7.1% quarterly mean alpha. The one testable positive is the filter below.
**Next step:** test the negative filter — "do not hold SOLUSD longs while MACD(12,26,9) 4H is below its signal" — as a reason-not-to-trade overlay, on our M1-up bars, with the 4H bearish cross as the trigger.
**File:** none (RULE / NOT-TO-TRADE)

## Good places for future searches
- https://stratmill.com/research/en/strategies — public backtest factory: per-strategy outcome reviews with exact rules, cost gates, Sharpe CI, deflated-Sharpe and recent-window holdout. Many crypto 4H items, but most need volume/share/funding inputs we lack; the outcome summaries alone are useful negatives.
- https://sleepwelltrade.com/en/backtest/<asset>/ — per-asset trend-strategy comparison tables with exact parameters and stated costs; every page warns params were full-sample-optimized, so use for candidates + plateau checks, not return targets.
- https://github.com/kboranyldz/sol-trading-research — SOL 1H-signal/4H-regime repo with exact rules and an honest journal of rejected families (sweep, compression, Donchian). Code-only rules; no returns table.
- https://www.bitcoinmacd.com/coin/<coin> — per-coin daily MACD+ADX backtests with quarterly alpha and honest tiering; negative results stated openly.
- https://coinquant.ai — per-strategy ETH/SOL H4-D1 stats with fees (host already used); the ETH daily breakout page I opened was a near-duplicate of our failed Donchian line, but other strategy pages are new.
- https://anny.trade/strategies/<slug> — daily re-tested strategy pages (ETH 4h "Structure Slider", XRP 4h "Exhaustion Snap") with OOS/regime breakdowns, but entry rules sit behind Premium placeholders; treat as LEADS only.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `xrp_d1_bb_breakout` (strategy): Imported: `strategies/xrp_d1_bb_breakout/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `xrp_d1_adx_directional` (strategy): Imported: `strategies/xrp_d1_adx_directional/v1.tsf.yaml`, untested; the Lab tests it by itself
