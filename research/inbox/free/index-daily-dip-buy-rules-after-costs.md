# index-daily-dip-buy-rules-after-costs
Searched: edge-lab / SimpleMarkets / quanterlab / quantified-strategies / KruegerAlgorithms (found via search; the Krueger CFD studies dive deep). Result: 5 items (2 strategies + 2 rules + 1 lead), 2 drafts. Blocked or empty sites: none new (quantifiedstrategies, SSRN, validatedstrategies remain blocked per locked.md; not retried — their numbers reached only as search snippets and are flagged as such).

## 1 · STRATEGY · RSI(2) daily dip-buy on US index CFDs
**Rules:** Long only, daily bars. Entry: close above the 200-day SMA AND the 2-period RSI below 10 — buy at that day's close. Exit: at the first close back above the 5-day SMA, and at most 20 sessions later. No stop in the source (a stop did not help); a 3-ATR emergency stop is the tested stand-in our engine requires. Symbol: US500, NAS100. Source rule: Connors & Alvarez (2008).
**Source:** KruegerAlgorithms, "Buying RSI(2) Dips on US Index CFDs: +48 bps per Trade in the Holdout After Costs, but Small in Risk Units", 2026-10-05, https://kruegeralgorithms.com/en/research/rsi2-dip-buying-index-cfds-holdout
**Evidence:** daily SPY/QQQ as stand-ins for US500/NAS100 CFDs. Search 2000–2018: 419 trades, +34.6 bps/trade net (t 3.1). Holdout 2019–Oct 2026 (run once): 206 trades, +48.3 bps (t 3.6); excess over entering on every day with the same hold = +33.6 bps in both periods (t 3.0 / 2.4); beat 98% of 1,000 random draws; q = 0.005 after the multiple-testing correction. In risk units (1R = 3× ATR(10)): US500 +0.14R (search) → +0.18R (t 3.3) holdout; NAS100 +0.07R → +0.13R (t 2.5); ~8–10 trades/yr per market; holdout hit rate 70%, median +0.82%, worst −8.0% (Feb 2020). Costs modelled: Pepperstone 2 bps spread+slippage per round trip PLUS overnight financing (interest + 2.5%, triple at the weekend, 70% dividend credit). Corroboration on ETFs without financing: SimpleMarkets (opened) SPY 2018–26 +36.4%, PF 2.17, 76 trades, 0.03%/side, still profitable at 0.1%/side and at the 98.3rd percentile of a 400-draw random-entry null; EdgeLab (opened) QQQ 2003–26 fast variant (RSI(2)<30, exit close > previous day's high, 10-day failsafe) 602 trades, 12.2% CAGR, −19.5% max DD, net 0.05%/side.
**Critique:** the edge is small in risk units (+0.07 to +0.18R) — part is bull-market drift; ~two-thirds of trades run over a weekend, so financing is a real tax; DAX and the short side show no edge (see item 3); RSI(2) was selected among three related pullback rules by highest t (preselection not covered by the correction); the ETF numbers exclude financing while the CFD numbers assume a 70% dividend credit.
**Survives costs?** Yes on US500/NAS100 per the source's own CFD holdout (2 bps RT + swap). Our listed round trip is NAS100 ~2 points and XAU-like financing; at our sizes the ~34–48 bps/trade net edge is thin but positive, and the one-day-late entry cost in the source was only −0.4 to −0.6 bps. GER40 does not survive (item 3).
**Next step:** test as written on US500 and NAS100 (H4 bars, D1-context signal); then the 20-session cap vs the RSI(2)>70 exit; then with the signal read at the actual daily close vs next open.
**File:** strategies/rsi2_index_cfd_dip/v1.tsf.yaml

## 2 · STRATEGY · Three down closes above the 50-day average, hold five sessions
**Rules:** NAS100, long only, daily. Entry: three consecutive daily down closes while the close is above the 50-day SMA; buy at the third close. Exit: hold a fixed five sessions. 3-ATR emergency stop.
**Source:** KruegerAlgorithms, "Swing Patterns on CFDs: Financing Eats a Median 62–70% of the Move…", 2026-10-05, https://kruegeralgorithms.com/en/research/swing-patterns-daily-weekly-after-cfd-financing
**Evidence:** search to 2018: +70.1 bps/trade net, t 3.7, 215 trades. Holdout 2019–Sep 2026: +73.6 bps, t 1.81, 47 trades. But the excess over buy-and-hold of the same exposure is t 0.92, q = 0.20 (not confirmed after correction), and with a one-day delay the holdout is −12.2 bps. Buy-and-hold supplies 50% of the Nasdaq result. The 8-index version with the 200-day average instead of 50: +27.7 bps (search) / +25.2 bps (holdout, t 1.58, 528 trades), q 0.24.
**Critique:** the source itself rates this "best lead, mostly market return" — i.e. drift, not pattern. It revisits the failed `nas100_three_down_days` line, this time with a 50-day filter, a fixed five-session hold and CFD financing modelled; the new evidence says the same thing (no separable edge). 
**Survives costs?** On paper net-positive after spread+financing, but the excess over drift is indistinguishable from zero (t 0.92) and flips negative on a one-day delay — expected to fail on our book.
**Next step:** test as written, but read it as the falsification of the consecutive-down-close family, not as a candidate.
**File:** strategies/three_down_close_50sma/v1.tsf.yaml

## 3 · NOT-TO-TRADE · Dip-buy on GER40/DAX and the short side
**Rules / fact:** the same RSI(2) rule on the DAX: +23.7 bps/trade, t 1.2 — no edge. The short side (RSI(2) > 90 below the 200-day) in the US: +12.2 bps, t 0.2 — no edge. The source lists both under "Not tested / no edge".
**Source:** KruegerAlgorithms, https://kruegeralgorithms.com/en/research/rsi2-dip-buying-index-cfds-holdout
**Evidence:** as above; also the 8-index 200-day three-down-close book fails its gate (q 0.24) and 99 of the 119 significant results in the 6,628-test swing scan are negative.
**Critique:** the DAX sample is short/holdout-only and the DAX has no published positive; absence of evidence here is weak, but it matches TradeLab's own failed GER40 daily lines.
**Survives costs?** No — do not spend budget on the DAX long or on short dip-selling.
**Next step:** skip; if GER40 is retried, only as part of a broad multi-index pool, never alone.

## 4 · RULE · What financing and fill timing do to a multi-day index dip-buy
**Rules / fact:** (a) For the median long swing rule at a 5-day hold, gross +17.5 bps, financing −10.8 bps, dividends +3.5 bps → +6.6 bps net: financing eats 62% of the gross move, and 70% at a 10-day hold. A long from Friday to Monday made −0.15 bps gross, paid 3 nights of swap (−5.5 bps) and ended at −7.95 bps (t −5.8). (b) Forward CFDs (swap inside the spread) are cheaper than cash CFDs after about one night for US500, NAS100, US30 and GER40. (c) The dip-buy edge is concentrated in the closing hours: re-running the same ETF spec at the next morning's open gives back a third to half of the edge (SPY 2018–26 +36.4% → +19.4%; XLK +40.8% → +32.1%; EEM +20.9% → +7.6%).
**Source:** KruegerAlgorithms, https://kruegeralgorithms.com/en/research/swing-patterns-daily-weekly-after-cfd-financing ; SimpleMarkets, https://simplemarkets.io/strategies/index-etf-rsi2-dip
**Evidence:** as stated; the financing formula is the broker's (per calendar night, long pays rate+2.5%, triple at the weekend), the fill comparison is a re-run of one committed spec.
**Critique:** the 2.5% surcharge is applied to decades-old history and early rates are proxies; the fill comparison is one engine on ETFs.
**Survives costs?** This is the cost arithmetic that decides items 1–2: any index dip-buy held over a weekend must beat it; entering at the close rather than next open is worth more than most parameter choices.
**Next step:** encode "prefer the close fill, avoid Friday entry" as a house rule and as a tuner constraint for items 1–2.

## 5 · LEAD · Which dip triggers even have a sample (and a distinct candle definition)
**Rules / fact:** (a) On 28 tickers walk-forward with a 100-draw random-entry gauntlet, only the fast triggers survived: RSI(2), Williams %R, Stochastic, consecutive down days, 5-day low. RSI(14) below 30 and the Money Flow Index "busted" — they fire ~6 times a decade, unsigned, so the sample is a coin flip (seen via search snippet, edgestacker.com, not opened). (b) EdgeLab's opened 23-year QQQ grid: RSI(14) thresholds 30–40 with 1–10 day holds are a profitable plateau (no single magic number), but ETF cash pays no swap. (c) A definition worth testing, distinct from consecutive lower closes: three consecutive bearish candles (close below open) on SPY 1993–2025 — 603 trades, 66.8% winners, PF 1.8, total +1,056.9%, max DD 22.5%, modelled at 0.05%/side; rules/Pine are behind a paywall (tradinginvestingstrategies.substack.com, seen via search snippet, not opened).
**Source:** EdgeLab, https://edgelabtrading.com/blog/qqq-dip-buying/ (opened) ; EdgeStacker and Trading & Investing Strategies via search snippets (not opened).
**Evidence:** snippet-level for (a) and (c); the QQQ grid is on the opened page.
**Critique:** (a) has no numbers in the snippet and (c) counts candles rather than closes, which the author claims matters — both unverified; the substack is paid.
**Survives costs?** Unknown for (c) with swap; ETF evidence (b) cannot answer it.
**Next step:** test the "three bearish candles, exit close > open" rule on US500/NAS100 with our costs+financing; if the candle definition beats lower closes it is genuinely new; otherwise drop.

## Good places for future searches
- https://kruegeralgorithms.com/en/research — the best source found for this topic: index-CFD rules with spread + Pepperstone swap, pre-registered holdouts, per-trade bps and R, and R/GER40 negatives.
- https://edgelabtrading.com/blog/qqq-dip-buying/ — 23-year QQQ dip-buy parameter grid net of 0.05%/side; honest "does not beat buy-and-hold" framing.
- https://simplemarkets.io/strategies/index-etf-rsi2-dip — Connors RSI(2) spec verbatim with cost stress, a 400-draw random-entry null and a next-open fill penalty.
- https://edgestacker.com/guides/does-buying-the-dip-work/ — 17 dip setups, walk-forward + random-entry gauntlet; useful trigger-ranking; snippet only so far.
- https://quantitativo.com/p/trading-the-mean-reversion-curve — Nasdaq-100 RSI(2) with an explicit slippage/cost section; snippet only so far.
- https://setupalpha.com/products/nasdaq-100-mean-reversion-realtest-strategy — cost-inclusive, survivorship-free Nasdaq mean reversion (live since 2024); paid product, vendor numbers.
- https://www.tradinginvestingstrategies.substack.com/p/the-famous-3-down-days-trading-strategy-backtest — bearish-candle definition of "3 down days"; paid, snippet only.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `rsi2_index_cfd_dip` (strategy): Imported: `strategies/rsi2_index_cfd_dip/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `three_down_close_50sma` (strategy): Imported: `strategies/three_down_close_50sma/v1.tsf.yaml`, untested; the Lab tests it by itself
