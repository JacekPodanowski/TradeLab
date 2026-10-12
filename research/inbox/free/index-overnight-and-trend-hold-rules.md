# index-overnight-and-trend-hold-rules
Searched: KruegerAlgorithms CFD cost studies, MQL5 articles, trading blogs (YuRa, TraderMarkus). Result: 5 items. Blocked or empty sites: quantifiedstrategies.com (reCAPTCHA wall; its Turnaround Tuesday rule read via a secondary source).

## 1 · NOT-TO-TRADE · Long-only overnight on index CFDs nets about zero
**Rules:** buy at each daily cash close and sell at the next open, every night (US SPX/NDX/Dow via SPY/QQQ/DIA, and DAX). The claim is that index returns arise overnight.
**Source:** KruegerAlgorithms, "The Overnight Effect Is Measurable, but With CFDs Each Night Nets About Zero, and Buy and Hold Beats It", kruegeralgorithms.com/en/research/overnight-effect-not-tradable-with-cfds (2026-10-05) — opened.
**Evidence:** US 4,778 days 2000–2018 + 1,949 holdout 2019–2026, DAX 4,822 + 1,972. Gross night +3.22 bps (t 4.13, US search) and +2.67 (DAX); with 2 bps spread+slippage and the Pepperstone swap (1.5–2.1 bps/night, triple Friday) long-every-night nets −0.68 bps (t −0.88) US search, −0.03 US holdout, −0.96/+0.19 DAX (all |t| ≤1.4). "Only after high VIX" is also ~zero. Buy-and-hold as a CFD is ahead in all four samples. Futures (no swap, modelled) would keep +1.0–2.2 bps.
**Critique:** official ETF/index prices, not CFD fills — so the CFD result is optimistic and still zero; swap model applies one current rate to up to 61 years; dividends credited at 70%; fat night tail (−8% to −10% worst nights).
**Survives costs?** No — 3–4 bps/night gross is fully eaten by ~2 bps spread + 1.5–2.1 bps swap. Same conclusion as the failed `nas100_overnight_drift` (K-indices-001), now with an explicit CFD swap and a separate 2019–2026 holdout.
**Next step:** close the overnight-only family for cash CFDs. Re-test only on a swap-free (futures) CFD, where the measured gross is +1–2 bps.

## 2 · RULE · A multi-day index-CFD hold loses a median 62–70% of its move to financing
**Rules:** overnight financing = nights × notional × (reference rate ± 2.5%) / 360, per calendar night, triple on Friday (Wednesday for gold). Not a filter but the cost every multi-day rule must clear.
**Source:** KruegerAlgorithms, "Swing Patterns on CFDs: Financing Eats a Median 62–70% of the Move...", kruegeralgorithms.com/en/research/swing-patterns-daily-weekly-after-cfd-financing (2026-10-05); Jan Kahlert, MQL5 article 23469, "Honest Backtesting of Swing Strategies on Index CFDs", mql5.com/en/articles/23469 (2026-09-15) — both opened.
**Evidence:** median long rule at 5 days: gross +17.5 bps, financing −10.8, dividends +3.5 → +6.6 bps net; at 10 days financing takes 70%. Long Friday→Monday: gross −0.15, three nights of swap −5.5 → −7.95 bps (t −5.8). 6,628 daily/weekly tests, 119 at q ≤ 0.10 — 99 negative, 20 positive. MQL5 real MT5 run, 424 round-trips 2020–2026, avg hold ~4 nights: swap −6,902 vs gross +15,630 = 44.2% of gross; per symbol NAS100 24%, US30/US500 46%, DE40 ≈71× gross. Broker long financing 4.7–9.9% p.a.; a POINTS-mode swap implies −25% to −33% p.a. at 2019–2020 price levels. Forward (swap-free) CFDs beat cash CFDs after ~1 night for US500/NAS100/US30/GER40.
**Critique:** today's 2.5% surcharge applied to up to 61 years (no CFDs existed early); spreads assumed 4–6× today's; the multi-year US history is essentially one draw.
**Survives costs?** This is why most multi-day index rules don't: a holding rule needs a gross edge ≳4× the round-trip cost plus ~1.5–2.1 bps per night. Prefer the swap-free futures CFD beyond one night.
**Next step:** add a financing line to every multi-day backtest, and test the cash↔futures-CFD switch at the ~1-night breakeven.

## 3 · RULE · A daily-200-MA trend-hold is drawdown insurance, not excess return
**Rules:** at the month-end close, if the index closes above its 200-day SMA buy at the next open; if below, sell at the next open. Long-only, one position, twelve checks a year.
**Source:** Trader Markus, "Timing the Nasdaq 100 index (QQQ)", tradermarkus.com/timing-the-nasdaq-100-index-qqq/ (2021, with a 2026 update) — opened.
**Evidence:** QQQ 2000–2021 (TradeStation): timing $46,470 vs buy-and-hold $42,939; 7.24% vs 6.86% p.a.; 23 trades; max DD −43.7% vs −86.2%. Out of sample 2022-01-03 → 2026-09-25: hold $18,657 (14.1% p.a., DD −35.2%) vs timing $18,130 (13.4% p.a., DD −15.1%). sma200.trade, 16 years: buy-and-hold beats the SMA filter in both absolute return and Sharpe.
**Critique:** 23 trades in 21 years and 12 checks a year — no statistical power; the 2000–2021 "win" is an artefact of the dot-com and 2008 bears; the 2026 rerun is price-only, no costs, Yahoo data.
**Survives costs?** It isn't trying to beat costs, it is insurance: give up ~1–2% of annual return to roughly halve the drawdown. A position filter, not an edge.
**Next step:** use the daily-EMA trend hold as a drawdown filter, not a return source. The same field's one positive candidate — NAS100, third down close above the 50-day average, hold 5 days, +73.6 bps holdout (t 1.81, n 47) — is worth a test: it revisits the failed `nas100_three_down_days`, differs by the 50-day filter, and flips to −12.2 bps with a one-day delay (excess over buy-and-hold t 0.92, q 0.20).

## 4 · RULE · Volatility-regime gating: breakouts want high vol, fades want low — and the gate is insurance, not edge
**Rules:** label each day by the mean daily range of the last 5 days against its own rolling 250-day terciles (low/mid/high), fixed the evening before; trade breakouts only in high volatility, fades only in low.
**Source:** KruegerAlgorithms, "Breakouts Need High Volatility, Fades Need Low — a Regime You Know Before the Open", kruegeralgorithms.com/en/research/volatility-regime-momentum-vs-fade (2026-08-28) — opened.
**Evidence:** DAX/FTSE/NQ/Dow/SPX 2015–June 2026, 171,180 trades. Breakout avgR +0.046 low → +0.149 high; fade +0.130 low → +0.099 high. A "skip the low tercile" gate cuts book max DD from −449R to −259R but costs 17–19% of return. Using the realised (not forecast) regime: low = −0.25R vs +0.06R forecast — only ~1/8 of the effect is tradeable (t ≈ 1.3, positive in 7 of 12 years). The 2026-10-05 re-run on real ticks: filter difference +0.068R (t 2.7), about half appearing on a random market, holdout not confirmed (+0.058R, t 0.3). VIX level is the best pre-open predictor (P(trend day) 10.0% → 14.1% across terciles).
**Critique:** no day-clustered t-values; in-sample; the VIX predictor can't be used (our bars are price-only); the fade side reverses on the trailing-exit chain.
**Survives costs?** The regime is real and knowable before the open, but it is not an edge after costs — it is aggression control (smaller size when own range and VIX both sit bottom-third).
**Next step:** use the prior 5-day-range tercile as a sizing/regime filter, not an on/off gate, and never as a standalone strategy.

## 5 · NOT-TO-TRADE · The down-Monday ("Turnaround Tuesday") bounce doesn't survive financing
**Rules:** if Monday closes at least 1% below Friday, buy at Monday's cash close and sell at Tuesday's close (public QuantifiedStrategies version). YuRa also tested "any down Monday, hold 3 nights".
**Source:** YuRa Trading, "Turnaround Tuesday Measured at 6x Its Costs. Our EA Lost $40 Trading It.", yuratrading.com/blogs/turnaround-tuesday (2026-10-02) — opened.
**Evidence:** SPX/Dow/Nasdaq CFD M1, 2019–2021. Raw effect: 133 trades, +0.55% before costs, 58.6% winners, ~6× costs (2.5–3× excluding Feb–May 2020). Traded by a 1.5%-risk EA with a 3-ATR stop: 121 trades, −$40.16, PF 0.95; financing alone −$84.44 against +$67.48 gross. Best in-sample variant (any down Monday, 3 nights): +$150 over 162 trades, PF 1.10, under the 1.30 bar; financing took two-thirds of the gross. Only NAS100 positive; Dow lost. Krueger: long Friday→Monday is −7.95 bps net (t −5.8).
**Critique:** today's financing charged to all years; three indices traded as one portfolio (~20 down Mondays/year each); the largest bounces cluster in March 2020 and get the smallest size under ATR risk.
**Survives costs?** No. The bounce is real gross but fixed notional plus one night of financing erases it; the effect needs a vehicle with no nightly charge.
**Next step:** treat weekday/overnight index long rules as dead for cash CFDs; revisit only with equal sizing on a swap-free instrument.

## Good places for future searches
- kruegeralgorithms.com/en/research — honest, fully costed CFD studies with search/holdout splits, directly on indices, gold and patterns; not yet in known.md.
- mql5.com/en/articles — long-form runnable writeups with real tester output (e.g. 23469 on swap modes); fetch plain.
- yuratrading.com/blogs — backtests that report what a normally-sized EA actually earned after spread and financing, losing results included.
- tradermarkus.com — long-horizon index timing backtests with a genuine 2022–2026 out-of-sample rerun.
