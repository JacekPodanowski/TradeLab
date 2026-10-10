# tv-us500-ger40-daily-swing-scripts
Searched: TradingView open-script listings + single pages (in.tradingview.com; spx/us500/nas100/ger40/dax
tags), QuantConnect strategy library + forum, Quantpedia screener, GitHub API, one websearch. Result: 5 items.
Blocked or empty: GER40 tag on TradingView is empty, DAX tag thin; QuantConnect forum is a JS shell behind
sign-in (noted in locked.md); Quantpedia screener detail pages are subscription-walled; no open TradingView
%%script or listed source publishes a trade count or net result with costs — every TradingView "trades"
below is "unknown" unless stated, and "performance" claims are marketing until the tester runs.

## 1 · FORMATION · Down week on an index → the next week tends to rise
**Rules:** index futures/ETFs, weekly bars. Buy the close of a week that closes below the previous week's
close; sell the close of the following week. Long only (a long+short variant was also swept). "Business
Kurl" period: the bounce is expected inside one week.
**Source:** StatOasis, "Weekly Mean Reversion Strategy: 22,680 Backtests on Index Futures — and the Filter
I Published Was Overfit", https://statoasis.com/overfit/research/a-simple-weekly-mean-reversion-strategy-for-index-futures
**Evidence:** 6 markets, 19-33y. ES (S&P futures): 434 down-week trades, win 58.1%, PF 1.33, net +$172,488,
avg +$397; NQ: 430 trades, win 55.4%, PF 1.36; SPY (1993–): 761 trades, win 58.2%, PF 1.44, avg +$123.
Price retraced through the down week's own close within a week on 96.5% of ES cases; average one-week gain
0.220% (ES) / 0.351% (SPY). Underperformed buy-and-hold in money on all 6, but cut worst drawdown (SPY
19.58% vs 55.91%). The authors then ran 22,680 variants (3,780/market): the published volume filter was
overfit (1st/139 on ES, 137th/139 on IWM). No cost model stated for "net profit" — verify.
**Critique:** the honest post-mortem is the point: a 58%-win 0.2-0.35%/week dip-buy exists, but every
"improve it" knob tested failed to transfer; win rate rises with a longer hold (till 75.6% at 21 weeks on
ES) without a return-per-drawdown gain. Costs unknown. It revisits our failed `nas100_down_week_long` (−0.07 R
excess, −0.09R after costs): new evidence is multi-market consistency + explicit per-trade economics.
**Survives costs?** Marginal. Gross 0.22-0.35%/week; US500 round trip ≈ 0.8 pts and a week-long long pays
≈ −7 pts of swap; GER40 pays ≈ −3/night. The edge needs the gross weekly move to clear the swap stack — on
our costs expect ≈ breakeven; the drawdown-reduction is real but is a portfolio feature, not per-trade R.
**Next step:** test the exact weekly close-to-close rule on US500, GER40, NAS100 D1 bars (needs weekly-bar
aggregation / D1 as a trading timeframe — not in the vocabulary today, so no draft file). Treat a null on
our 3 indices as confirmation of the failed nas100_down_week_long line.
**File:** none (vocabulary gap: weekly-bar close aggregation; D1 cannot be the trading timeframe)

## 2 · STRATEGY · Daily IBS long-only mean reversion in the EMA252 uptrend
**Rules:** US500/NAS100 (source adapted for SPY/NDQ), D1 bar, long only. Entry at the day's close:
IBS = (close−low)/(high−low) < 0.2 AND close > EMA(252) (EMA optional, 0 disables). Exit: IBS > 0.9;
optional max-trade-duration days. America/New_York day.
**Source:** AlgoTradeKit, "IBS (Internal Bar Strength) Trading Strategy for SPY and NDQ",
https://www.tradingview.com/script/C6uAEwxB-IBS-Internal-Bar-Strength-Trading-Strategy-for-SPY-and-NDQ/
**Evidence:** none published — no period, trades, win rate or costs. "Defaults optimized for SPY/SPX and
NDQ/QQQ" is a claim, not a result.
**Critique:** an oversold-close reversion filtered by a 252-day EMA — the family (rsi2_reversion,
intraday_dip_recovery, ema_pullback) has failed for us repeatedly; the 252-day EMA is a bull-regime gate
that made long-only look good in 2023-26. IBS<0.2 on an index is a strong-bear-close event whose mean
bounce is real but small (see item 1's 0.2-0.35%/week frame).
**Survives costs?** Unknown. Day-to-week holds bear index swaps (−1/−0.2 US500, −3/−0.5 GER40 a night);
the bounce must clear the swap stack. Test before believing.
**Next step:** run the coded formation on US500/NAS100. The IBS>0.9 exit needs a conditional close the
engine lacks, so the draft tests the entry's claim (bottom-20% close above the 252-day EMA bounces).
**File:** formations/ibs_daily_oversold_uptrend.yaml

## 3 · FORMATION · Lower-Bollinger cross-back with green close and EMA confirmation bounces
**Rules:** SPY/NDQ, D1. Long: the close crosses back up through the lower Bollinger band (20, 2.0), the bar
closes green (close>open) and the close is above the long EMA (~50). Risk: ATR stop / ATR target (defaults
mult 1-3 stop, 2-5 target), optional break-even. Shorts mirror on the upper band but need ADX ≥ min (default
15-35). Properties: commission 0.03%, slippage 3 ticks, orders on close, pyramiding 0.
**Source:** exlux, "BB SPY Mean Reversion Investment Strategy",
https://www.tradingview.com/script/QJfC4zEj-BB-SPY-Mean-Reversion-Investment-Strategy/ (open-source)
**Evidence:** none — the author states "No performance claims". No period, trades or costs.
**Critique:** revisits our failed `bb_stretch_fade` (1,007 events, excess −0.03 R). The difference worth
testing: this waits for a close BACK through the band + green candle + EMA agreement (a confirmed bounce),
not a blind fade of a stretched close. The adaptive band-width (vol-of-vol) and re-arm engine are not
codable; long-bias through the equity bull inflates look-back impressions.
**Survives costs?** Same swap math as item 2. Mean reversion into an uptrend is the line that has cost us
most; the confirmation gate is a genuinely new twist, so test, but expect a null.
**Next step:** run the coded long side on US500/NAS100; short side (upper band + ADX gate, %-trail) in words.
**File:** formations/index_lower_bb_confirmed_bounce.yaml

## 4 · STRATEGY · EMA200 + Squeeze-Momentum trend-following swing (works on DAX D1/W)
**Rules:** SPX 4H/1D/W and DAX 1D/W (author lists BTCUSD 4H, gold/silver 1D, etc.). Entry A (pullback):
Squeeze Momentum (LazyBear) < 0 AND close > EMA(200) AND close > close[1] AND MACD hist < 0 AND hist rising.
Entry B (trend): close > EMA(200) AND Squeeze Momentum crosses below 0. Entry C (against-trend, off by
default): close < EMA(200) AND SM crosses below 0. Stop: Gatherio (chandelier) ATR stop; break-even at 1:1
R:R; risk 2.5%/trade. Exit: SM crosses above 0. Backtest context cited: SPX 1899-11-01 to 2023-02-16,
commissions 0.05% each side, slippage per broker.
**Source:** StrategiesForEveryone, "Investments/swing trading strategy for different assets",
https://www.tradingview.com/script/OePmdMFg/ (open-source)
**Evidence:** none published — no net result, no trade count; only the backtest context above.
**Critique:** the exit and both main entries hinge on the LazyBear Squeeze-Momentum line value, which our
engine's `squeeze` (on/fired/bars_on) does not give — so no faithful draft exists. It is a different rule
from the failed `squeeze_breakout` (that released a squeeze; this trades the momentum flip while above
EMA200) and from `ema_pullback` (this exits on a momentum cross, not an EMA touch). The 124-year context is
a backtest window claim, not evidence. Long-biased in a bull.
**Survives costs?** Hold horizons run days-to-months, so index swaps dominate; the ATR chandelier stop is a
structural stop (good) but slow systems have repeatedly cleared our cost bar only to lose anyway.
**Next step:** needs a `squeeze.momentum` output to code as written. Until then treat the entry-B condition
(close>EMA200 + momentum crosses below 0) as the testable core on GER40 daily.
**File:** none (vocabulary gap: LazyBear squeeze-momentum line value)

## 5 · NOT-TO-TRADE · Buying a −2% S&P/Nasdaq day and holding 10 days loses to buy-and-hold
**Rules:** at the close of a day that fell ≥2% vs the prior close, buy SPY/QQQ; sell exactly 10 trading
days later; sit in cash otherwise. Tighter variant (−3%, 5-day hold) tested too.
**Source:** investingpaths.com, "We Backtested 'Buy the Dip' on 9 Assets Including the S&P 500: It Lost to
the Market Every Time", https://investingpaths.com/buy-the-dip-backtest-reality
**Evidence:** SPY 1y: rule +6.8% vs buy-and-hold +20.2% (−13.4 pp); 3y +10.9% vs +70.8% (−59.9 pp). QQQ 1y
+22.8% vs +26.3% (−3.5 pp); 3y +55.8% vs +90.8% (−35.0 pp). Rule held the market only 12% (SPY) and 32%
(QQQ) of the year. Yahoo daily closes, July 2026. Individual stocks did sometimes win — with the honest
caveat that per-name results were coin-flips (GOOGL big loss next to AAPL big win).
**Critique:** short windows (≈ 13-40 dip days per window), no costs, and the mechanism (88% time-in-cash)
guarantees underperformance vs buy-and-hold in a rally — this is a timing-vs-cash test, not a bounce test.
It agrees with our failed `intraday_dip_recovery` (3,609 events, −0.14R after costs) — the new evidence is
the explicit SPY/QQQ arithmetic and the time-in-market diagnosis.
**Survives costs?** No — adding spread/slippage/swap to a rule already behind buy-and-hold.
**Next step:** archive; the only salvageable variant in this family is the down-**week** hold of item 1.
**File:** none (NOT-TO-TRADE)

## Good places for future searches
- https://in.tradingview.com/scripts/spx/?script_type=strategies (and /nas100/, /us500/): full rules +
  defaults in each description; only www 403s. GER40 tag empty, DAX tag very thin — use index-agnostic
  SPX/NDQ scripts and run them on GER40.
- https://statoasis.com/overfit/research/* : honest 22,680-variant overfit post-mortems with per-market
  trade/PF/win tables and explicit "what you can trust" conclusions — the best index-evidence format seen.
- https://investingpaths.com: dip/buy-and-hold comparisons with the mechanism diagnosed; short windows.
- https://quantpedia.com/screener/: free list of strategies with source-paper return/volatility; detail
  pages paywalled (subscription).
- https://www.quantconnect.com/forum: JS shell behind sign-in — retry Discourse endpoints (.json) if a
  specific index-D1/H4 thread is ever named; strategy library gave factor/rotation systems, most already
  in our failed lists (turn-of-month, opex week) or needing a holiday calendar (pre-holiday).

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #2 `ibs_daily_oversold_uptrend` (formation): Imported: `formations/ibs_daily_oversold_uptrend.yaml`, untested; the Lab tests it by itself
- item #3 `index_lower_bb_confirmed_bounce` (formation): Not imported (invalid): dry run: never fires: true on 0 of 1489 US500 H4 bars in the last year (a condition that can't be true? sr_levels' support is always below the close and resistance above: a break is `close < sr.support[1]`)
