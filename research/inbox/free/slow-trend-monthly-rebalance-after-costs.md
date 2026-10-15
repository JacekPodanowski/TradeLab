# slow-trend-monthly-rebalance-after-costs
Searched: GitHub search API, AQR/Imperial PDFs, Sepp & Lucic trendfollowing docs, CME-hosted papers. Result: 5 items. Blocked/empty: none new (SSRN/ScienceDirect known-dead; no page blocked this pass).

Note on the literature: slow trend is heavily tested and mostly a wash on our book (known.md: donchian_trend, supertrend, fx_ema_cross_daily_trend, tsmom_12m all listed). These items are the *cost-aware* versions: the sources model turnover/costs explicitly, and report what survives them. The recurring finding is that performance is an autocorrelation effect best captured at 1–12 months, and that **turnover reduction (sparse signals, range volatility, buffering) is what decides net PnL** — not the signal.

## 1 · STRATEGY · Slow EWMA crossover (fast 20 / slow 250), daily context
**Rules:** On daily closes, fast EWMA(20) vs slow EWMA(250); long when fast > slow, short when fast < slow, exit on the cross back. Position sized to a constant per-instrument volatility target; no fixed target or stop. Source uses LS(250,20) rebalanced daily; Carver's EWMAC is the same rule for span pairs N/4N (EMA16/64, EMA32/128, EMA64/256) with a buffered position.
**Source:** Sepp & Lucic, *The Science and Practice of Trend-Following Systems* (2026), https://trendfollowingsystems.readthedocs.io/en/stable/tsmom_system.html (repo: github.com/ArturSepp/TrendFollowingSystems); Rob Carver, pysystemtrade / qoppac.blogspot.com.
**Evidence:** 84 daily futures, 1959–2026; grid backtest 1997–2026 with one-way volume costs by asset class and period (Hurst–Ooi–Pedersen 2017 Exhibit B1: equities 34/11/6 bp over the three eras, bonds 6/2/1, FX 18/6/3, energy-metals-agri 58/19/10). LS(250,20) realised costs ≈1.7%/yr; 1999–2026 net of 2/20 fees Sharpe 0.47 vs SG Trend index 0.47 (Ledoit–Wolf p 0.96); TSMOM variant 0.55; turnover 300–400%/yr vol-normalised. Not re-run by us.
**Critique:** In-sample by design; grids are sensitivity analyses, not selection (Sullivan–Timmermann–White caution stated by the authors). Cost model excludes market impact and futures roll. Equity-index "trend" is largely the equity risk premium; on our CFDs the overnight swap is a cost the source never pays.
**Survives costs?** The spread is small (XAUUSD round trip 0.32 ≈1.3 bp; NAS100 1.5 ≈0.75 bp), so the signal itself survives trading costs. The binding cost is the **swap the source does not model**: XAUUSD long −0.45/night and NAS100 long −3.5/night ≈5–7%/yr, roughly half a typical gross trend Sharpe. Long slow holds therefore lose a large share to financing; short slow holds (XAUUSD short 0, NAS100 short −0.5) keep nearly all of it.
**Next step:** Run LS(250,20) on H4/D1 across the 8 symbols, split long vs short PnL, and compare net Sharpe with and without the swap to see which symbols' trends pay for the carry.
**File:** strategies/ewmac_slow_250_20/v1.tsf.yaml

## 2 · STRATEGY · 12-month time-series momentum, monthly rebalance
**Rules:** At each month-end, go long if the trailing 12-month return is positive, short if negative; rebalance monthly (MOP 2012). AQR use the equal-weighted blend of 1/3/12-month signs, each position scaled to equal volatility, portfolio to 10% vol; Sepp's generalised form rebalances every L days on the sign-sum of the last M·L daily returns (grid peak L=M=10). Params: lookback 12 months, rebalance day = last trading day of month.
**Source:** Hurst, Ooi & Pedersen, "A Century of Evidence on Trend-Following Investing", JPM Fall 2017, https://www.aqr.com/-/media/AQR/Documents/Insights/Journal-Article/AQR-JPM-Fall-2017.pdf ; Sepp & Lucic 2026 https://trendfollowingsystems.readthedocs.io/en/stable/tsmom_system.html .
**Evidence:** 67 markets since 1880 (AQR), after simulated transaction costs and 2/20 fees: positive in every decade; first 10 decades are genuine out-of-sample relative to MOP(2012). Costs simulated per asset class, higher historically (×2 1993–2002, ×6 1880–1992). Sepp 1999–2026: TSMOM net Sharpe 0.55 vs index 0.47. J.P. Morgan guide (search snippet, not opened): 10 bp one-way, 6–12-month horizons have the lowest turnover, monthly turnover ~170% after leverage.
**Critique:** MOP(2012) found the effect reverses after ~12 months (early under-reaction, delayed over-reaction), so the 12-month lookback sits at the edge; the AQR blend dilutes single-horizon luck. Century-long evidence is not a claim about 2020s gold/FX.
**Survives costs?** Only for the slowest horizon: shorter lookbacks are killed by turnover (single-name monthly TSMOM earns nothing once round-trip costs reach 0.5%, aemps.ewapub.com search snippet, 2015–2025). Monthly rebalancing is cheaper than weekly but the same swap problem as item 1 applies to our long CFD legs.
**Next step:** Test sign(12-month) monthly on the 8 symbols, plus a 1/3/12 blend; report long-leg vs short-leg net after swap.
**File:** strategies/tsmom_sign_12m_monthly/v1.tsf.yaml

## 3 · RULE · Sparse "TREND" signal: size/direction only when the trend is statistically significant
**Rules:** Fit an OLS time-trend to the past 12 months of daily log prices; take the Newey–West t-statistic of the slope t(β). Long if t(β) > +2, short if t(β) < −2, **flat otherwise**. Same 12-month lookback and monthly rebalance as item 2.
**Source:** Baltas & Kosowski, "Demystifying Time-Series Momentum Strategies", https://spiral.imperial.ac.uk/server/api/core/bitstreams/93f06c22-150a-4240-8115-912988dd2c67/content (also CME-hosted PDF).
**Evidence:** 75 futures, 1974–2013. Before costs, SIGN Sharpe 1.04 vs TREND 0.99 (Ledoit–Wolf p not significant — no performance loss), but TREND turnover is ≈**one third** of SIGN (reduction 55–85% across every contract). With a Yang–Zhang volatility estimator too, annualised trading costs fall from 163 bp to 105 bp (default TSMOM ~10% of 16.1% gross/yr). Panel regressions show return predictability stays strong for 12 months and reverses after.
**Critique:** The 0-cutoff rule is flat in weak trends, so it holds less than SIGN; the flat periods are exactly when costs would be paid. Small-sample t-stats on 12 months are noisy.
**Survives costs?** This is the single best cost lever found: same gross Sharpe, ~2/3 less turnover. Very likely worth a test for any slow-trend rule on our book.
**Next step:** Not expressible in our vocabulary (no regression-slope t-stat / Newey–West). TradeLab should add a `linreg_slope_t` primitive, then test this as a filter on items 1–2. Rules given above are complete for coding.
**File:** none (missing primitive: linear-regression slope t-statistic).

## 4 · RULE · Range volatility (Yang–Zhang / ATR) and a buffered position cut turnover at no cost
**Rules:** (a) Replace close-to-close stdev with a range estimator (Yang–Zhang is the most efficient, 8.2× a 21-day close-to-close stdev; 3-month estimation window maximises the TSMOM Sharpe). (b) Buffer the position: only trade when the forecast moves past a no-trade band, and apply a cost penalty / speed limit (Carver: don't spend >1/3 of pre-cost Sharpe on costs).
**Source:** Baltas & Kosowski (above), Section 4.1; Rob Carver, "Fast but not furious" https://qoppac.blogspot.com/2023/02/fast-but-not-furious-do-fast-trading.html and "Scream if you want to go faster" https://qoppac.blogspot.com/2023/01/scream-if-you-want-to-go-faster.html .
**Evidence:** YZ estimator cuts TSMOM turnover 8–17% (26% for constant-vol), pervasive across all 75 futures, no significant Sharpe change. Carver: buffering cuts turnover 5% (fast) to ~30% (slowest EWMAC); dynamic cost penalties ~1/3 more; the cost ceiling for EWMAC64 is ~0.007 SR units per trade.
**Critique:** Turnover reduction did **not** translate into significantly higher risk-adjusted returns in Baltas (the gain is mostly capacity/scalability); Carver's numbers come from his own instrument-cost database, not a public dataset.
**Survives costs?** Favourable: our engine's ATR is already a range estimator, so the (a) benefit is partly present; (b) buffering is the cheap add-on for our CFD spread.
**Next step:** Add a no-trade band param to items 1–2 and measure trades/turnover and net PnL change.
**File:** none (position-management rule, not a one-bar pattern).

## 5 · NOT-TO-TRADE · High-turnover monthly TSMOM, and the cost schedule to read it against
**Rules/finding:** On 373 US stocks 2015–2025 the monthly-rebalanced TSMOM signal turns over ~28% of the portfolio a month; at 0.1% round-trip it beats SPY, at 0.5% both mean-variance and equal-weight TSMOM underperform SPY, and at 1.0% it loses outright. The paper's recommendation is to slow the rebalance (bimonthly) and combine with mean reversion. Separately, one-way futures costs by asset class and era (Hurst–Ooi–Pedersen Exhibit B1) are the schedule every trend backtest should be charged: equities 34/11/6 bp, bonds 6/2/1, FX 18/6/3, commodities 58/19/10 bp.
**Source:** "Evaluating Time-Series Momentum in S&P 500 Stocks" (2026), https://aemps.ewapub.com/article/view/37275.pdf (**search snippet only, PDF not fetched**); cost schedule from https://trendfollowingsystems.readthedocs.io/en/stable/futures_universe_and_costs.html .
**Evidence:** 2015–2025 sample; three cost tiers 0.1/0.5/1.0%; report limited downside protection in bear markets only. Cost schedule verified against the packaged dataset (1985/1997/2015 dates checked in code).
**Critique:** Single-market (US equities), short sample, cost tiers assumed rather than measured; the turnover (28%/mo) is far higher than our slow rules would generate, so it is a caution about frequency, not a verdict on slow trend.
**Survives costs?** Our slow rules pay the spread 1–2× per month (≈1–7 bp per symbol), which is far below 0.5%, so frequency is not the killer for items 1–2. The killer is the nightly swap on long CFD legs (see item 1).
**Next step:** Before testing, set our own cost ceiling per symbol (round trip + expected nights of swap) and refuse any slow-trend variant whose expected move is under ~4× that, mirroring the 4× rule in costs.md.
**File:** none (NOT-TO-TRADE / arithmetic).

## Good places for future searches
- https://trendfollowingsystems.readthedocs.io — Sepp & Lucic 2026; exact rules, a packaged 84-futures dataset, a published cost schedule, and code; the best slow-trend source found.
- https://github.com/ArturSepp/TrendFollowingSystems — the repo behind the docs (exact signal code, cost model, backtests).
- https://qoppac.blogspot.com (Rob Carver) — EWMAC rule definitions, turnover/buffering and cost-limit arithmetic.
- https://www.cmegroup.com/education — Bali/Kosowski and J.P. Morgan momentum guides fetch plain; full rules and grids.
- https://www.aqr.com/Insights/Research — trend/momentum papers fetch plain (PDFs).

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `ewmac_slow_250_20` (strategy): Imported: `strategies/ewmac_slow_250_20/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `tsmom_sign_12m_monthly` (strategy): Imported: `strategies/tsmom_sign_12m_monthly/v1.tsf.yaml`, untested; the Lab tests it by itself
