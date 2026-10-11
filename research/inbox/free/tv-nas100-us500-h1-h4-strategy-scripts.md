# tv-nas100-us500-h1-h4-strategy-scripts

Searched: MQL5 articles + CodeBase/Market (MACD-filter index studies, index-CFD cost studies), cTrader
product listings, TradingView public scripts, pineify. Symbols in scope: NAS100, US500. The period's best
finds are one exact, codeable MACD+session strategy on NAS100 H1 with real trade counts, one exact US500 H1
EMA/ADX/ATR rule set whose vendor numbers are unverified, and two leads whose rule sets are only partly
codeable. Opening-range breakouts were excluded per the topic. One source (quant-signals.com) returned
HTTP 525 and could not be read.

## 1 · STRATEGY · NAS100 H1 MACD crossover restricted to the US session
**File:** strategies/nas100_macd_session/v1.tsf.yaml
Source: Marcelo Alejandro Borasi, "Three MACD Filters on US_TECH100: Five Years of Broker Data", MQL5
article 22290 (2026-05-08) — https://www.mql5.com/en/articles/22290. US_TECH100 = NAS100 CFD, AvaTrade data,
Apr 2021–Apr 2026, 29,646 H1 bars. Rule: MACD(12,26,9) histogram zero-line cross (buy negative→positive,
sell positive→negative), stop 2.5×ATR(14), target 3.0×ATR(14), close the bar after 48 bars. The article
isolates four filter stacks and finds only the US-session gate (14:00–20:00 UTC) helps: **195 trades,
50.3% win, +0.100R expectancy, PF 1.20, max DD −9.7R** (raw unfiltered: 2,213 trades, near break-even).
Costs are NOT included; the author estimates ~2–3 index points spread per round trip ≈ 0.05R/trade, i.e.
~9.8R of the ~19.5R edge over 5 years. On NAS100 (spread 1 + slippage 0.5 ≈ 1.5 pts/round trip) against a
2.5×ATR stop this friction should be a small fraction of R, so the concept can clear our cost bar — worth a
full-test. It revisits the MACD family (cf. failed `macd_sma200_cross`) with new evidence that the session
window, not the signal itself, carries the result.

## 2 · STRATEGY · US500 H1 EMA(20/50) crossover + ADX gate + ATR exits
**File:** strategies/us500_ema_adx_trend/v1.tsf.yaml
Source: published MQL5 Expert Advisor (https://pineify.app/mql5/sp500-expert-advisor). Rule: long on
EMA(20) crossing above EMA(50) with close above both (mirror for short), ADX(14) ≥ 20, stop 1.5×ATR(14),
target 2.5×ATR(14), 1×ATR trailing stop once 1×ATR in profit, one position. Vendor claims 2020–2025,
54.1% win, max DD 20.3%, Sharpe 1.17, but gives **no trade count and no commission** — the headline is
unverified and the page reads as AI-generated. Coded because the rules are exact and testable; note it
sits close to the EMA-cross family already in our library, so the ADX gate + ATR trail are the only new
parts.

## 3 · LEAD · HermesPro — NAS100 H1 long-only trend (cTrader)
No file: uses fast/slow **ALMA** of log returns plus a **Kaufman efficiency-ratio** filter, neither of which
is in our indicator vocabulary; the entry/exit logic cannot be expressed exactly. Detail: buy only when the
macro EMA rises, the efficiency filter passes, and price makes a new multi-bar high after an ALMA cross;
TP 1×ATR, chandelier trail 4.5×ATR, protective 9×ATR stop. Evidence is the strongest of the lot — **492
trades, 79.9% win, PF 1.44, Aug 2023–Aug 2026**, commission-free feed, swap $114 noted — so if ALMA or an
efficiency gate is ever added to the vocabulary this is worth coding. Source: https://ctrader.com/products/5255.

## 4 · LEAD · NAS100 Compression Cross — MACD + Bollinger compression regime (MQL5 Market)
No file: the entry is expressible (MACD histogram zero cross gated by a Bollinger-band compression state),
but the vendor hides the SL/TP coefficients, so the risk side cannot be coded exactly. Evidence: H1
2020–2026, 60 walk-forward windows, **422 out-of-sample trades, PF 1.51, Sharpe 1.45, max DD 7.71%, 54.5%
win**. Regime logic: BB compression over 50 bars confirmed within 5, plus a trend filter; signal is
MACD(12,26,9). Source: MQL5 Market, "NAS100 Compression Cross" by Luigi Munno.

## 5 · RULE · Index-CFD overnight financing is a first-class cost for NAS100/US500
No file (cost/methodology note, not a strategy). MQL5 article 23469 "Honest Backtesting of Swing Strategies
on Index CFDs" — https://www.mql5.com/en/articles/23469 — measures overnight financing on index CFDs,
including historically applying the current POINTS-mode swap price across old data, which mis-prices the
backtest. NAS100/US500 long carry ≈ **−6.2% to −9.9%/yr**, and swap consumed up to **~44% of gross profit**
for the swing study. This confirms `brief/costs.md`: any long-biased index strategy held overnight must
budget swap before trusting gross expectancy, and single-night-flat strategies (like item 1) avoid it.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `nas100_macd_session` (strategy): Imported: `strategies/nas100_macd_session/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `us500_ema_adx_trend` (strategy): Imported: `strategies/us500_ema_adx_trend/v1.tsf.yaml`, untested; the Lab tests it by itself
