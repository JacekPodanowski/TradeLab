# tv-strategy-library-indices-gold
Searched: TradingView listing pages (xauusd, us100, nasdaq, nas100, gold — open-source strategies), 5 web searches,
6 single-script pages. Result: 5 items. Blocked or empty sites: none blocked.
Notes: `knowledge/failed.md` (Windows path) is not reachable from this container — screened against `known.md`'s
failed/archived lists instead. TV's "most popular" sort toggle is JavaScript-only, so listing pages fetch as
"most recent"; a true most-liked ranking was **not** obtained (unknown). Strategy Tester panels are not in the
static HTML — every number below is the **author's own text**, not a TV-computed report we saw.

## 1 · STRATEGY · Phase Oscillator Momentum — NQ 10m morning stretch-and-flip
**Rules:** NQ futures, 10m chart, full Globex data. Oscillator = 3-period EMA of (close − EMA21) ÷ (3 × ATR14) × 100
(so ±100 = 3 ATR from the 21 EMA). Long on cross above +100, short on cross below −100; **entries only 09:30–11:00
New York**; exit on the opposite ±100 cross (position flips if that lands in the entry window); everything force-closed
at 16:00 NY plus a safety close outside the session; 1 contract, **no stop, no target**. Optional (all off by default,
author says untested): ±61.8 or zero-line thresholds, full-session entries, overnight hold, return-to-zero exit,
VWAP-ATR entry filter, hard stop and trail as % of price, From/To dates for OOS windows.
**Source:** DefinedEdge, "Phase Oscillator Momentum Strategy", https://in.tradingview.com/script/bwmZOabG-Phase-Oscillator-Momentum-Strategy/ (open source, published 7 days before 2026-10-06, 30 comments).
**Evidence:** cost model is the best seen on TradingView — commission **2.10 USD/contract/side**, slippage **1 tick
(0.25 pt = 5 USD)**, margin 10%, **fills at the open of the bar after the signal**, no lookahead, no HTF data, no bar
mag. "Well over 100 trades" on NQ 10m history. **No win rate, PF, return or drawdown published — unknown.**
**Critique:** no performance numbers at all, so nothing to verify; buying a 3-ATR stretch and exiting at the opposite
stretch gives back the whole move; the ±100 level is tuned on NQ 10m (author says so); the optional switches multiply
the configuration count.
**Survives costs?** Unknown — it is a rule set, not a claim. The cost model is already a real round trip, so a test is cheap.
**Next step:** port the default config to NAS100 M10 with next-open fill and our spread+commission, count the baseline
as config 1, then test ±61.8 and the stop variants as counted extra configs (multiple-testing).

## 2 · STRATEGY · NAS100 Practical SMC 5m v12 — session liquidity sweep behind an H1 trend
**Rules (read from the source in the page):** NAS100 5m; `pyramiding=0`, `process_orders_on_close=true`,
`commission=0.02%` per trade, `slippage=2 ticks`, 100% of equity per trade, $10k start. Session 09:35–12:00
America/New_York. Bias from the last **closed** H1 bar (`close[1]` with `lookahead_on`) vs H1 EMA20: longs only if
bullish, shorts only if bearish. Long setup: `low < lowest(low[1],12)` then close back above that level (12-bar sweep
taken and reclaimed) **in the session with bull bias**; confirmation is the next bar closing above `high[1]` → enter at
that bar's close. Stop = sweep low − 8 points; target = entry + 2.0 × risk; max 2 trades/day; stop ratchets to entry
once price reaches +1R (breakeven), never worse.
**Source:** AdvJavedkhan, "NAS100 Practical SMC 5m v12", https://in.tradingview.com/script/AlvLl7j2-NAS100-Practical-SMC-5m-v12/ (open source, full Pine v6 inline in the page).
**Evidence:** **none** — no period, trade count, PF or tester output anywhere on the page (unknown).
**Critique:** fills at the signal bar's close — the single convention our NQ audit priced at −15.7% of net PnL; no
spread, only 2 ticks slippage and 0.02% commission; it revisits the failed sweep-fade family
(`pdh_pdl_sweep`, `ny_sweep_london_range_reversal`, mechanical swing-sweep fade) but differs: session-windowed,
H1-trend-gated, and needs a confirmation close rather than a touch — that is the new part.
**Survives costs?** Plausible: 2R target is far above a ~0.06% round trip, so cost share is small. Unknown until run.
**Next step:** re-code with next-bar-open fill + real spread, run side by side against their close-fill convention to
size the fill delta, then judge on PF after costs.

## 3 · STRATEGY · NAS100 Short Sniper — short only at the 09:30–10:00 midpoint
**Rules:** NAS100 15m. Define the IB range 09:30–10:00 EST. Bearish bias requires the session **high to print before
the session low**. Require an FVG of **≥ 20 points** formed inside the IB (displacement). Require **Daily ATR(14) >
150 points** (skip "zombie" days). Place a **limit sell at the 50% retracement of the 09:30–10:00 range**, order live
only 10:00–10:30, cancelled if unfilled at 10:30. "Take Longs" off by default. Position size from an on-chart risk
calculator (author suggests 1–2%/trade). **Stop and target distance: unknown** (the page draws "entry and stop lines"
but never states the distance).
**Source:** camKay, "NAS100 Short Sniper [Full Dashboard]", https://www.tradingview.com/script/stGGrYB7-NAS100-Short-Sniper-Full-Dashboard/ (closed source).
**Evidence:** backtest Jan 2024 – Feb 2026, shorts only: **PF 2.0+, win rate ~67%, ~1–2 trades/month** (≈ 30–50 trades
in 25 months). Costs: **not stated — unknown.** No drawdown, no OOS split.
**Critique:** closed source; the missing stop/target makes it not codeable as published; "optimized to shorts after
extensive backtesting" is selection on the same sample; tiny trade count; the 150-point ATR gate and 20-point FVG gate
were almost certainly tuned on that window.
**Survives costs?** Unknown; a 15m index limit order inside a 30-minute window can be far from the market, so spread
+ slippage are a real share — must be modelled, and the author modelled nothing.
**Next step:** adopt the IB-midpoint fade as **our** formation with our own stop (IB high + 10 pts) and target (2R),
trade both directions, on NAS100 M15 2020–2026, costs on; treat the author's short-only asymmetry as a claim to test,
not a given.

## 4 · STRATEGY · Golden Edge Pro — XAUUSD MACD zero-line cross + volume gate
**Rules:** XAUUSD, long-only. Entry when MACD (16, 26, 9) **crosses the zero line** (not the signal line) **and** the
volume oscillator EMA6(volume) − EMA8(volume) is positive **and** current volume > 50% of the previous bar's volume.
Take-profit distance = "TP multiplier" × an unnamed base (ATR assumed, **base unknown**): 5m → 0.75, 15m → 1.40,
2h → 1.06. **Stop loss: not described — unknown.** Stated tester settings: $10,000 start, commission **0.01% per
trade**, slippage **2 ticks**, 10% of equity per trade, **process orders on close**, shorts disabled, ICMarkets feed.
**Source:** SmartTradingBots, "Golden Edge Pro [XAUUSD]", https://www.tradingview.com/script/whLVvx7B-Golden-Edge-Pro-XAUUSD/ (invite-only, rules fully in the description).
**Evidence:** 5m ICMarkets Mar 2023–Mar 2026: **111 trades, WR 74.77%, PF 2.26, max DD 11.57%**. 15m FXOPEN 2y:
72 trades, WR 41.67%, PF 4.08. 2h FXOPEN Feb 2023–Dec 2025: 32 trades, WR 59.38%, **PF 19.97**. Claims "signals
confirmed on bar close, no lookahead"; validated "on ICMarkets, FXOpen, Pepperstone" (numbers for those not shown).
**Critique:** PF 19.97 on 32 trades is not a result; 0.01% one-off commission with no spread is far below a gold CFD
round trip; filling at the signal close is optimistic; the TP base and the stop are undefined, so our replication will
be our own variant, not theirs; three timeframes = three tried configs.
**Survives costs?** The 5m line (111 trades, PF 2.26) is the only one with a sample big enough to matter, and it was
produced with ~zero costs — expect real decay. Worth one test because MACD-zero-cross + volume is not in the failed list.
**Next step:** code TP = multiplier × ATR(14) on the timeframe, stop = 1 × ATR (our assumption, stated), next-open fill,
real gold spread + commission; test 5m only first, count 15m/2h as separate configs if tried.

## 5 · LEAD · Pre-BOS FVG pullback on NAS100 — plus an honesty template worth copying
**Rules:** NAS100 15m (and 1H). Long: a higher low forms, then a close breaks the last swing high → **buy the FVG left
in the breakout leg on the pullback**; if the break left no gap, enter the **retest of the broken level** instead.
Stop behind the swing; bank half at +1R; move stop to breakeven; trail behind structure; longs only above an EMA
(**length unknown**), shorts only below. Entries confirm on candle close, no repaint. Short side is the mirror.
**Source:** theblckfarmer, "ICT NAS", https://www.tradingview.com/script/r83gPQKF-ICT-NAS/ (published as an *indicator*,
open source; the backtest is the author's own).
**Evidence:** author backtest on real NAS100, ~2 years, no lookahead, **70/30 out-of-sample split, costs included**,
scored at a flat 2R per win: 15m **70% IS / 69% OOS win, PF 4.4, +331R IS / +153R OOS, 144 OOS trades**; 1H 69% / 61%,
+92R / +19R, only 23 OOS trades. Author explicitly warns the on-chart trailing version shows ~89% win and a huge PF
flattered by a few trend rides — "judge it by the 2R numbers".
**Critique:** PF 4.4 at 70% win on a 2R payoff is essentially (0.7×2)/(0.3×1) = 4.67 gross — i.e. the number is the
payoff structure, not independent evidence; swing definition, FVG size and EMA length are unstated; no trade log, no
drawdown, no period dates; it is an indicator, not a Strategy Tester strategy.
**Survives costs?** Costs claimed included, but R (2R distance in points) is never given, so we cannot check the
cost-to-target ratio. Treat PF 4.4 as a claim to beat, not a benchmark.
**Next step:** fix our own swing(2)/FVG/EMA200 definition, backtest long+short on NAS100 M15 with costs, and run it
through the placebo/acceptance battery (`validatedstrategies.com/strategy/ORB` gate style) before believing it.

## Good places for future searches
- `https://in.tradingview.com/scripts/<keyword>/?script_type=strategies` — listing pages fetch plain; request **markdown**
  format and the script URLs come with the text (text format strips links). "Most popular" sort is JS-only → default order
  is most-recent; same shape works for `xauusd`, `us100`, `nasdaq`, `nas100`, `gold`, `nq1!`.
- `https://in.tradingview.com/script/bwmZOabG-Phase-Oscillator-Momentum-Strategy/` — best TV cost model seen (per-side
  commission, tick slippage, next-bar-open fill, explicit no-lookahead statement). Copy it into our own engine.
- `https://in.tradingview.com/script/AlvLl7j2-NAS100-Practical-SMC-5m-v12/` — full Pine source rendered inline in the
  HTML: open-source TV pages sometimes give the whole strategy for free, no editor needed.
- `https://www.tradingview.com/script/stGGrYB7-NAS100-Short-Sniper-Full-Dashboard/` — closed, but the most precisely
  written intraday index rule set found (IB + FVG size + ATR floor + time-boxed limit).
- `https://www.tradingview.com/script/whLVvx7B-Golden-Edge-Pro-XAUUSD/` — invite-only gold strategy that publishes its
  full tester settings (commission, slippage, sizing, data feed) alongside per-timeframe PF/WR/trades.
- `https://www.tradingview.com/script/r83gPQKF-ICT-NAS/` — honest IS/OOS split and a flat-2R scoring convention;
  the "don't trust the trailing version" warning is a reporting standard we should adopt.
- `https://www.tradingview.com/script/Bjez8v7B/` (Atlantium Gold Ultra) — **do not spend budget**: the description
  contains unedited AI-template text ("Tip for your post: …"), release notes show a KNN module, session rewrites and
  repeated "improve winrate" edits (rules move every few days), and the Phoenix variant on the same page sizes 1.4×
  after a loss (martingale-adjacent → rejected by our rules). Its 337 trades / PF 1.747 / DD 3.49% cannot be tied to
  any fixed rule set.
- `https://www.tradingview.com/script/6MS9wMJ9-NASDAQ-100-Peak-Hours-Strategy/` — claims 100+ trades with commission
  and slippage included, but the entry is described only as "alignment of EMAs, RSI, VWAP and the ATR filter", the
  source did not render in a plain fetch, and no PF/period is given: not codeable as published.
- `https://www.tradingview.com/script/O4PX6w2i/` (NTR: NASDAQ M1 Trend Runner) — M1 MACD pullback re-entry on NASDAQ;
  unread, next candidate for the index side.
- Numbers-only gold/closed leads: `script/fUZBZ39o` (Optimised XAU/USD 30m, 57 trades, PF 1.91, Jan 2024–Aug 2025,
  no costs stated), `script/MIFWc2Si` (XAU Rule V2.0 Lite: gates Choppiness<40, ADX≥18, EMA200, ATR%≥0.09%; 112 trades,
  PF 2.734, **DD 41%**, 0% commission, 100-tick slippage — but its "Trail-5 state engine" is undefined → not codeable),
  `script/CQr5uATb` (Genius Chart, invite-only, H1 gold, 3.5y, 60 trades, PF 1.62, DD 9.9%).

## Screened out as duplicates of `known.md` failures (no new evidence)
- `script/DelL6mHa` 15m ORB Breakout NAS100 → plain ORB family (dead). `script/Oy4huVQ2` Athena Momentum Squeeze MNQ
  (PF 3.382 on 6 weeks; PF 1.3 since 2019) → squeeze-release family (dead). `script/yewi39qC` Algo Torma Super Scalper
  NAS100 1m/5m (RSI rolling extreme <28/>78 + 60-pt stop, 20-min time exit, commission $0.52/order, slippage stated
  5 ticks but its own note says modelled 0) → RSI(2)/reversion family (dead). `script/MtxTrader2` Gold/Silver 30m
  (long when close > 162 EMA and RSI < 35) → failed ema_pullback family. `script/hOQRDd8y` Gold Prime/Sniper
  (session-high/low sweep + RSI divergence) → sweep-fade family (dead). `script/1v0u3Weg` 3 Red / 3 Green on NASDAQ
  (daily) → already known as "NAS100 after three down days". `script/wv68sDys` "Best TradingView Strategy" (>75% success)
  → pure marketing, no rules. `script/TlOcVraF` NY VIX Channel Trend → needs a VIX feed (excluded by our data rules).
