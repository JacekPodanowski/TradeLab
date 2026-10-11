# tv-eurusd-gbpusd-h4-d1-strategy-scripts
Searched: TradingView script/chart listings, MQL5 CodeBase and MQL5 Market, Moon The Train tick backtests, Reddit r/Forex, TradeSearcher. Result: 5 items. Blocked or empty sites: TradeSearcher per-strategy pages (login), TradingView ARU ALGO rules (invite-only), MQL5 backtest result images (no readable text).

## 1 · STRATEGY · Bollinger + RSI H4 mean reversion (MQL5 Market)
**Rules:** EURUSD/GBPUSD H4. On the last two closed bars: the earlier bar closes outside a Bollinger Band (20, 2.0); the current bar closes back inside; RSI(8) was >=70 (sell setup) or <=30 (buy setup) on the overextension bar. Optional weekly Donchian(20) filter: buy only within 50 pips of the weekly low, sell within 50 pips of the weekly high. Stop 75 pips, target 150 pips; early exit when price reaches the Band midline with RSI back to 60/40. Lot 0.04 on a $750 account.
**Source:** MQL5 Market product 172957, "BB RSI Mean Reversion Pro" (Pavel Predein), https://www.mql5.com/en/market/product/172957
**Evidence:** MT4 backtest: EURUSD H4 PF 1.72, win 64.0%, max DD 21.9%; GBPUSD H4 PF 2.46, win 66.7%, max DD 10.7%. Trade count, years and cost settings not stated; vendor page, not replicated.
**Critique:** No trade count and no cost model published; the EURUSD drawdown is large; product-page numbers likely reflect chosen settings.
**Survives costs?** Unknown but not cost-limited: a EURUSD round trip is ~1.1 pips against a 150-pip target (~0.7%). The open question is whether the edge is real.
**Next step:** Run on 10y EURUSD/GBPUSD H4, with and without the weekly Donchian filter (the weekly read is not in the engine, so the draft ships the core signal only).
**File:** strategies/bb_rsi_mean_reversion_h4/v1.tsf.yaml

## 2 · LEAD · Phoenix EURUSD / GBPUSD Trader (H4, ten years, closed rules)
**Rules:** unknown (compiled EA). EURUSD and GBPUSD H4; hard stop loss on every trade, no martingale/grid, daily-loss and equity protection, news filter, several sub-systems at once.
**Source:** MQL5 Market products 175888 (EURUSD, "Titanic") and 175889 (GBPUSD), Aoba Development LLC, https://www.mql5.com/en/market/product/175888 and https://www.mql5.com/en/market/product/175889
**Evidence:** Author backtests on Darwinex data, spread 10 points (1 pip), 2016-05-08 to 2026-05-06. EURUSD: 2,709 trades, win/loss 0.67, PF 2.18, Sharpe 0.23, max DD 2.25%, 85% of months green, R² 98.35. GBPUSD: 3,066 trades, win/loss 0.68, PF 1.94, Sharpe 0.17, max DD 3.57%.
**Critique:** Vendor, rules closed; R² near 98 with a Sharpe of 0.23 is internally odd; a 1-pip EURUSD spread is ~5x our 0.2-pip assumption.
**Survives costs?** Cannot be checked without the rules, but a ten-year PF near 2 on a 1-pip spread is large enough to be worth reverse-engineering.
**Next step:** Run the free demo in the Strategy Tester on our M1 data; watch for a live/forward record.

## 3 · NOT-TO-TRADE · GBP9AM (MQL5 CodeBase) — London 9AM straddle
**Rules:** At 9AM London (server-offset input) place a Buy Stop and a Sell Stop at set distances from price, each with its own stop loss and a common take profit; delete pending orders and close all positions after a set hour. Timeframe: unknown.
**Source:** MQL5 CodeBase 21595, "GBP9AM" (idea: Scriptor; code: V. Karputov), https://www.mql5.com/en/code/21595
**Evidence:** Author's "every tick" test over 20 symbols: EURUSD 123 trades, PF 1.34, profit 395.40; GBPUSD 125 trades, PF 1.18, profit 260.40. Period, spread and commission not stated.
**Critique:** A 9AM two-sided breakout is the London-open/ORB family already rejected here; the better rows sit on other pairs and there is no cost detail.
**Survives costs?** No: two pending entries pay spread+commission+slippage on each side and are whipsawed at the open; PF barely clears 1 before honest costs.
**Next step:** None — archive as another London-open straddle not worth a draft.

## 4 · NOT-TO-TRADE · Viral "4 Hour Range" strategy (MQL5 CodeBase)
**Rules:** EURUSD, keyed to the New York 4H open. Mark the high/low of the first 4H candle; then on 5-minute bars: a 5M close above the high followed by a 5M close back inside -> sell; below the low then back inside -> buy. If price stayed outside the range longer than 75 minutes the signal is void. No stop/target given.
**Source:** MQL5 CodeBase 68082, "Viral (1M+ views) 4 Hour Range Strategy coded and tested" (Peter Mueller), https://www.mql5.com/en/code/68082
**Evidence:** Author's EURUSD backtest, shown only as images; his own text: "Backtests on EURUSD under my conditions were unprofitable." Trade count not readable.
**Critique:** A range break-and-fail fade executed on M5 although the range is the first H4 candle; the author reports it loses.
**Survives costs?** No — the author states it loses, and a 5-minute fade at the New York open pays costs on every signal.
**Next step:** None; the CodeBase page is the evidence.

## 5 · NOT-TO-TRADE · TradingView PMax on EURUSD/GBPUSD H4 (independent tick test)
**Rules:** EMA(10) of (high+low)/2 as midline; long band = midline − 3×ATR(10), short band = midline + 3×ATR(10), each band only ratchets with the trend. Long when the EMA crosses above the active band, short when it crosses below; always in the market; no stop and no target, exit/flip on the opposite signal.
**Source:** Moon The Train, "TradingView PMax Strategy" (ports KivancOzbilgic's PMax Explorer, https://www.tradingview.com/script/nHGK4Qtp/), https://moonthetrain.com/lab/tradingview-pmax-strategy-backtest
**Evidence:** Line-for-line Python port on Exness Raw Spread ticks, real spread + 3.5 USD/lot/side, Jan 2020–Sep 2026. EURUSD H4 PF 1.06 / +493 pips; GBPUSD H4 PF 1.14 / +1,403 pips; GBPUSD D1 PF 1.48 (25–31 trades); EURUSD D1 PF 0.94. In a 56-setting sweep only 13 of 56 held up in both halves per pair; swap excluded.
**Critique:** A SuperTrend variant (already a failed family here); the profitable H4 rows are marginal and swap is omitted; the D1 rows have too few trades.
**Survives costs?** No. GBPUSD round trip ~= 1.4 pips and EURUSD ~= 1.1 pips; a no-stop flip system at PF 1.06–1.14 over 6.7y sits inside cost noise, so no draft is warranted (see the failed supertrend family).
**Next step:** None; record as fresh cost evidence for the supertrend family.

## Good places for future searches
- https://www.tradingview.com/chart/EURUSD/68aVWIs8-HOW-TO-ARU-ALGO-Ultimate-Edition/ : EURUSD H4, 10y, 2,277 trades, 46.5% win, RR 1:2.4 — rules invite-only, worth asking the author.
- https://www.reddit.com/r/Forex/comments/1pa8cr8/ : GBPUSD H4 "Fortress" (Daily 50-EMA trend + ADX + Asian-session filter + ATR trail), +33% / 6.7% DD since Jan 2023; no trade count, ask for the Pine code.
- https://www.mql5.com/en/market/product/165184 : Euro4 Day Trader, EURUSD H4, exact fractal+Stochastic rules, 35 trades 2024–2026, but PF ~54 comes from closing only winners (an artefact).
- https://www.mql5.com/en/code/21196 : Alexav D1 Profit GBPUSD, GBPUSD D1, MA+RSI+ATR+MACD rules, but no tester numbers published.
- https://www.mql5.com/en/code/77738 : RSI Exhaustion Reversal EURUSD, M5 default (out of H4/D1 scope), rules in text, stats only as images.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `bb_rsi_mean_reversion_h4` (strategy): Imported: `strategies/bb_rsi_mean_reversion_h4/v1.tsf.yaml`, untested; the Lab tests it by itself
