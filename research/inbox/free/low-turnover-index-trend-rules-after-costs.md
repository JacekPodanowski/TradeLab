# low-turnover-index-trend-rules-after-costs
Searched: AssetWhisper, pyportfolios, Xfinlink, Concretum, indicatoredge, TSMOM/GEM papers, GitHub repos. Result: 5 items. Blocked or empty sites: alphaarchitect.com (403), prorealalgos MA200 post (404), SSRN and sciencedirect (blocked/paywall), quantifiedstrategies.com (reCAPTCHA).

## 1 · STRATEGY · Long/flat on the 200-day (10-month) SMA — US500 / NAS100 / GER40
**Rules:** Hold long while close is above its 200-day SMA; flat (cash) while below. Enter on the close back above, exit on the close below. Long only, no target, no stop; signal read daily (monthly in the source). Symbol US500, NAS100, GER40. Timeframe daily (drafted on H4 with a D1 SMA).
**Source:** AssetWhisper, "The 10-Month Moving Average on the S&P 500: What 92 Years of Data Say", https://assetwhisper.com/moving-average-trend-following-sp500/ ; rule from Mebane Faber, "A Quantitative Approach to Tactical Asset Allocation", JWM 2007.
**Evidence:** S&P 500, Jan 1934–Aug 2026, monthly total return, no costs: 10.32%/yr vs 11.19% buy-and-hold; vol 10.8% vs 15.7%; worst fall −25.9% vs −50.9%; Sharpe 0.65 vs 0.53. 141 signal changes in 92.7y = 70 round trips (~1.5/yr); only 17 of 70 exits (24%) re-entered lower, median re-entry +3.6% higher. At the same 69.4% exposure it beat a fixed 69/31 stocks/bills mix by 1.4 pts/yr.
**Critique:** Loses to buy-and-hold on raw return; the "half drawdown" is one lucky window (6–15-month windows give −24% to −48%). No costs or taxes modelled; one market, one path.
**Survives costs?** Turnover is tiny (~1.5 signal changes/yr), so spreads barely touch it — rare among rules the topic asks for. On our CFDs the carry is the killer instead: US500 −1, GER40 −3, NAS100 −3.5 swap a night (~4–5%/yr) and the index pays no dividend while the study is total-return. The net long edge is about 0, matching known.md (financing takes 62–70% of a multi-day move). Read it as drawdown relief, not alpha.
**Next step:** run on H4 with D1 SMA across the three indices; report excess over buy-and-hold after swap and with no dividends.
**File:** strategies/index_sma200_timing/v1.tsf.yaml

## 2 · STRATEGY · 50/200-day golden cross, long/flat — US500 / NAS100
**Rules:** Long when the 50-day SMA closes above the 200-day SMA; flat when it closes back below. Signals from daily closes, filled next day in the source; no target or stop; long only.
**Source:** pyportfolios, "The SMA Crossover, Honestly Backtested: QQQ and Bitcoin, Costs Included", https://www.pyportfolios.com/research/sma-crossover-backtest
**Evidence:** QQQ 2015–2024, next-day fills, 10bp/side: 17.9%/yr, Sharpe 0.97, MaxDD −28.6%, 5 trades, 82% invested; buy-and-hold 19.0%, 0.90, −35.1%. A 4×4 fast/slow grid gave only 7 of 15 cells above buy-and-hold and none decisively. Costs are mild at 50/200 (Sharpe 0.97→0.96 at 25bp/side) but 10/100 trades 18 times and slips to 0.84.
**Critique:** One in-sample decade and one asset; ~5 trades cannot establish significance; no financing or dividend handling.
**Survives costs?** Spread cost is negligible at this turnover, but the same carry problem as item 1 applies (nightly swap, no dividend). The reported edge is a drawdown brake, not extra return.
**Next step:** test on US500/NAS100, H4 with D1 SMAs; judge excess versus buy-and-hold net of swap.
**File:** strategies/index_golden_cross/v1.tsf.yaml

## 3 · NOT-TO-TRADE · GER40: 748 indicator setups, none beat buy-and-hold out of sample
**Rules:** A library of single-indicator entry/exit setups on the DAX (including a daily 200-SMA trend rule and an RSI mean-reversion rule), long and short.
**Source:** indicatoredge, https://indicatoredge.io/strategy/idx-gdaxi
**Evidence:** DAX out-of-sample with 0.08%/side costs: the best OOS Sharpe was 0.63 (a daily RSI mean-reversion) against a 1.06 hurdle; the daily-200 trend setup scored OOS Sharpe ~0.45 with alpha −2.6%; none cleared the hurdle.
**Critique:** The OOS protocol and hurdle are not fully documented; single-indicator entries, no portfolio or position rules.
**Survives costs?** No. This is direct evidence that after realistic per-side costs nothing in the family beats simply holding the index.
**Next step:** skip; do not re-file further DAX single-indicator variants.

## 4 · NOT-TO-TRADE · Golden cross on 8 ETFs: a seatbelt, not a return engine
**Rules:** Same 50/200 long/flat, applied to SPY, IWM, EFA, EEM, XLK, XLE, TLT, LQD.
**Source:** Xfinlink, "Does the Golden Cross Work? 50/200 Moving Average Crossover Backtest in Python", https://xfinlink.com/blog/golden-cross-50-200-moving-average-backtest-python (search snippet; page not opened). Supporting snippet: Be The Puck, https://bethepuck.com/guides/golden-cross/.
**Evidence:** 2005–2024, daily total returns, cash earns nothing: rule 5.20%/yr vs 7.08% buy-and-hold (gave up 1.88 pts/yr); Sharpe 0.36 vs 0.35; worst drawdown −34.0% vs −54.9%; ~26.6 trades averaged over 8 funds (~2.7/yr each). Almost all the edge was 2005–2009; since 2010 it lagged by 3.38 pts/yr. Be The Puck: across 375 stocks the cross beat holding on risk-adjusted return only 28% of the time.
**Critique:** Snippet-only, not opened; the zero-cash assumption penalises the rule; a trend filter on bonds is weak by construction.
**Survives costs?** Not for excess return. Low turnover survives spreads, but there is no net return edge to protect.

## 5 · RULE · The rebalance date and the nightly financing decide this family
**Rules / facts:** (a) A monthly index rule's result depends heavily on which day signals are read and positions start: rebalancing on the luckiest versus unluckiest day of the month moved Sharpe roughly 0.72 to 1.02, and splitting entries into tranches cut measured turnover from 743% to 398%/yr (Concretum). Test several fixed rebalance weekdays, never one. (b) Long-only multi-day index holds on CFDs pay a swap every night (US500 −1, GER40 −3, NAS100 −3.5) and earn no dividend, an ~4–5%/yr drag a slow rule cannot outrun; short swaps are 5–7× cheaper.
**Source:** Concretum, https://concretumgroup.com/does-trend-following-still-work-on-stocks/ (search snippet; page not opened); AssetWhisper window-sensitivity table (opened, item 1); costs.md; known.md.
**Survives costs?** This is the rule that explains the result: turnover is cheap here, carry is not. A low-turnover long-index rule is a risk reducer, not net-of-swap alpha.
**Next step:** in every index-trend draft, sweep the rebalance weekday and report the carry drag explicitly.

## Good places for future searches
- https://assetwhisper.com/ — 2026, careful single-rule tests with window honesty (opened).
- https://www.pyportfolios.com/research/ — crossover tests with execution lag and costs (opened).
- https://indicatoredge.io/strategy/idx-gdaxi — OOS-with-costs hurdle table for the DAX (opened).
- https://xfinlink.com/blog/golden-cross-50-200-moving-average-backtest-python — 8-ETF study (snippet; open next time).
- https://concretumgroup.com/ — turnover-control and trend-on-stocks research (snippet so far).
- quantconnect.com/forum — JS shell behind sign-in (blocked); alphaarchitect.com 403, prorealalgos 404 (try archive or curl_cffi).

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `index_sma200_timing` (strategy): Imported: `strategies/index_sma200_timing/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `index_golden_cross` (strategy): Not imported (invalid): dry run: never fires: true on 0 of 1546 US500 H4 bars in the last year (a condition that can't be true? sr_levels' support is always below the close and resistance above: a break is `close < sr.support[1]`)
