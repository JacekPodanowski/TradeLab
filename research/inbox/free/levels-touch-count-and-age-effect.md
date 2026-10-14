# levels-touch-count-and-age-effect
Searched: arXiv/SSRN papers on support-resistance levels, NY Fed Osler (2000), dhawal.org futures-TA book chapter, Momoview 140k-touch backtest, GitHub repo search. Result: 5 items. Blocked or empty sites: GitHub search API `403 rate limit exceeded` (known, shared IP; no retry); tandfonline/ResearchGate paywalled (not opened); no other page blocked.

## 1 · FORMATION · Prior touch count raises the bounce probability of a level
**Rules:** Level = rolling-window minimum (support) / maximum (resistance), widened by a zone width γ = the average absolute price increment of the series (a zone, not a razor line). A *bounce*: price enters the zone from the upper side (support) / lower side (resistance) and exits back the same side without crossing; a *penetration* exits the far side. The tested claim: once price first reaches a level that already has ≥N prior bounces, it should move away from the level (bounce) rather than through it. Detect long = the bar whose low crosses below the support while `support_touches ≥ N`; mirror for resistance.
**Source:** Chung & Bellotti (2021), "Evidence and Behaviour of Support and Resistance Levels in Financial Time Series", arXiv 2101.07410 (https://arxiv.org/pdf/2101.07410); Garzarelli, Cristelli, Zaccaria, Pietronero (2014), "Memory effects in stock price dynamics", Sci Rep 4:4487.
**Evidence:** Chung & Bellotti: 2018 minute data — EURUSD 372,607 bars, LLOY 127,606, Brent 307,678; discovery windows 60 and 240 min. p(bounce | b_prev) rises monotonically with the number of prior bounces and sits above the ~0.5 shuffled-returns baseline; permutation test Λ > 0.95 for the large majority of (side × b_prev) cells up to b_prev=5 (exceptions only in the short LLOY sample at b_prev≥6). Garzarelli et al.: 9 LSE stocks, 2002 tick data, 251 days — effect clear at time scales T = 45/60/90 s, no longer statistically significant at 180 s; K-S p≈0 vs reshuffled returns. **No trade PnL and no costs are reported** — the papers measure bounce probability, not returns.
**Critique:** a higher bounce probability is not a profit; the reaction may be smaller than the spread. The effect is modest (pooled ~0.5→0.65), and the level width γ is a free knob that inflates p (the authors' own random-walk benchmark gives exactly 0.5, so their γ choice is load-bearing). Only 2018 / LSE-2002, no OOS split, no multiple-testing count. The 2014 effect dies by 180 s, so on M1 the reaction must be captured in seconds-to-minutes.
**Survives costs?** unknown — the source gives no per-trade reaction in pips. EURUSD round trip is ~0.3 pip within a bounce that is often only a few pips; XAUUSD needs ~1.3 price units (4× spread+comm+slip per costs.md). Must be measured net.
**Next step:** measure the mean favourable excursion and the bounce/penetration split after a touch with 0/1, 2/3, ≥4 prior touches (vs a no-count control), net of spread, on EURUSD, XAUUSD, NAS100 at M1/M5/M15.
**File:** formations/sr_touch_count_bounce.yaml

## 2 · FORMATION · Age decay: stale levels are penetrated, not defended
**Rules:** Same level construction. After the first touch of a level that is ≥ min_age bars old, bet the touch is a *penetration* — price continues through the level in the direction it arrived (down through support, up through resistance).
**Source:** dhawal.org, "Technical Analysis for Futures Traders", Ch.5 (https://dhawal.org/research/futures-ta/chapters/ch05-support-resistance); Chung & Bellotti (2021) macro/micro decay.
**Evidence:** dhawal.org gives the only exact numbers found: `age_decay = exp(−bars_since_formation / decay_constant)`, `decay_constant = 200` on 5-minute ES RTH bars → 1 session (78 bars) = 0.68, 2.5 sessions = 0.37, 5 sessions = 0.14; and a touch-quality factor `1 + 0.5×(clean wick rejects) + 0.3×min(sweeps,3) − 0.6 if broken`. Chung & Bellotti find bounce probability falls as the discovery window lengthens 30→1440 min (macro decay, e.g. BRENT b_prev=1 decays to 0.5 by ~300 min) and a negative logistic slope on time-since-last-bounce (micro decay; significant on EURUSD only for b_prev=4 (N=505) and 5 (N=258)). No PnL; dhawal.org publishes no backtest of the score.
**Critique:** the academic age effect is asset-dependent and thin (2 of 16 EURUSD regressions significant); dhawal.org calls its constants "defensible defaults", so it is a calibratable framework, not a tested result, and its `naked POC` and weekly/monthly levels are exempt from decay. The engine's `sr.support_age` is a proxy for bars-since-formation, while the papers' decay is over discovery-window length / time since last bounce — an imperfect mapping.
**Survives costs?** unknown. The trade is the complement of a modest bounce tilt (a penetration); it must clear the same ~4× cost bar.
**Next step:** bucket touches by `support_age`/`resistance_age` (0–50, 50–200, 200–500, 500+) and measure the net bounce/penetration split; sweep the dhawal exponential with decay_constant 100/200/400.
**File:** formations/sr_level_age_decay.yaml

## 3 · NOT-TO-TRADE · Published level "strength" ratings do not predict bounces
**Rules:** none — this is counter-evidence against weighting levels by a strength/touch score as vendors compute it.
**Source:** Carol Osler, "Support for Resistance: Technical Analysis and Intraday Exchange Rates", FRBNY Economic Policy Review 6(2), July 2000 (https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf).
**Evidence:** six FX firms' published support/resistance levels, 1996–98, 1-minute rates through the NY day. Positive result: levels predict intraday trend interruptions (bounce frequency above the arbitrary-level baseline, ~60%+, lasting ≥1 week). Negative result, the relevant part: three firms published strength ratings 1/2/3 (3 = strongest); comparing strength 1 vs 2, all but two of the observed differences are negative and **every statistically significant difference is negative** — US DEM −2.3**, JPY −4.1***, GBP −6.5 (p 0.17). Levels the publishers labelled stronger bounced *less*.
**Critique:** vendor ratings are not exactly touch counts, and strength-3 cells were too thin to test. It is nonetheless the one direct test of a "strength" ranking, and it is negative — so a touch-count/strength score must be proven on our data, not assumed.
**Survives costs?** N/A — a caution, not a trade.
**Next step:** always run items 1–2 against a "no touch-count / no age filter" control; do not assume more touches helps on our symbols.

## 4 · RULE · Reaction definition and base rate for calibrating a level score
**Rules:** define a "reaction" as price touching the level and reversing by ≥0.5×ATR within 20 bars. Unconditional base rate of reactions at random horizontal lines ≈ 30%. A well-calibrated score should give a monotone reaction-rate curve: score 0–2 → 30–40%, 5–10 → 55–65%, 15+ → 70–80%. Touch quality = `1 + 0.5×(clean wick rejects) + 0.3×min(sweeps,3) − 0.6 if broken`, where broken = close beyond the level by ≥0.2×ATR and held ≥5 bars. Calibrate over 60–90 sessions, require monotonicity, then perturb every parameter ±20% and re-check (a mini walk-forward).
**Source:** dhawal.org, Ch.5 (same URL as item 2); consistent with Osler's ≥60% bounce-frequency range.
**Evidence:** the base rate (~30%), the target curve, and the calibration recipe are stated with numbers; no backtest of the composite score is published. Note the internal contradiction: "sweeps add reliability", yet a plain touch count can also "wear a level out" (tickfloor.com) — the two disagree and are testable against each other.
**Critique:** all constants are the author's defaults and unverified on our data; the 0.5×ATR target is small enough that our spread can dominate.
**Survives costs?** N/A — a calibration procedure. Apply it net: the 0.5×ATR reaction must exceed the per-symbol round trip.
**Next step:** compute the empirical reaction rate for our discovered levels in ATR bins, test for monotonicity, and use ≥0.5×ATR within 20 bars as the event.

## 5 · LEAD · 139,805 daily level touches: support-buy ~60% at 5 days, short-resistance a coin flip
**Rules:** US stocks, daily. Level = average of pivot clusters (5-bar pivots, within 2.5% of each other, prior 250 days only); touch = the day's range overlaps a ±2% band around the level. Buy at the touch-day low, hard −3% stop, else exit at the day-5 (or day-10) close; resistance mirror = short at the day's high.
**Source:** Momoview, "Support and Resistance, Deconstructed" (2026-07-02) — https://momoview.com/blog/en/posts/support-resistance-levels-mechanism-order-book-stop-clusters-options-hedging-five-year-backtest-140000-touches-win-rates
**Evidence:** 66 US tickers, 5 years daily: 139,805 touches (66,303 support / 73,502 resistance). Buy support hold 5d: 59.6% win, +2.14%; hold 10d: 51.3%, +2.58%. Short resistance 5d: 51.8%, +1.11%. Volatility gradient: SPY 70.3%, QQQ 66.7% → TSLA 52.5% → COIN 44.9%. The article itself lists the flaws: no costs, buy-at-the-low optimistic fills, non-independent samples (same level touched on consecutive days), survivorship, no random-entry control, per-touch not portfolio returns.
**Critique:** not our symbols/timeframe, zero costs, and 59.6% is probably largely market beta (five bullish years, no control). The only clean, transferable messages are (a) the volatility gradient — level edges are strongest on deep, mean-reverting instruments and absent on high-beta names — and (b) the edge halves by day 10.
**Survives costs?** unlikely as stated — daily US stocks, no costs, and our CFDs pay an overnight swap on multi-day holds (costs.md). Use the gradient as the hypothesis, not the number.
**Next step:** test the volatility-gradient hypothesis on our book: is the touch-bounce edge larger on NAS100/US500 than on BTCUSD/XMRUSD? (tradeable, but note the failed `sr_trend_bounce` line it revisits).

## Good places for future searches
- https://arxiv.org/abs/2101.07410 (PDF via `tools/pdf_extract.py`) — the core academic bounce-count and age-decay test; minute FX/stock/commodity data with permutation tests.
- https://dhawal.org/research/futures-ta/chapters/ch05-support-resistance — the only source found with exact level-scoring numbers (age-decay constant, touch-quality coefficients, calibration bins); plain fetch, no block.
- https://momoview.com/blog/en/ — large event-count level backtests (139,805 touches) with methodology and an honest limitations list; the sibling posts also give event counts.
- https://www.newyorkfed.org/research/epr/00v06n2/0007osle.html (PDF `.../0007osle.pdf`) — Osler 2000, the direct test of level "strength" ratings; PDF extractable.
- https://tickfloor.com/concepts/support-and-resistance — short counter-view ("touches wear a level out"; claims 694 strategies, 0 passed net of costs) — a falsification angle, no raw data.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `sr_touch_count_bounce` (formation): Imported: `formations/sr_touch_count_bounce.yaml`, untested; the Lab tests it by itself
- item #2 `sr_level_age_decay` (formation): Imported: `formations/sr_level_age_decay.yaml`, untested; the Lab tests it by itself
