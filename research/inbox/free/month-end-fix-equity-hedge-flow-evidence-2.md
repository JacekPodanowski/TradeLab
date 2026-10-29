# month-end-fix-equity-hedge-flow-evidence-2
Searched: SSRN/NBER/MPRA/ECB papers on the London 4pm month-end fix (Melvin & Prins 2015, Evans 2018, Ito & Yamada 2017, Marsh et al. 2017, Krohn et al. 2024). Result: 3 items. Blocked or empty sites: ScienceDirect full text paywalled (abstract only); SSRN not opened.

## 1 · NOT-TO-TRADE · Month-end hedge-flow momentum (selling USD into the fix)
**Rules:** on the last trading day of the month, if the month's equity market rose (relative to others), sell USD / buy the appreciating currency in the 15:00-16:00 London window; no fixed stop or target specified by sources (momentum into the fix). Timeframe M1-M5; symbols EURUSD, GBPUSD, USDJPY and other G10 USD pairs.
**Source:** Melvin & Prins (2015), "Equity hedging and exchange rates at the London 4 p.m. fix", Journal of Financial Markets 22, 50-72 (https://www.sciencedirect.com/science/article/pii/S1386418114000779); TradeLab archive (usd_month_end_hedge_flow, fix_hedge_usd_base/quote).
**Evidence:** Melvin & Prins: 10% monthly equity appreciation predicts 14 bp of currency depreciation in the 15:00-16:00 London hour on the last day (2004-2012, 10 currencies, R^2 0.03); 72% of that move reverses by noon the next day; month-end NBFI order flow 1.39x (NZ) to 2.36x (Eurozone) vs the prior non-month-end week; ~$2.5bn EUR traded at the fix for a 5% equity move. TradeLab already archived usd_month_end_hedge_flow (only 5 of 11 years positive) and both fix_hedge formations (-0.20R and -0.24R after costs on 480 and 360 events).
**Critique:** the flow is real but dealers pre-hedge and front-run it (Marsh et al. 2017); Melvin & Prins note the move is at least partially priced in ahead of time; the effect reverses, so a momentum holder is left holding the reversal.
**Survives costs?** No. Already failed TradeLab tests; the reversal (72%) consumes the 14 bp move before costs, and CFD round trips (EURUSD ~1.1 bp) take the rest.
**Next step:** do not trade the flow direction; test the post-fix reversal instead.

## 2 · FORMATION · Month-end post-fix reversal (contrarian)
**Rules:** on the last trading day of the month (trading_days_to_month_end()==0), at the 16:00 London bar, if the 15:00-16:00 move exceeds 0.5 ATR (close[1] vs open[60]), expect a reversal over the next 15 bars: long if the pre-fix move was down, short if it was up. Traded with a 1-ATR stop and a 1.0-ATR target. Timeframe M1/M5; symbols EURUSD, GBPUSD, USDJPY.
**Source:** Ito & Yamada (2017), "Did the Reform Fix the London Fix Problem?", NBER WP 23327 (https://www.nber.org/system/files/working_papers/w23327/w23327.pdf); Melvin & Prins (2015).
**Evidence:** Ito & Yamada: a contrarian strategy (take the opposite side after the fix to the pre-fix move) is profitable after the bid-ask spread at month-end on EUR/JPY, EUR/USD, USD/CHF and USD/JPY, both before and after the February 2015 reform (the 1-minute edge disappeared post-reform, the 15-minute edge strengthened); no profitability intra-month. Melvin & Prins: 72% of the pre-fix move reverses by noon the next day. Marsh et al. (2017): dealers accumulate excess positions pre-fix and liquidate them for profit during the fix.
**Critique:** needs the pre-fix direction, which is known at entry; edge may be arbitraged by dealers and algos; post-reform 1-minute edge is gone; monthly events make annualised Sharpe ratios misleading (Ito & Yamada flag this); our three symbols are a subset of those tested.
**Survives costs?** Uncertain but testable. Reversal magnitudes are 4-7 bp on the major pairs vs CFD round trips of ~1.1 bp (EURUSD) to ~6 bp (USDJPY spread+commission+slippage), so a 15-minute hold on a move above 0.5 ATR may survive; the filter selects the larger moves.
**Next step:** backtest the formation on 10 years of M1 bars; check year-by-year stability.
**File:** formations/month_end_post_fix_reversal.yaml

## 3 · RULE · Month-end fix hedging parameters (context, not a trade)
**Rules:** window 15:00-16:00 London, last trading day of the month; the currency of the appreciating equity market depreciates into the fix; size 14 bp per 10% monthly equity move; 72% reversion by noon the next day; NBFI month-end flow 1.39-2.36x; ~$2.5bn EUR at the fix for a 5% equity move. Pairs studied: AUD, CAD, CHF, EUR, GBP, JPY, NOK, NZD, SEK (vs USD); contrarian profits documented on EUR/JPY, EUR/USD, USD/CHF, USD/JPY. Dealers pre-hedge (Marsh et al.); post-2015 reform volumes subdued but the reversal persists at the 15-minute horizon.
**Source:** Melvin & Prins (2015); Ito & Yamada (2017); Evans (2018), "Forex Trading and the WMR Fix", J. Banking & Finance 87 (https://mpra.ub.uni-muenchen.de/81583/); Marsh, Panagiotou & Payne (2017) (https://www.norges-bank.no/contentassets/619c8b75e1ed4ba691e8ad6a006855e6/39-panagiotou---the-wmr-fix-and-its-impact-on-currency-markets-.pdf); Krohn et al. (2024), "Foreign Exchange Fixings and Returns around the Clock", J. Finance (https://onlinelibrary.wiley.com/doi/full/10.1111/jofi.13306).
**Evidence:** as above plus Evans (2018): atypically large pre- and post-fix moves in all 21 pairs every year 2004-2013, worst at month-end; significant negative serial correlation pre/post fix. Krohn et al. (2024): ~2 bp run-up to the Tokyo/European fixes and reversal, returns maximised when reversal points align with fixing times.
**Critique:** academic samples are 2004-2013, mostly pre-reform; effect size small relative to costs; may have decayed with algorithmic trading.
**Survives costs?** The flow itself does not (item 1); the reversal might (item 2).
**Next step:** use as a filter/context for the month-end reversal formation; do not trade the flow direction.

## Good places for future searches
- https://www.nber.org/system/files/working_papers/w23327/w23327.pdf — Ito & Yamada: reform, Table 2 profits by pair, pre-hedge model.
- https://mpra.ub.uni-muenchen.de/81583/1/MPRA_paper_81583.pdf — Evans 2018: 21 pairs, tail probabilities, negative serial correlation.
- https://www.norges-bank.no/contentassets/619c8b75e1ed4ba691e8ad6a006855e6/39-panagiotou---the-wmr-fix-and-its-impact-on-currency-markets-.pdf — Marsh et al. 2017: dealer pre-hedging and liquidation.
- https://onlinelibrary.wiley.com/doi/full/10.1111/jofi.13306 — Krohn et al. 2024: ~2 bp at Tokyo/European fixes.
- https://www.ecb.europa.eu/events/pdf/conferences/131216/Third_FX_Workshop_MELVIN_PRINS_Equity%20hedging%20and%20exchange%20rates%20Nov%202013.pdf — Melvin & Prins 2013 presentation: 14 bp, 72% reversion, NBFI flows.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (EXECUTOR.md task 4). Items without a draft: review as usual.

- item #2 `month_end_post_fix_reversal` (formation): Imported: `formations/month_end_post_fix_reversal.yaml`, untested; the Lab tests it by itself
