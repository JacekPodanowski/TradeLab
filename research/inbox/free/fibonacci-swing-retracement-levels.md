# fibonacci-swing-retracement-levels
Searched: web (two academic papers via repository PDFs, a GitHub Monte-Carlo backtest, a GitHub OTE notebook, an FXGlory costed backtest, a Kriterion Quant validation dashboard, SSRN/NBER abstracts). Result: 5 items. Blocked or empty sites: papers.ssrn.com (Cloudflare + origin IP block; Shanaev & Gibson 2022 read only as search excerpt), sciencedirect.com (app-level block; the Tsinaslanidis full text was taken from its open UPV repository copy).

## 1 · FORMATION · Deep Fibonacci retracement (61.8%-78.6%) continuation
**Rules:** Measure the last impulse swing (OTE: pivot high/low over 18 bars on H4, swing age ≤ 72 bars; FXGlory: 4H swing detection). Wait for a pullback into the 61.8%-78.6% retracement of that leg, then trade in the impulse's direction on a rebound. OTE stop = 5% of the leg beyond the swing origin, target = the prior extreme (0% of the leg); only setups with a break of structure, displacement ≥ 0.20 ATR/bar and the zone not already broken. FXGlory: H1 trigger/exit on a 4H swing, 6 FX majors.
**Source:** MikeLuvsCake, "Does an OTE retracement entry have an edge?" (TradingView OTE indicator ported to Python, 2026), https://github.com/MikeLuvsCake/ote-retracement-backtest ; FXGlory, "Fibonacci Trading Strategy Forex: 5 Setups Backtested" (2026), https://fxglory.com/learn/forex-strategies/fibonacci-trading-strategy-forex
**Evidence:** OTE: 5y H4 (Sep 2021-Sep 2026) on NQ, S&P 500, gold, EURUSD. 0.786 in-sample 126 trades +0.088R, out-of-sample 46 trades +0.118R (t 0.44); 0.618 OOS 59 trades +0.128R (t 0.80); daily 2000-2026 0.786 OOS 28 trades +0.726R (t 1.92). Costs charged every trade, gaps fill at the open, stop-first on ambiguous bars. On a 300-run random-timing baseline the entries beat only 72% (95%+ needed for skill). Buy-and-hold beat the strategy in 3 of 4 markets. FXGlory: 1,921 trades, +0.0433R, PF 1.086; deep 61.8%-78.6% subset 457 trades +0.1841R, PF 1.3525; 70/30 split +0.0421R / +0.0461R; but at high cost (3.0 pip spread + 1.0 pip/side slippage) the whole model turns -0.0247R.
**Critique:** OTE selected 0.786 in-sample; nothing is statistically significant; the daily out-of-sample overlaps the 4H period. FXGlory is a broker education page: 2025 was nearly flat (+0.0021R), the deep zone is picked from several variants (no multiple-testing correction), and R is not netted for swap.
**Survives costs?** Borderline. FXGlory's baseline edge dies at high costs; the OTE edge is positive-with-costs but indistinguishable from random timing. Deep-retracement stops are wide, so cost/R is small — worth one test, not yet a fundable edge.
**Next step:** Test on our XAUUSD, EURUSD, USDJPY and NAS100 H4 (long and short), with 0.618 and 0.786, against a same-geometry random-timing control.
**File:** formations/fib_deep_retracement_continuation.yaml

## 2 · NOT-TO-TRADE · 61.8% pullback long in a daily EMA(50/200) uptrend
**Rules:** Daily. Long only when EMA50 > EMA200. Swing high/low = the extremum over a 10-bar window either side. After a swing low then a more recent swing high, entry when the low touches the 61.8% level of that leg (high - 0.618·range) and the close is back above it; stop = the swing low, target = the swing high, time exit after 60 bars.
**Source:** jmahana16, "Fibonacci Retracement Strategy — Backtest & Monte Carlo Risk Engine", https://github.com/jmahana16/fibonacci-backtest-monte-carlo (rules read from fibonacci_strategy.py)
**Evidence:** 238 trades on 10 US large-caps, 2012-2024, cost 0.02R/trade: win rate 35.3%, expectancy -0.259R, t -3.84, p 0.00016, 95% CI [-0.391R, -0.127R]; 8 of 10 tickers negative; Kelly-optimal fraction -23%. Geometric reason: a 61.8% entry fixes reward:risk = φ, so the break-even win rate is 38.2%; realised 35.3%, and the 60-bar exit truncates winners, raising the effective break-even to 47.5%.
**Critique:** Daily US equities, not our CFDs, and a long-only rule in a secular bull market that still lost; survivorship-biased universe.
**Survives costs?** No, by construction: the win rate sits below the level's own break-even threshold.
**Next step:** Replicate on NAS100/US500/XAUUSD (D1, H4) as a negative control; if it also loses, close the plain 61.8%-pullback family.

## 3 · NOT-TO-TRADE · Fibonacci zones bounce no more than random non-Fibonacci zones
**Rules:** Daily. Swing trends from local peaks/troughs over a rolling window [ωL=20, ωR=10]; levels 23.6%, 38.2%, 61.8%, 100%; a hit is a price entering a zone of fixed half-width ζ around a level; bounce vs failure = whether price first returns or first breaches further. Trade long on a support hit, short on a resistance hit, at the next open; hold 1-21 days.
**Source:** P. Tsinaslanidis, F. Guijarro, N. Voukelatos (2022), "Automatic identification and evaluation of Fibonacci retracements: Empirical evidence from three equity markets", Expert Systems with Applications 187, open copy at https://riunet.upv.es/server/api/core/bitstreams/07add8c4-4239-44e7-bf1f-93d66108918d/content
**Evidence:** Dow (30), DAX (30) and NASDAQ (100) stocks, Jan 1968-Mar 2019, daily. Logistic regression with a Fibonacci-vs-random-zone dummy: 95% bootstrap CIs contain zero for ζ = 0%, 2%, 4%; at ζ = 6% prices bounce significantly MORE on non-Fibonacci zones. The Fibonacci trading rule earns statistically the same mean return as a rule on randomly selected non-Fibonacci zones at every holding period; both underperform buy-and-hold. Wider zones detect more bounces, never more profit.
**Critique:** Equity index constituents, daily, no explicit spread/commission (but it is a null, not a profit claim); the swing windows are arbitrary, though results are stable to ω.
**Survives costs?** There is no pre-cost edge to lose.
**Next step:** Treat as the family prior: do not fund a Fibonacci-zone bounce strategy without an independent mechanism.

## 4 · NOT-TO-TRADE · FX Elliott + Fibonacci retracement vs a random walk
**Rules:** Identify an Elliott impulse leg; wait for wave 2 to land within 0.001% of a Fibonacci retracement level (23.6%/38.2%/50%/61.8%) of wave 1; enter at the start of wave 2 in the trend direction, exit on the strategy's targets. AUDUSD, EURUSD, USDCAD, USDJPY.
**Source:** Koen van Ginneken (2013), "Profitability of Elliott Waves and Fibonacci Retracement Levels in the Foreign Exchange Market", MSc thesis, Tilburg University, http://arno.uvt.nl/show.cgi?fid=131569
**Evidence:** 2005-2013, hourly/daily/weekly; 3,128 strict (EWALT) and 31,473 loose (EWTRAD) patterns, 98-99% on H1. Mean profit per position about +0.3% on H1 for every pair and level, all positive but NONE higher than the mean from a simulated random-walk series (p-values mostly .999); a 3 bp transaction-cost correction did not change significance; the author cannot reject the null of no profitability.
**Critique:** MSc thesis; profit "per position" is a direction-signed return, not a stop/targeted R; the random-walk comparator is the honest part, but the study mixes Elliott structure into the signal.
**Survives costs?** No significant edge, before or after the 3 bp cost.
**Next step:** Reuse its bootstrap random-walk design as the placebo for any FX Fibonacci test.

## 5 · RULE · A Fibonacci hit-rate edge does not become a profit factor on FX or gold
**Rules:** Score a "valid touch" when price reaches a Fibonacci level and reacts by more than a fixed threshold within a reaction window; measure the hit rate against randomly placed levels.
**Source:** Kriterion Quant, "Fibonacci Retracement Validation Study" (generated 2025-12-27), https://kriterionquant.com/wp-content/uploads/2025/12/fibonacci_dashboard_20251227_173044.html
**Evidence:** 9,038 touches across 17 assets (EODHD data): hit rate 62.3% vs 57.6% random baseline (+4.7%, p<0.05); by level 38.2% +5.1%, 50% +9.2%, 61.8% +9.0%, 78.6% +12.1%, while 23.6% is -7.0% (worse than random). By asset class the profit factors are all below 1 for our book: Forex 0.71, Precious Metal (gold) 0.86, Equity Index 0.97; only the level table shows PF ≥ 1 (50% 1.10, 61.8% 1.15, 78.6% 1.31).
**Critique:** Opaque method — the zigzag threshold, touch tolerance, reaction window and reaction threshold render as unfilled template placeholders, so the "hit" definition is unknown; no costs stated; aggregator content, not peer-reviewed; the level PFs and asset-class PFs contradict each other.
**Survives costs?** The reported asset-class profit factors for FX and gold are below 1 before any realistic cost is added.
**Next step:** Use only as a caution that a hit rate is not an expectancy; do not fund a level-response strategy from this.

## Good places for future searches
- https://github.com/MikeLuvsCake/ote-retracement-backtest : OTE Fib port with a same-geometry random-timing baseline and clean fill/cost rules — the template for testing any Fib entry.
- https://github.com/jmahana16/fibonacci-backtest-monte-carlo : exact 61.8% swing rules plus the break-even-win-rate geometry (1/(1+φ)=38.2%); read fibonacci_strategy.py.
- https://riunet.upv.es/server/api/core/bitstreams/07add8c4-4239-44e7-bf1f-93d66108918d/content : full Tsinaslanidis et al. paper, the best random-non-Fibonacci-zone baseline found.
- http://arno.uvt.nl/show.cgi?fid=131569 : van Ginneken thesis with a bootstrap random-walk comparator for FX.
- https://fxglory.com/learn/forex-strategies/fibonacci-trading-strategy-forex : FX deep-retracement continuation with an explicit low/baseline/high cost table.
- https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4212430 : Shanaev & Gibson, positive-alpha Fibonacci retracement test on indices and FX (abstract only; SSRN is fetch-blocked).

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `fib_deep_retracement_continuation` (formation): Imported: `formations/fib_deep_retracement_continuation.yaml`, untested; the Lab tests it by itself
