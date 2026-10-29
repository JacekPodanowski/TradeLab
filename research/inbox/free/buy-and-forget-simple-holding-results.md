# buy-and-forget-simple-holding-results
Searched: web search on long-run buy-and-hold (S&P 500, gold, FX), 200-day MA trend filter, annual rebalance vs buy-and-hold. Result: 5 items. Blocked or empty sites: none.

## 1 · NOT-TO-TRADE · Plain buy-and-hold of one equity index (S&P 500) on our CFD book
**Rules:** buy once, hold indefinitely, no stop, no target; entry cost only (one spread + commission). Applies to any equity index CFD; on our book NAS100/US500.
**Source:** StatOasis S&P 500 drawdowns since 1871 (statoasis.com); Lician 1926-2025 returns; Pomegra buy-and-hold drawdowns.
**Evidence:** S&P 500 ~10.5% nominal / ~7% real annualised since 1926; 73% of calendar years positive; 100% of rolling 15+yr periods positive (worst 10yr -1.4% annualised). Drawdowns: 86% in 1929-32, 49% 2000-02, 57% 2007-09; recovery from 1929 took 25 yrs price-only, 15.3 yrs total return. 82% of months spent below a prior high.
**Critique:** winner's history (Japan 34 yrs underwater); monthly windows overlap; total-return basis flatters vs price-only; CFD swaps not in these stats.
**Survives costs?** No for our book. Entry cost is trivial but NAS100/US500 long swap is -3.5/-1.0 per night, i.e. ~-1,278 / -365 per year on a 1-point move, which compounds to a large negative carry over a multi-year hold; our engine's max_hold is days, not years. Cash/ETF buy-and-hold is a different product.
**Next step:** treat as the benchmark only; do not code as a strategy. Any "hold for years" idea must account for swap in costs.md.

## 2 · NOT-TO-TRADE · Gold as a standalone buy-and-hold growth asset
**Rules:** buy gold once, hold indefinitely, no stop. Symbol XAUUSD (or GLD-like).
**Source:** StakeMyGold 55-yr gold study (stakemygold.com); Investopedia; WGC/SSGA gold papers.
**Evidence:** Gold 9.0%/yr nominal, 4.9% real 1971-2025 vs stocks 11.1%/yr; 62% crash 1980-99 took 26 yrs nominal / 45 yrs real to recover; only 59-64% of 10-20yr windows beat inflation vs stocks 89-100%. Five 20%+ drawdowns since 1971.
**Critique:** monthly-average prices; survivorship of one asset; recent 2020s strength may inflate the headline.
**Survives costs?** No as a return engine. XAUUSD long swap -0.45/night adds to the carry; gold beats inflation only ~2 in 3 windows. Use 2-10% as a diversifier (SSGA: 10% GLD cut max DD ~400 bps) rather than a core hold.
**Next step:** no gold buy-and-hold strategy; keep gold only inside multi-asset rules or as a regime/diversifier filter.

## 3 · RULE · 200-day SMA risk-on/risk-off filter (plain trend filter)
**Rules:** hold the asset when close > 200-day SMA, else cash/T-bills; check daily/monthly; no stops. Symbols: equity indices (US500/NAS100).
**Source:** Foltice & Dolvin, J. Wealth Management 2021 (200-day SMA, 1962-2020); OSM moving-average study; TOS Indicators SPX 2004-2024; sma200.trade 2010-2026.
**Evidence:** Foltice/Dolvin: excess returns up to 0.58%/yr after marginal cost, higher Sharpe for almost all 200-day variants, best in negative markets. OSM: 200-day slightly worse raw return than buy-and-hold but better risk-adjusted; buy-and-hold won raw return in every decade tested. sma200.trade 2010-2026: SPY 12.8% -> 9.5% annual, Sharpe 0.91 -> 0.79, max DD 34% -> 24%; QQQ 19.1% -> 12.4%, DD 35% -> 23%. Faber-style monthly 200-day (1952-2011): 10.66%/yr vs 9.49% with about half the volatility.
**Critique:** results depend heavily on period (bull markets punish the filter); monthly vs daily choice changes outcome; no multiple-testing correction on MA length sweeps; transaction costs and whipsaw in choppy markets under-stated.
**Survives costs?** Borderline. The filter's edge is drawdown reduction, not return; on our CFD book each round trip pays spread+slippage+swap, and whipsaw months can erase it. Worth testing on H4 with a long MA as a regime gate, not as a standalone.
**Next step:** test as a gate on existing trend strategies; draft filed.
**File:** strategies/trend_filter_200dma_h4/v1.tsf.yaml

## 4 · RULE · Annual (periodic) rebalancing of a multi-asset portfolio vs buy-and-hold
**Rules:** hold fixed weights across assets; rebalance to target weights once a year (or monthly/quarterly); no trend filter.
**Source:** jfi-aof.org "Buy and Hold Versus Annual Rebalancing" (stochastic simulation); QuantPedia strategic-rebalancing note; ITA Wealth 16-yr core portfolio.
**Evidence:** Rebalanced (RB) Sharpe = 1.094 x buy-and-hold (BH) Sharpe, R2 .989; RB wins risk-adjusted ~82% of the time and ending value 55.3% of the time; BH wins ending value 44.7% and risk-adjusted 17.6%. ITA Wealth 4-asset 16yr: annual rebalance raised CAGR 8.54% -> 9.33% and Sharpe 0.79 -> 0.91; monthly 9.61%. QuantPedia: monthly-rebalanced 60/40 had max DD ~5pp worse than buy-and-hold in 2007-09; rebalancing sells winners and can deepen drawdowns in trending crises.
**Critique:** single 16-yr bullish window (ITA); simulation not out-of-sample; transaction costs and taxes excluded in most; "rebalancing premium" shrinks after costs.
**Survives costs?** Yes-ish but only as a portfolio-level rule, not a single-symbol trade. On our CFD book, rebalancing across symbols means multiple round trips and swaps; the premium is small (Sharpe +~0.1) and may not cover costs for frequent rebalances. Prefer annual over monthly.
**Next step:** not a tradeable strategy in our engine (multi-asset allocation); keep as a portfolio-construction note. Annual frequency only.

## 5 · NOT-TO-TRADE · Buy-and-hold of a major FX pair
**Rules:** buy one major FX pair (EURUSD/GBPUSD/USDJPY) and hold indefinitely; no stop.
**Source:** investwealth.com FXE 2005-; Price Action Lab 7-pair trend-following 1990-2023; DailyForex range study 2000-.
**Evidence:** EUR/USD (FXE) buy-and-hold CAGR ~0.0% since 2005 with -43.3% max DD. Major-pair trend-following breakouts 1990-2023: 4.6%/yr, Sharpe 0.25, 55.6% max DD, unprofitable after 2011. Carry trade (not buy-and-hold) is the FX premium; pure spot hold has no equity risk premium.
**Critique:** FXE is an ETF with its own costs; spot FX has no dividends; time window matters.
**Survives costs?** No. FX majors have no long-run appreciation to harvest; swap dominates (EURUSD long swap -0.00007/night, GBPUSD -0.00004) and spread+commission on entry/exit eat the tiny drift. Range/mean-reversion edges vanish after costs (DailyForex: costs wipe ~1/3 to 1/2 of daily return).
**Next step:** no FX buy-and-hold strategy; FX exposure only via carry/momentum rules with explicit cost modelling.

## Good places for future searches
- https://statoasis.com/overfit/research/sp500-drawdowns-since-1870 — full S&P 500 drawdown/recovery tables with periods.
- https://chartrow.com/visuals/long-run — 156-yr real returns and holding-period odds.
- https://sma200.trade/articles/sma200-vs-buy-and-hold — clean SMA200 vs buy-and-hold table 2010-2026.
- https://jfi-aof.org/index.php/jfi/article/download/8384/7567 — rebalancing vs buy-and-hold stochastic study.
- https://walkforwardhq.com/download/files/buy_and_hold_vs_survivors.csv — buy-and-hold vs survivors per symbol.
EOF
wc -l /work/results/buy-and-forget-simple-holding-results.md

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (EXECUTOR.md task 4). Items without a draft: review as usual.

- item #3 `trend_filter_200dma_h4` (strategy): Imported: `strategies/trend_filter_200dma_h4/v1.tsf.yaml`, untested; the Lab tests it by itself
