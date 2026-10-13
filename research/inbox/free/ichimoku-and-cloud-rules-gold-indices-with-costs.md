# ichimoku-and-cloud-rules-gold-indices-with-costs
Searched: prorealalgos strategy library, MQL5 Market, GitHub, the warchhold algo-research dossiers, Formiq evidence pages, ProRealCode forum, QuantMonitor (via search). Result: 5 items (4 strategies + 1 rule), 4 drafts. Blocked or empty: medium.com (403), api.github.com search (403), MQL5 article bodies (JS-rendered).

## 1 · STRATEGY · Ichimoku cloud confluence on the Kijun cross (gold, NAS100, GER40)
**Rules:** Long (short is the mirror): close above the whole Ichimoku cloud (Senkou A and B) AND close above the cloud as it stood 26 bars ago (lagging-line confirmation) AND close crosses over the Kijun (26) while above the Tenkan (9). Tenkan/Kijun/Senkou are (highest+lowest)/2. Fixed stop 10 points; target 120 points long / 150 short. Daily bars in the source (source name says DAX, but the published run is Dow Jones).
**Source:** ProRealAlgos, "Ichimoku Cloud Confluence: Kijun Crosses With a Tight Stop", https://strategies.prorealalgos.com/dax-ichimoku-3tf/
**Evidence:** Dow Jones Daily PF 1.59, 302 trades, win 11.26%, net +1,598 EUR, max DD -370, spread 3 points. FTSE 100 Daily PF 1.54 / 277 trades / +1,369. Gold 5 min PF 1.51 / 387 / +1,791. Gold H1 630 trades / +1,718; Gold Daily 152 / +696; Nasdaq 100 Daily 241 / +888. Cost model: spread only (3 points), no commission or overnight financing.
**Critique:** win rate only ~11% (long losing streaks); the 10-point stop is tiny on an index, so noise stops many trades; the vendor reports no profit factor for most markets and only spread costs, while a leveraged daily gold/index hold pays real financing; no out-of-sample split.
**Survives costs?** Plausibly on gold H1/H4 and index Daily (300+ trades, positive average trade), but the source omits commission+swap and uses a fixed-point stop our model punishes.
**Next step:** test XAUUSD/NAS100/GER40 at H1 and H4 with our full costs; let the tuner move stop/target.
**File:** strategies/ichimoku_cloud_confluence/v1.tsf.yaml

## 2 · STRATEGY · Ichimoku cloud + previous-day-high breakout on gold H1 (long only)
**Rules:** XAUUSD H1, long only. Ichimoku cloud trend filter (Senkou Span + Kijun) plus a weekly-structure filter; enter on a break of the previous day's high; ATR stop and target; pending-order expiry; flat on Friday before the weekend.
**Source:** David Sanchez Clavero, "Ichimoku GoldBreakout SCOUT" (LITE), MQL5 Market 175585, https://www.mql5.com/en/market/product/175585
**Evidence:** author backtest 2020-2025, H1, spread 30, every tick, 90% quality: PF 1.46, net +$903 at 0.01 lot, max DD 0.27%, win rate 41.24%, 388 trades, avg win $17.98 / avg loss $8.66.
**Critique:** vendor's own feed; "spread 30" is optimistic next to our 0.32 round trip; the fixed 0.01 lot hides the real risk; the weekly-structure filter is procedural and not verifiable. This is exactly the previous-day-high breakout TradeLab already rejected, now with a cloud filter, so it is the filtered retest.
**Survives costs?** Marginal: PF 1.46 over 388 trades at a ~2.1 win/loss ratio must clear ~0.32/side of gold spread+commission+slippage and -0.45 swap a night; the source's own cost gap leaves little room.
**Next step:** test as written, then with the weekly filter removed (isolate the cloud filter).
**File:** strategies/ichimoku_gold_breakout/v1.tsf.yaml

## 3 · STRATEGY · Kumo breakout with four confirmations (DAX)
**Rules:** GER40. Long: close crosses above the 26-bar-delayed Kumo while Tenkan>Kijun, the cloud colour is bullish (unshifted Senkou A above Senkou B), the Chikou is positive (close above the close 26 bars ago) and the cloud is at least 0.5 ATR thick; short is the mirror. Stop 2.5 ATR (catastrophe); exit on the opposite TK cross or a fall back through the cloud; at most 3 trades a day.
**Source:** warchhold.com, "DAX Ichimoku Kumo-Breakout Trend (Mehrfachbestätigung, inkrementell)", trial dossier 2026-10-02, https://warchhold.com/algostrategien/research/build/2026-10-02_dax_ichimoku_kumo_trend
**Evidence:** ~6 months (2026-03-17 to 2026-09-11), slippage 0.5 pt/side. 5m baseline 313 trades, win 32.9%, PF 1.09, +699 pts, DD 1,164 (1.13 without slippage); no thickness filter also PF 1.09; 15m bars PF 0.85, -990. By regime: trend-up days 17 trades PF 2.14; range days 247 PF 1.10; trend-down days 13 PF 0.5. Verdict in the source: no edge proven.
**Critique:** the source itself concludes no edge; only the 5-minute arm was positive and thin (313 trades, 6 months, PF barely above 1); the edge is concentrated in 17 trend-up days; our H1/H4 transfer is not what the source tested (its own 15m arm already failed).
**Survives costs?** Unlikely as an all-weather system; the value is that the four-way confirmation separates trend-up days (PF 2.14) from trend-down days (PF 0.5) — a regime selector, not an edge.
**Next step:** test H1/H4; if flat, read it as a regime filter.
**File:** strategies/ichimoku_dax_kumo/v1.tsf.yaml

## 4 · STRATEGY · Chikou-Kijun cross with DI gate, Frankfurt session (gold M30)
**Rules:** XAUUSD M30. Long when the Chikou span crosses the Kijun (close crosses the 26-bar Kijun read 26 bars back) while +DI > -DI; short is the mirror; entries only 08:00-11:00 Europe/Berlin; ATR stop; exit on the opposite signal or opposite DI cross.
**Source:** n30dyn4m1c, "Ichimoku Chikou-Kijun Crossover EA" (profitable-gold-m30.mq5), https://github.com/n30dyn4m1c/ichimoku-chikou-kijun-crossover-ea
**Evidence:** no published results. The author also claims an H4-to-M1 alignment variant took $30 to $1,200 from Jan to May 2026, but the Medium article is 403 and was not read.
**Critique:** nothing to judge; a session-restricted M30 gold system is noisy; the Chikou-vs-Kijun rule is a reparameterised Kijun cross (the very family the topic says to skip) unless the DI gate and session window add something.
**Survives costs?** Unknown; the Frankfurt window is the only lever that could lift it above gold's ~0.32 round trip.
**Next step:** test M30 and H1, with and without the DI filter.
**File:** strategies/ichimoku_chikou_kijun_di/v1.tsf.yaml

## 5 · RULE · The cloud (and Chikou) confirmation is what survives a spread; plain TK crosses do not
**Rules / fact:** on USDJPY H1 2025 the plain Tenkan/Kijun cross breaks even at 0.55 pip spread; price/Kijun at 2.07; price/cloud at 5.15; the three-signal alignment (Tenkan>Kijun AND close above the cloud AND close above the close 26 bars ago) at 11.26 pips. The three-signal run had the best H1 win rate (43.43%) and net (+1,085 pips on 99 trades).
**Source:** Yuichi Saiki (Formiq), "Evidence: Do Ichimoku's standard settings and the three-signal alignment work...", https://formiq.jp/evidence/ichimoku-settings
**Evidence:** USDJPY 2022-2025, M15/H1/H4, 280 settings per timeframe, 0.3 pip spread, close fills, 0.1 lot, exit on the opposite signal with no stop/target in the main sweep; Chikou handled as current close vs close 26 bars ago. The same author's 3,024-run cross-pair test (https://formiq.jp/blog/settings-across-pairs) finds a symbol's best settings do NOT transfer (median rank correlation -0.011; carried to another pair it made money in 12 of 27 attempts).
**Critique:** one pair, four years; no stops in the main sweep (break-even spread is measured on opposite-signal exits); Formiq sells a backtester.
**Survives costs?** This is the direct evidence for the topic's premise: only cloud/Chikou-confirmed entries clear a realistic spread; the plain TK crosses do not, and we should expect the same on gold and indices.
**Next step:** use it to justify the cloud/Chikou-confirmed drafts, and do not trust one parameter set across symbols.
**File:** (none — a rule, not a strategy)

## Good places for future searches
- https://pinescriptforge.com/nq/ichimoku-cloud/backtest : NQ (NAS100-like) H4 cloud + TK cross + Chikou, 114 trades Jan2023-Mar2026 PF 2.14 with $4.50 round-trip costs — but the site is auto-generated/self-contradictory (per known.md), so evidence only.
- https://www.mql5.com/en/market/product/163192 : "Ultimate/Ichimoku" EA listing NAS100, US30, GER40, XAUUSD on M5 with Chikou/Kijun rules; no verified results.
- https://www.mql5.com/en/market/product/168783 and /132816 : further XAUUSD Ichimoku EAs (H1 and M5) — vendor pages, numbers unverified.
- https://www.prorealcode.com/topic/ichimoku-dax-m15-automatic-trading-strategy/ : full ProRealTime DAX M15 Ichimoku code with independently scaled components and a 70/30 out-of-sample discussion.
- https://quantmonitor.net/dax-macd-bollinger-breakout-strategy/ : DAX M15 MACD threshold + Ichimoku Kumo breakout, Bollinger-band stop entries, 2017-2025 (vendor).
- https://pruviq.com/strategies/ichimoku/settings/ : Ichimoku stop-loss/take-profit grid backtest with fees and slippage (top-50 crypto) — off our symbols, but a ready stop/target map.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `ichimoku_cloud_confluence` (strategy): Imported: `strategies/ichimoku_cloud_confluence/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `ichimoku_gold_breakout` (strategy): Imported: `strategies/ichimoku_gold_breakout/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #3 `ichimoku_dax_kumo` (strategy): Imported: `strategies/ichimoku_dax_kumo/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #4 `ichimoku_chikou_kijun_di` (strategy): Imported: `strategies/ichimoku_chikou_kijun_di/v1.tsf.yaml`, untested; the Lab tests it by itself
