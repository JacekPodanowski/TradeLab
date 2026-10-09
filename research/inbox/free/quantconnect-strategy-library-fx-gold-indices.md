# quantconnect-strategy-library-fx-gold-indices
Searched: QuantConnect strategy-library index (83 articles), QC research/tutorial pages, QC forum threads, one LEAN GitHub repo. Result: 5 items. Blocked or empty sites: `quantconnect.com/research` (JS shell, no server-side content); `quantconnect.com/tutorials` (no strategy-library links in the HTML). No 403/429 anywhere.

## 1 · STRATEGY · EURUSD H1 dual-trend + stochastic pullback (Eurodollars)
**Rules:** EURUSD, H1, 2008-01-01→2018-12-25. Long iff H1 SMA50 > SMA200 for ≥17 consecutive H1 bars AND D1 SMA7 > SMA21 for ≥4 consecutive days AND Stochastic D was ≤20 one bar ago and is >20 now, and flat, and <3 entries taken in this trend leg (counter resets when the H1 trend flips). Market entry sized 5,000 units, bracket TP +0.0007 (7 pips) / SL −0.0017 (17 pips); the opposite bracket is cancelled when one fills. Short symmetric (trend counters ≤ −17 / ≤ −4, D leaving 80 downward, TP −0.0007 / SL +0.0017). One position at a time, all liquidated at end. Trend counters and the 3-trades-per-trend cap are **not** expressible in our engine (no consecutive-bar counter, no per-trend cap).
**Source:** Johnson Shi (jgardezi), *Eurodollars: Using Failed Trend Reversals in EUR/USD Trend Trading*, MIT, https://github.com/jgardezi/Eurodollars — `src/algorithm.py`, `README.md`, `LICENSE` all read (rules above are from the code, not the prose).
**Evidence:** LEAN backtest, EURUSD H1, 2008→2018-12-25, $1,000 start; README claims $10,000+ ("938%") and a **profit-loss ratio 7:17**. Trade count, win rate, Sharpe, drawdown: **unknown** — they exist only in `img/perf.png` / `img/stats.png` (images, not read). Costs: `SetBrokerageModel(FxcmBrokerage)` set in code, but **no cost value is stated anywhere** (unknown); swap not modelled. No out-of-sample split — the README says the rules were tweaked over "several days" of reading trading content.
**Critique:** a hobby repo tuned on the whole period; the headline is a single unverified image; no trade count means no expectancy; the 7-pip target was chosen after looking at the market.
**Survives costs?** Marginal, and arithmetic says so: our EURUSD round trip = 0.00002 + 0.00007 + 0.00002 = **1.1 pips = 15.7% of the 7-pip target** (the 20-25% warning is close). With the source's own 7:17 average win/loss, expectancy after costs = 24·w − 18.1 pips → **needs w > 75.4%**. Testable either way; that is the number to check first.
**Next step:** run it as coded on EURUSD H1 and report win rate vs the 75.4% bar; if it fails, archive it beside `ema_pullback`. **Revisits the failed `ema_pullback` / `donchian_trend` family** (trend filter + pullback entry); what is new here is the source-level rule set, the fixed 7/17-pip bracket and the cost arithmetic above — not a new market thesis.

```yaml
# strategies/eurusd_stoch_trend/v1.tsf.yaml
tsf: "1.0"
meta:
  id: eurusd_stoch_trend
  version: 1
  name: EURUSD H1 Dual-Trend Stochastic Pullback (Eurodollars)
  author: jgardezi
  created: 2026-10-07
  scope: {type: general}
  description: >
    [GENERAL] EURUSD H1, rules copied from github.com/jgardezi/Eurodollars src/algorithm.py (MIT):
    H1 SMA50/200 + D1 SMA7/21 trend, stochastic leaves oversold/overbought, 7-pip TP, 17-pip SL.
    Missing vs source: >=17-bar / >=4-day consecutive-trend counters (approximated by the value
    N bars back) and the 3-entries-per-trend cap.
  tags: [trend, pullback, fx]
  lineage: {parent: null, origin: lab, changes: []}
market:
  symbols: [EURUSD]
  timeframes: [H1]
  context_timeframes: [D1]
session:
  timezone: UTC
  days: [mon, tue, wed, thu, fri]
  entry_windows: [["00:00", "23:59"]]
  max_hold: "5d"
params:
  tp_pips: 7
  sl_pips: 17
indicators:
  f_h1:  {fn: sma, length: 50}
  s_h1:  {fn: sma, length: 200}
  f_d1:  {fn: sma, length: 7, tf: D1}
  s_d1:  {fn: sma, length: 21, tf: D1}
  stoch: {fn: stoch, k: 9, d: 5}   # unverified arg names; source is QC STO(9, 9, 5)
open:
  long:
    trigger: "f_h1 > s_h1 and f_h1[17] > s_h1[17] and f_d1 > s_d1 and f_d1[4] > s_d1[4] and stoch.d > 20 and stoch.d[1] <= 20"
    order: {type: market}
  short:
    trigger: "f_h1 < s_h1 and f_h1[17] < s_h1[17] and f_d1 < s_d1 and f_d1[4] < s_d1[4] and stoch.d < 80 and stoch.d[1] >= 80"
    order: {type: market}
  max_per_day: 1
  one_position: true
close:
  stop_loss: {pips: $sl_pips}      # unverified key: source brackets a fixed 17-pip stop
  take_profit: {pips: $tp_pips}    # unverified key: source brackets a fixed 7-pip target
risk:
  size: default
```

## 2 · STRATEGY · USDJPY Ichimoku Tenkan/Kijun switch (long USDJPY vs long EURUSD)
**Rules:** Ichimoku(9, 26, 17, 52, 26, 26). Buy USDJPY when Tenkan-sen crosses above Kijun-sen; liquidate when Tenkan crosses below. The second sleeve holds EURUSD whenever USDJPY is flat (Tenkan < Kijun), i.e. the pair is always long one of the two; correlation USDJPY/EURUSD −0.7788 (2020-11-02→2024-11-01). Adding Senkou Span A/B as a further filter "significantly decreased trades and profits", so only Tenkan/Kijun are used. Resolution: **unknown** (the post never states it; 9/26 are classic daily settings). No stop loss, no target — the cross is the only exit. Ichimoku is not in `vocabulary.md`; Tenkan = (highest(9)+lowest(9))/2 and Kijun = (highest(26)+lowest(26))/2, so the lines are derivable, but a **close-on-cross exit** is not expressible (no `close.trigger` in our engine).
**Source:** Anastasia, *Increasing Sharpe ratio in Forex trading*, QuantConnect research post, https://www.quantconnect.com/forum/discussion/18235/increasing-sharpe-ratio-in-forex-trading/ (post + Jared Broad's parameter question + Stahl 926's re-run, all read).
**Evidence:** backtest 2020-11-01→2024/2025 on $1,000,000: USDJPY sleeve Sharpe **0.906**, return 43.16%, win rate 89%, max DD 5.8%, **no fees**; rotation sleeve Sharpe **1.032**, return 60.64%, "works 76% of the time", correlation −0.7788. Third-party re-run with `InteractiveBrokersBrokerage` on 2020-11-01→2025-02-27: **fees 1,856 vs 0, annual return 13.2% → 8.4%, max DD −5.8% → −10.7%**. Trade count and period resolution: unknown. Out of sample: none — one in-sample window.
**Critique:** the whole edge may be the one-way USDJPY regime (104.58 → 151.98 over the window, +45%); the author says so explicitly ("the only assumption is that USDJPY rises on average"). The 89%/76% "win rates" look like period-in-position counts, not trade wins. No stop means unbounded adverse moves between crosses.
**Survives costs?** Yes on the commenter's numbers — USDJPY round trip is 0.003 + 0.0105 + 0.003 = **1.65 pips**, long swap is 0, and a fee-included 8.4%/yr with −10.7% DD still clears zero — but only inside that trend regime. Revisits the failed `utbot_stc_h1` / `supertrend_adx` family (H1/D1 trend-switch indicator); the new evidence is a **fee-included third-party re-run**, which none of our archived trend systems had.
**Next step:** test Tenkan/Kijun cross as a formation first (does a 9/26 cross predict forward returns on USDJPY after 1.65 pips?), then as a long-only switch; run it flat-to-short too as the expressible version of the EURUSD rotation. State plainly if the 2020-2024 window drives it.

## 3 · RULE · Read every QuantConnect number through its "Total Fees" line
**Rules:** before quoting any QC backtest or research result, read `Total Fees`. If it is `$0.00` the figure is gross of costs and cannot be compared with ours; QC library articles state no cost value at all.
**Source:** Stahl 926's re-run in the thread above (https://www.quantconnect.com/forum/discussion/18235/increasing-sharpe-ratio-in-forex-trading/); QC strategy-library article pages (e.g. https://www.quantconnect.com/learning/articles/investment-strategy-library/the-dynamic-breakout-ii-strategy).
**Evidence:** one brokerage-model line changed a real post's result from 13.2%/yr, DD −5.8%, fees 0 → 8.4%/yr, DD −10.7%, fees 1,856 (**−36% return, drawdown nearly doubles**). All four library articles read this pass (commodities trend following, improved commodity momentum, Dynamic Breakout II, FX risk premia, FX mean-reversion+momentum) report Sharpe/return with **no fee figure**. An XAUUSD H1 community backtest surfaced in search snippets (`quantconnect.com/terminal/cache/embedded_backtest_4b5260…`, snippet only, not fetched) shows `Total Fees $0.00` next to a 17.6% CAGR / Sharpe 0.899 headline.
**Critique:** a QC number without `Total Fees` is not evidence; QC's default fee model charges nothing, and spread on FX/gold is not in the headline either.
**Survives costs?** N/A — this is how we decide what to believe.
**Next step:** add `Total Fees != 0` to the acceptance gate for anything quoted from QuantConnect.

## 4 · NOT-TO-TRADE · Monthly commodities trend following (the "Two Centuries" rule) is negative
**Rules:** for each of 7 continuous futures (WTI, Henry Hub gas, corn, wheat, sugar, live cattle, copper), at each month start compute s = (month close − EMA of month closes, decay 5) / volatility, volatility = EMA of |monthly Δclose|, decay 5; hold ∝ sign(s)/volatility, leverage 3× per contract, daily-resolution continuous futures, 150-day warm-up, rebalanced monthly.
**Source:** QuantConnect, *Commodities Futures Trend Following*, https://www.quantconnect.com/learning/articles/investment-strategy-library/commodities-futures-trend-following (article text + code read).
**Evidence:** 2010-01→2020-01 on 7 futures: **Sharpe −0.131** vs SPY 0.805, information ratio −0.767, alpha 0.003. Trade count: unknown. Costs: not stated (see item 3). No out-of-sample split; the article's own conclusion is that the paper's trend signal "no longer provides alpha". Basis: Lempérière et al. 2014, whose claim runs 1790-2013.
**Critique:** the pool is not our pool (only WTI overlaps), continuous-futures back-adjustment and roll are unmodelled, and the paper's edge lives in centuries the backtest does not cover.
**Survives costs?** No: the gross Sharpe is already below zero, and a monthly hold on XTIUSD/XAUUSD would add spread plus swap on top. **Revisits the `Time series momentum` lead and the live `tsmom_12m` strategy** — this is new evidence (an independent QC replication, 2010-2020, negative) against monthly trend on commodities.
**Next step:** do not spend budget on monthly sign-of-EMA trend on XTIUSD/XAUUSD; keep `tsmom_12m` as FX-only and let its own test decide.

## 5 · NOT-TO-TRADE · QuantConnect's FX strategy library: three exact strategies, all ≤ 0
**Rules (as coded in the articles):** (a) *Risk Premia in Forex* — skewness of closes over an unstated lookback on EURUSD/AUDUSD/USDCAD/USDJPY, long if skew < −0.6, short if skew > +0.6, equal weights, rebalanced weekly. (b) *Combining Mean Reversion and Momentum in FX* — OLS on 3-month momentum + deviation-from-mean factors over all prior daily data, 4 pairs, monthly rebalance. (c) *Dynamic Breakout II* — lookback N adapts daily (N ← round(N·(1 + Δvol/vol)) on the std of 30 closes, clamped 20-60); long when yesterday's close is above the N-bar EMA-Bollinger(2σ) upper band **and** the ask is above the N-bar highest high; exit at the N-bar mean close of the bar after entry (the code re-reads history each bar); short symmetric.
**Source:** https://www.quantconnect.com/learning/articles/investment-strategy-library/risk-premia-in-forex-markets · .../combining-mean-reversion-and-momentum-in-forex-market · .../the-dynamic-breakout-ii-strategy (all three fetched).
**Evidence:** (a) **−0.330%/yr over a decade** (lookback value unknown — the article shows `self.lookback` without its value; fees unknown). (b) three windows, all negative: 2013/06-2016/06 **−1.938%, Sharpe −0.056, DD 19.8%**; 2015/06-2017/06 −4.008%, −0.171, 21.7%; 2012/06-2016/06 −0.958%, −0.013, 19.7% — while the article's own abstract still quotes the *paper's* "11% a year, 0.8 Sharpe, 11% DD". (c) EURUSD 6y: **+2.3%/yr, Sharpe 0.31, max DD ~14%**; GBPUSD 2010-2016: **negative annual return, DD ~19%**; fees unknown, trade counts unknown.
**Critique:** QC's own text is the trap here — the abstract sells the source paper, the results table reports the replication, and they disagree. All three are single in-sample runs with no fee line, no trade count and no placebo.
**Survives costs?** No for (a) and (b) — they are zero before costs. (c) at +2.3%/yr and Sharpe 0.31 is below any plausible fee drag; its adaptive-lookback idea (volatility scales N between 20 and 60) is the only part worth keeping as a filter on a breakout test.
**Next step:** archive all three; do not re-test. If the adaptive lookback is wanted, test it as a filter on an existing breakout strategy, not on its own.

## Good places for future searches
- https://www.quantconnect.com/learning/articles/investment-strategy-library/ — index of all 83 library articles; every slug is `/learning/articles/investment-strategy-library/<kebab-title>`, and each page carries code + a results paragraph (check `Total Fees`, item 3).
- https://www.quantconnect.com/forum/discussion/18235/increasing-sharpe-ratio-in-forex-trading/ — QC research posts carry the parameters in comments and, here, a fee-included re-run by a reader.
- https://github.com/jgardezi/Eurodollars — MIT LEAN algorithm, rules readable in one file; a template for extracting exact QC-style rules from code rather than prose.
- https://www.quantconnect.com/learning/articles/investment-strategy-library/improved-momentum-strategy-on-commodities-futures — Baltas-Kosowski TSMOM-CF (continuous signal, Yang-Zhang vol, correlation leverage); slower than our book but the three fixes are reusable as filters.
- https://www.quantconnect.com/forum/discussion/20960/institutional-xauusd-tokyo-range-liquidity-sweep-engine-76-wr-1-dd/ — snippet only (not fetched): claims 76% WR / 1% DD on a Tokyo-range sweep-and-fade; that is the already-failed `asian_range_judas_swing` family, so do not re-test it.

## TradeLab draft check

Python ran `tradelab validate` on each draft block (a formation as the Formationer compiles it). Valid = it compiles, not that it codes the item's claim: the Manager checks that (MANAGER.md task 4).

- `strategies/eurusd_stoch_trend/v1.tsf.yaml`: valid (compiles): review it against the item's Rules

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `eurusd_stoch_trend` (strategy): Imported: `strategies/eurusd_stoch_trend/v1.tsf.yaml`, untested; the Lab tests it by itself
