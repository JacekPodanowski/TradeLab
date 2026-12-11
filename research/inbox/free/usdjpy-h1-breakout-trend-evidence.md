# usdjpy-h1-breakout-trend-evidence
Searched: GitHub, TeachTrades, StratCoreAlpha, FXEA365 (site + MT5 report), The Edge That Wasn't, ForexOp, TradingTact snippet. Result: 4 items. Blocked or empty sites: tradingtact.com (TLS/JS shell; snippet only), formiq.jp (URL not captured; snippet only).

## 1 · STRATEGY · USDJPY H1 Donchian Engine, long-only 40/2/8/60
**Rules:** USDJPY H1, long only. Buy when the just-closed bar closes above the previous 40-bar Donchian upper channel. Initial stop 2.0×ATR(14); trail 8.0×ATR(14); close after 60 bars; one position at a time; no grid or averaging. The vendor's default disables shorts.
**Source:** FXEA365, "DONCHIAN ENGINE Free" (MQL5 product 185534), https://fxea365.com/en/ea/donchian-engine-free ; MT5 report https://fxea365.com/images/backtest/donchian-engine-free-report.html
**Evidence:** USDJPY H1, 2017-01-01 to 2026-06-01, 100% real ticks (58,654 bars, 269,851,204 ticks), 0.5% risk, $10k, 1:500. 631 trades, 34.55% wins, PF 1.50, net $16,522.55, max equity drawdown 10.34% (balance 7.31%), Sharpe 1.98. The MT5 report's deal table shows Commission 0.00 and Swap 0.00 (no commission or swap modelled). No live record.
**Critique:** vendor self-test on one symbol and one period; zero commission and zero swap; long-only default. Independent H1 Donchian sweep (The Edge That Wasn't, Entry 29) reports 0/2,400 configurations positive; its H4 Donchian's 84.2% win rate was a duration artifact and its live test went 0/3, -61.6 pips. Our own `eurjpy_donchian_breakout_f` lost -0.02R/tr on 1,381 trades over 10Y. This reopens the closed Donchian/Turtle continuation line only because the vendor configuration (USDJPY H1, long-only, 40/2/8/60, no ADX) is not the generic H1 20/2/3+ADX example or the EURJPY H4 rule; treat the draft as a falsification test.
**Survives costs?** On the vendor's arithmetic, barely: our full round trip is ~1.65 pips, but the vendor's real-tick spread is already in its fills, so the added commission plus slippage is ~1.35 pips (~0.02-0.03R); long USDJPY swap is 0, so costs are not the main problem. The independent out-of-sample evidence is.
**Next step:** Run the exact configuration on our USDJPY H1 bars. If it is not positive after costs, close the Donchian continuation line for good.
**File:** strategies/usdjpy_h1_donchian_engine/v1.tsf.yaml

## 2 · NOT-TO-TRADE · Keltner breakout on H1 JPY crosses loses after costs
**Rules:** EMA20 ±2.0×ATR20 channel. Buy a fully closed H1 close above the upper band, sell below the lower. Stop at the opposite band, capped at 1.0×ATR beyond 5.0×ATR; target 1.5R; next-bar open; one position; stop first when both are touched.
**Source:** TeachTrades, https://teachtrades.com/indicator/keltner ; StratCoreAlpha, https://stratcorealpha.com/strategy-tests/tr-keltner/casestudy/case-study.pdf ; ForexOp, https://forexop.com/strategy/keltner-channel-breakout/
**Evidence:** TeachTrades: 23,177 trades, 15 instruments, 6 timeframes, real spread, last 30% out of sample. H1 3,576 trades -0.0364R vs random -0.0225R; USDJPY -0.0955R; EURJPY -0.0898R; GBPJPY -0.1008R; overall -0.1062R vs -0.0684R; 34.0% wins; only 24/90 combinations profitable. StratCoreAlpha: EURUSD+EURJPY H1 2017-01-02 to 2026-06-26, 1,928 pooled trades, 39.56% wins vs 42.13% breakeven, effective R 1.37, IS 39.9% / OOS 38.5%, 132.6R max drawdown; k15 variant 2,196 trades, 40.34%. ForexOp: H4 50-period 4SD Keltner, USDJPY PF 1.04 simple / 1.44 banding, no costs.
**Critique:** different channel lengths and timeframes, but the direction is consistent across independent samples and costs. The ForexOp 5-band histogram version is not expressible with our vocabulary (no count/histogram function). No draft.
**Survives costs?** No. TeachTrades already includes real spread and is negative; StratCoreAlpha includes spread plus $7/lot round trip and is below breakeven.
**Next step:** Do not retest plain Keltner on JPY H1. Only a different trigger or exit with new out-of-sample numbers is worth a draft.

## 3 · RULE · ER threshold gates are narrow and do not create an edge
**Rules:** KAMA efficiency ratio er = |close - close[n]| / sum(|close - close[1]|, n). Only take a breakout when er is above a threshold. The source scans thresholds from 0.1 to 0.9.
**Source:** TradingTact, https://tradingtact.com/kaufman-efficiency-ratio/ (blocked; search snippet only)
**Evidence:** 81 optimization runs. Only 0.45-0.60 improves return/drawdown; above 0.6 net profit drops; above 0.4 trade count falls; 0.75 cuts 70-80% of trades. Our own tests: efficient_move_continuation 18,155 events, -0.11R after costs on 21,590; er04 does not beat the base on supertrend or Keltner; erl03 (length 20) collapses the sample; er03 is below base on ger40, keltner_d1 and golden_master; nas100_macd_session with a kama gate was archived after -13.3R on 57 trades.
**Critique:** one study, threshold optimized on the same data; the surviving band is narrow. Our tests show a gate sorts weak rules but does not make them pass, and it usually removes winners.
**Survives costs?** No evidence it adds net R after costs; it mostly cuts trades.
**Next step:** If used at all, test er 0.45-0.60 only as a filter on an already-positive rule, never as the entry.

## 4 · LEAD · ATR(20) falling over 10 bars as a USDJPY H1 breakout regime
**Rules:** On USDJPY H1, only take long breakouts when ATR(20) is falling over the last 10 bars. The source's ATR(14) five-bar rising default lost.
**Source:** formiq.jp ATR study (URL not captured; search snippet only)
**Evidence:** 720 tests. ATR period 20 falling over 10 bars +3,022.6 pips in 2024 and +2,184.5 pips in 2025; ATR(14) five-bar rising default lost. No trade count, costs or out-of-sample split.
**Critique:** two recent years, 720 tests, no costs, likely data-mined; results in pips, not R; no exact entry or exit.
**Survives costs?** Unknown. Possible, but unproven.
**Next step:** Find the source URL and the trade count, then code it as a filter on the Donchian draft; require 10Y and costs.

## Good places for future searches
- https://tradingtact.com/kaufman-efficiency-ratio/ : blocked by TLS/JS shell; retry in a browser to get the exact ER table.
- formiq.jp (exact URL not captured): ATR regime study with 720 tests and no costs; find the canonical URL and trade count.
- gogojungle.co.jp (exact URL not captured): USDJPY H1 Volatility Break EA, PF 1.64 on 146 trades (2020-2026), proprietary rules; lead only.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (EXECUTOR.md task 4). Items without a draft: review as usual.

- item #1 `usdjpy_h1_donchian_engine` (strategy): Imported: `strategies/usdjpy_h1_donchian_engine/v1.tsf.yaml`, untested; the Lab tests it by itself
