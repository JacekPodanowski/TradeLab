# tv-xagusd-xauusd-h1-strategy-scripts
Searched: TradingView script + listing pages (regional hosts), MQL5 CodeBase. Result: 5 items.
Blocked or empty: www.tradingview.com listing pages 403 (CloudFront) — use in./it./fr. regional hosts;
ProRealCode strategies are paid (no numbers); no open-source M30–H4 gold/silver script publishes a trade
count — every "trades" field below is "unknown" unless stated, and results alone are carried as given.

## 1 · STRATEGY · Golden Master v1 — MACD-below-zero pullback in the EMA200 trend
**Rules:** XAUUSD, H1, long only. (1) Price above EMA200. (2) MACD line crosses above its signal line.
(3) The cross happens strictly below the zero line. (4) MACD histogram expanding up (`hist > hist[1]`).
Exit: stop at the lowest low of the last 4 bars, target 1:3 R:R, move the stop to break-even at 50% of the
target. One position, no stated session filter.
**Source:** vidinozyer, "Golden Master Strategy v1", https://www.tradingview.com/script/kVP3PQ5F/ (invite-only).
**Evidence:** OANDA XAUUSD H1, Jan 2023–Jun 2026: net +23.38% ("unleveraged baseline"), max DD 5.24%,
PF 1.472, win rate 27.5%. Trade count unknown; commission/slippage "modeled" but the values are not shown.
**Critique:** 27.5% win with 1:3 R:R sits at the break-even win rate (25%), so the edge is thin and
fill-sensitive. The code is hidden and "mathematically optimized to scale with custom lot sizes" hints the
return is a sizing artifact. Long-only on gold's 2023–26 bull; only 3.5 years, no out-of-sample.
**Survives costs?** Gold costs ≈ 0.32 (spread .15 + comm .07 + slip .1). A 4-bar-low stop is often sub-ATR,
so cost/R is higher than a wide-stop system; the claim needs the tester.
**Next step:** Code as written and test on XAUUSD H1 from 2015 to today; also test the same trigger with a
fixed ATR stop to separate the edge from the structural-stop choice.
**File:** strategies/golden_master/v1.tsf.yaml

## 2 · STRATEGY · Gold prop-firm mean-reversion (NY PM + Asia)
**Rules:** XAUUSD (source uses GC futures, M5–M15), long only. Non-trending regime: ADX(14) ≤ 30.
Entry: close below the lower Bollinger Band (20, 2.0) and RSI(14) < 25, inside NY PM (11:30–15:00 ET) or
Asia (18:00–02:00 ET). Stop 1.7 × ATR(14); trailing stop activates after +1.0 ATR and trails by 1.0 ATR.
Max 2 trades per session, one position, daily loss cap −$600, no shorts, news blackouts.
**Source:** mattkelly914, "Gold Futures Prop-Firm Strategy (GC)", https://www.tradingview.com/script/7fdK8QOM/
**Evidence:** open-source, no results published in the description; no trade count, period or costs.
**Critique:** No numbers at all. Removing shorts "after backtest analysis" is in-sample curve-fitting.
Mean-reversion into a downtrend; ET session times vs our UTC bars; the NY-AM trend branch needs a
volume-spike filter we cannot express, so only the mean-reversion branch is coded.
**Survives costs?** Deep-oversold mean reversion is exactly our failed `rsi2_oversold_uptrend` family; the
1.7-ATR stop helps, but I expect a small or negative edge after gold's ~0.32 round trip.
**Next step:** Test the coded mean-reversion branch on XAUUSD M30/H1; separately ask the Manager to code the
NY-AM volume-gated breakout branch.
**File:** strategies/xauusd_propfirm_mr/v1.tsf.yaml

## 3 · STRATEGY · Gold/Silver 30m 162-EMA with RSI extremes
**Rules:** XAUUSD and XAGUSD, M30. Buy when close > EMA(162) and RSI(14) < 35; sell when close < EMA(162)
and RSI(14) > 65. The source defines no stop, target or session; the draft adds an ATR stop and an R target
as framework params.
**Source:** MtxTrader, "Gold/Silver 30m Only Strategy Buy/Sell Signals",
https://www.tradingview.com/script/lx4O1PPu-Gold-Silver-30m-Only-Strategy-Buy-Sell-Signals/ (2017).
**Evidence:** No trades, period or costs. Author says 30m is "most profitable" on gold and that with
pyramiding of 5 it is "upwards of 100% profitable"; silver untested ("should work similarly").
**Critique:** No numbers; the >100% claim is pyramided. Nine-year-old script. Near our failed
`rsi2_oversold_uptrend` / `ema_pullback` lines (a trend filter plus an RSI dip).
**Survives costs?** Pullback/mean-reversion on metals is where our cost gate has killed this family before;
suspect until the tester says otherwise.
**Next step:** Run the coded draft on XAUUSD and XAGUSD M30 with the ATR stop / R target; treat a null result
as confirmation of the failed RSI-pullback line.
**File:** strategies/xauusd_xagusd_ema_rsi/v1.tsf.yaml

## 4 · FORMATION · XAGUSD 1H three-lower-low MACD exhaustion reversal
**Rules:** XAGUSD, H1. Bearish exhaustion bar: a down candle that prints the third consecutive lower low,
closes below the previous three lows and below the moving average, with the MACD histogram negative and
still falling. Claim: price bounces within ~2 bars. The author enters long on this bar and exits at the next
candle's open (mirror for the short side). No stop or target in the source.
**Source:** SoftKill21, "Amazing strategy for silver - XAGUSD, XAGEUR etc",
https://www.tradingview.com/script/42w6YZPi-Amazing-strategy-for-silver-XAGUSD-XAGEUR-etc/ (2020).
**Evidence:** None — no events, trades, period or costs.
**Critique:** Counter-trend with no evidence; the near-mirror of our failed `xagusd_three_high_fade`
(3Y −0.31R/tr). The MA length is unstated (the draft shows it as a param).
**Survives costs?** A 2-bar, ~0.5-ATR bounce on silver's small spread is a low bar; the last time we tested
the three-extreme fade on XAGUSD it lost badly. Expect a reject.
**Next step:** Run the formation as detected, 1-ATR stop, 0.5-ATR target, 2-bar horizon, on XAGUSD H1.
**File:** formations/xagusd_three_low_macd_reversal.yaml

## 5 · STRATEGY · APB Channel EA — Heikin-Ashi flip with channel re-entry (no draft: not expressible)
**Rules:** XAUUSD and XAGUSD. Once per closed bar, in five stages. (1) A Heikin-Ashi colour flip arms a
directional signal. (2) Trigger: price closes back inside/through a Keltner channel (EMA20 ± 1.5×ATR20) —
buy when a bar closes at/above the lower band, sell when it closes at/below the upper band; the signal
expires after 15 bars. (3) Filters: server-time window 7–21 (skip Friday after 20), signal-bar tick volume
≥ 0.5× recent average, ATR ≤ 100 pips. (4) Stop beyond the highest high/lowest low of the last 10 bars + a
20-pip buffer; target 1.5 × risk; risk-based lot sizing. (5) Break-even at 50% of the target distance (lock
2 pips); exit at stop, target, or on an opposite-colour flip. One position.
**Source:** Muhammad Wasim, "APB Channel EA", MQL5 CodeBase 77393, https://www.mql5.com/en/code/77393
(MT4, free, source visible, published 2026-09-16).
**Evidence:** None. The author states it ships with no optimised set and the defaults are "sensible starting
values, not tested edges"; comments only confirm it runs on XAUUSD 5m. No trade count, period or costs.
**Critique:** Unproven; Heikin-Ashi averaging is lagging, the opposite-flip exit can cough on noise, and the
author notes it underperforms in sustained trends. The channel trigger does reduce knife-catching.
**Survives costs?** Unknown; the swing stop is structural (good) but the flip trigger trades often.
**Next step:** Not codable as-is: Heikin-Ashi (recursive HA open) and the tick-volume filter are outside the
vocabulary. Hand to the Manager, or test a proxy (2-bar close reversal + channel re-entry) as a separate idea.
**File:** none (vocabulary gap: Heikin-Ashi, tick volume)

## Good places for future searches
- https://in.tradingview.com/scripts/xauusd/?script_type=strategies (and it./fr./br. for other symbols) —
  listing pages carry the full description incl. rules and defaults; only the www host 403s.
- https://www.tradingview.com/script/gwesPgxX-Aurum-DCX-AVE-Gold-and-Silver-Strategy/ — LEAD: open-source
  gold+silver, default 30m vol-break, cost defaults shown (0.03% comm, 5 ticks slip), but its DCX/AVE/DXY
  logic is custom and not in the vocabulary.
- https://www.mql5.com/en/code/mt4/experts and /mt5/experts — many gold/silver EAs with exact inputs, but
  most publish no tester numbers.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `golden_master` (strategy): Imported: `strategies/golden_master/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `xauusd_propfirm_mr` (strategy): Imported: `strategies/xauusd_propfirm_mr/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #3 `xauusd_xagusd_ema_rsi` (strategy): Imported: `strategies/xauusd_xagusd_ema_rsi/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #4 `xagusd_three_low_macd_reversal` (formation): Imported: `formations/xagusd_three_low_macd_reversal.yaml`, untested; the Lab tests it by itself
