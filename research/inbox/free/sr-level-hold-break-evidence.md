# sr-level-hold-break-evidence

Searched: academic papers (Osler 2000/2003/2005, Garzarelli 2014, Chung & Bellotti 2021), large-scale replication studies (Krüger 2026, Tech Kick 2026), microstructure mechanisms. Result: 6 items. Blocked or empty sites: none.

---

## 1 · FORMATION · Osler 2000 — Published FX S/R levels predict intraday trend interruptions
**Rules:** Six firms published daily support/resistance for DEM/USD, JPY/USD, GBP/USD (Jan 1996 – Mar 1998). Levels tested against 1-min indicative quotes, 09:00–16:00 NY time. A "hit" = rate comes within 0.01% of level; a "bounce" = rate reverses within 15 min. Compared to 10,000 sets of arbitrary levels per day (bootstrap).
**Source:** Carol Osler, "Support for Resistance: Technical Analysis and Intraday Exchange Rates," *Economic Policy Review* 6(2), July 2000. URL: https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.html
**Evidence:** 28 months, 3 currency pairs, 6 firms. Published levels: 60.8% bounce rate. Arbitrary levels: 56.2% bounce rate. Edge = +4.6 pp (range across firms: +4.0 to +9.2 pp). All 16 firm-currency pairs show published > arbitrary. Significant at 5% for all but 3 pairs. Predictive power lasts ≥5 business days. 96% of published levels end in 0 or 5; 70%+ end in 00. Round numbers and local extrema alone have predictive power but less than published levels.
**Critique:** Uses indicative (not tradeable) quotes; 15-min evaluation window; no costs modelled; DEM obsolete; firms' published levels may incorporate analyst skill beyond round numbers/extrema. Bootstrap vs arbitrary levels is robust but doesn't isolate mechanism.
**Survives costs?** Unknown — no cost model. Spread + commission on 1996–98 FX would likely consume most of a 4.6 pp edge on 15-min bounces.
**Next step:** Replicate on modern EURUSD/GBPUSD/USDJPY M1 with realistic CFD costs (spread, commission, slippage), 15-min and 60-min horizons, and test round-number vs non-round subsets separately.

---

## 2 · FORMATION · Osler 2003/2005 — Order-flow mechanism: take-profits ON round numbers, stop-losses just BEYOND
**Rules:** Take-profit orders cluster at round numbers ending in 00 (9.9% of executed value). Stop-loss buys cluster just above (e.g., ending in 01–10: 14.3%); stop-loss sells cluster just below (ending in 90–99). Test: round numbers (00, 50) vs arbitrary numbers. Bounce = reversal within 15 min; break = continuation beyond 15 min.
**Source:** Carol Osler, "Currency Orders and Exchange Rate Dynamics" (*J. Finance* 58(5), 2003) and "Stop-Loss Orders and Price Cascades" (*J. Int. Money Fin.* 24(2), 2005). URLs: https://www.newyorkfed.org/research/staff_reports/sr125.html, https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr150.pdf
**Evidence:** Order data: large FX dealing bank, Aug 1999 – Apr 2000, ~$55B notional, EUR/USD, USD/JPY, GBP/USD. Price data: 1-min NY hours, Jan 1996 – Apr 1998. Bounce frequency: round numbers 59.3% vs arbitrary 54.8% (dollar-mark; 46 of 58 intervals, p<0.001). Post-break move: round numbers +0.061% vs arbitrary +0.054% in 15 min (dollar-mark; 51 of 58 intervals, p<0.001). Stop-loss effect lasts ≥2 hours; take-profit effect <30 min. Mechanism confirmed via simulation with synthetic order book.
**Critique:** Order data from single bank, single period; price data ends 1998; 15-min horizon; no costs; DEM obsolete. The "bounce more at round numbers" result is the one later studies fail to replicate.
**Survives costs?** Unknown — no cost model. Gross edge ~4–5 pp on bounce, ~0.7 bp on post-break move. CFD costs likely exceed both.
**Next step:** Test the asymmetric clustering hypothesis on modern M1 data: do limit orders (take-profit proxies) cluster at 00/50 and stop orders at 10/90 offsets? If so, the mechanism may persist even if net bounce edge disappears.

---

## 3 · FORMATION · Garzarelli et al. 2014 — Bounce probability rises with prior touches (LSE stocks, tick data)
**Rules:** Local minima/maxima in rolling window (1, 15, 30, 45, 60, 90, 180 sec) define support/resistance "stripes" (width = avg absolute price increment at that scale). Count prior bounces (b_prev = 1..4). Measure conditional bounce probability p(b|b_prev) via Bayesian inference (uniform prior). Compare to shuffled-return series (no memory) and AR(1) simulations.
**Source:** Garzarelli, Cristelli, Pompa, Zaccaria, Pietronero, "Memory effects in stock price dynamics: evidences of technical trading," *Scientific Reports* 4, 4487 (2014). URL: https://www.nature.com/articles/srep04487
**Evidence:** 9 LSE stocks (AZN, BP, GSK, HBOS, RBS, RIO, SHEL, ULVR, VOD), 251 trading days 2002, tick-by-tick. Key result: p(b|b_prev) rises with b_prev for resistances and supports at 45–90 sec scales (p<0.001). At 180 sec, significance lost (p=0.077 resistances, 0.318 supports). Shuffled series: p(b|b_prev) ≈ 0.5 constant. K-S test: reshuffled bounce frequencies differ from real at p=0.0 for scales ≤90 sec. AR(1) with ρ=0.95, 0.9 cannot replicate the b_prev dependence.
**Critique:** Equities only (no FX, gold, indices, oil, crypto); 2002 data (pre-HFT); tick data not M1 bars; very short horizons (seconds); no trading costs; no out-of-sample period; "stripe" width varies by day/scale.
**Survives costs?** No — horizons of seconds are far below any realistic CFD cost structure.
**Next step:** Replicate the b_prev dependence on M1/M5 bars for TradeLab symbols. Test whether levels with 3+ prior touches (daily/weekly extrema) show elevated bounce rates at 15–60 min horizons after costs.

---

## 4 · FORMATION · Chung & Bellotti 2021 (arXiv:2101.07410) — Heuristic SR detection with temporal decay (EURUSD, LLOY, BRENT)
**Rules:** Heuristic sequential algorithm: rolling window (60 min default) identifies local min/max as SR levels. Band width = average absolute price increment in window. On approach, wait for exit; classify as bounce (same side) or break (opposite side). Aggregate p(b|b_prev) for b_prev=1..8 via Bayesian estimation. Test macro decay (vary lag window 60–900 min) and micro decay (logistic regression on time since last bounce, 600-min window).
**Source:** K. Chung & A. Bellotti, "Evidence and Behaviour of Support and Resistance Levels in Financial Time Series," arXiv:2101.07410 (2021). URL: https://arxiv.org/abs/2101.07410
**Evidence:** Three 2018 series: EURUSD (372k M1 bars), LLOY (128k), BRENT (308k). p(b|b_prev) > shuffled baseline (Λ > 0.95 for most b_prev). Macro decay: EURUSD 1-bounce decays to 0.5 at ~350 min lag; 4-bounce at ~900 min. Micro decay: negative logistic coefficient for time-since-last-bounce (significant for b_prev=4,5). AR(1) simulations (ρ=1, 0.95, 0.9) fail to reproduce b_prev dependence.
**Critique:** Single year (2018); only 3 assets; heuristic detector (not optimized); no trading costs; no out-of-sample; LLOY short series limits high b_prev reliability; 60-min window is arbitrary.
**Survives costs?** Unknown — no cost model. The 60-min evaluation horizon with M1 bars is closer to tradeable than Garzarelli's seconds.
**Next step:** Implement their detector on TradeLab M1 data (XAUUSD, NAS100, EURUSD, etc.) across multiple years. Add realistic CFD costs. Test if b_prev ≥ 3 + macro decay filter (lag window < 300 min) yields positive expectancy.

---

## 5 · NOT-TO-TRADE · Krüger 2026 — Large-scale replication: round numbers break MORE often than placebo; structural levels show no edge
**Rules:** 15 markets (DAX, FTSE, CAC, SMI, Dow, NQ, SPX, JPN225, HK50, AUS200, Gold, EURUSD, GBPUSD, USDJPY, BTCUSD). Dukascopy CFD M1 BID data. Search 2015–2022, holdout 2023–Jun 2026 (one run). Levels tested: prior-day H/L, prior close, overnight extremes, weekly open, round numbers (multiples of 0.0100, 1 JPY, 10 USD). Placebo = same grid shifted by ¼ and ¾ step. First touch per day. Bounce = price reaches 10 bps on entry side within 60 min. Costs: fixed round-trip per market (e.g., gold 0.40 USD, EURUSD 1.3 pips, indices outside cash ×2.5). Benchmarks: random walk, placebo levels, random market (mirrored candles).
**Source:** Timon Krüger, "Gaps, Shocks, Levels: 2,435 Rules Without an Edge, and Round Numbers Break More Often Than Random Levels" (2026). URL: https://kruegeralgorithms.com/en/research/gaps-shocks-levels-round-numbers
**Evidence:** 9,474 round-level touches vs 19,502 placebo touches (8 years). Round bounce rate: 43.8% vs placebo 47.5% (t = −5.3, consistent across all 8 years). Random market: no gap (+0.5 pp, t=0.6). Fade at round level: −2.8 bps net (t=−28). Follow-through after break: −1.6 bps net. Osler's second prediction holds gross (+0.89 bps in 15 min, t=4.0) but fails net. Structural levels (prior-day H/L, prior close, etc.): touch rate real vs placebo ±4.5 to +5.4 pp (|t|<2 in 30 tests). First-touch follow-through: −1.54 bps net at US prior-day H/L (15 min, t=−3.34), −2.20 bps at EU prior close (30 min, t=−3.86). Price-levels category best net t = 0.49 (no edge).
**Critique:** CFD BID data (not tradeable mid); fixed cost model; 60-min horizon; first-touch-only; no multi-touch or age analysis; holdout only 3.4 years (low power); no volume/order-flow data.
**Survives costs?** No — all level rules negative net. Round numbers are actively harmful (break more often). Structural levels match placebo.
**Next step:** Treat as strong negative evidence. Do not allocate budget to round-number bounce/fade strategies on FX/gold. If testing structural levels, require multi-touch + confluence + regime filter to overcome this baseline.

---

## 6 · NOT-TO-TRADE · Tech Kick 2026 — XAUUSD M5 round numbers: no edge vs control levels
**Rules:** XAUUSD M5, live MT5 raw-spread feed, 2025-07-31 to 2026-08-04 (70,952 bars, $3,281–$5,595). Round levels: multiples of $10, $25, $50, $100. Control: same increments shifted 30% and 70% (prices nobody draws). Band = ±5% of increment. Approach = first bar entering band after being outside. Outcome at 60 min: reject (back on entry side) or break (through and stay). 24-bar cooldown (2 hrs) prevents correlated readings.
**Source:** Tech Kick, "Do Round Numbers Act as Support and Resistance on XAUUSD?" (2026). URL: https://techkick.me/blog/gold-round-numbers-support-resistance (data: https://huggingface.co/datasets/tekkick/xauusd-round-number-levels)
**Evidence:** 35,002 decided approaches. Pooled: round reject 56.6% vs control 56.1% (diff +0.45 pp, 95% CI [−0.65, +1.55] contains zero). By increment: $10 (54.2% vs 53.9%), $25 (57.1% vs 56.5%), $50 (60.9% vs 60.5%), $100 (69.8% vs 69.0%). Rising rejection rate with increment size is a band-width artefact (larger band = harder to break), not a market effect. $2 stop hit 81% within 1 hr by noise; median daily range ~$76.
**Critique:** Single year (2025–26), single symbol (XAUUSD), M5 only, 60-min horizon, fixed band % (not ATR-scaled), no costs in rejection rate (only in follow-up cost analysis), no multi-touch or age analysis.
**Survives costs?** No — raw rejection rates indistinguishable from control. The follow-up cost analysis shows tight stops at round numbers are hit by noise 81% of the time.
**Next step:** Confirm on TradeLab XAUUSD M1/M5 data across multiple years. Test whether structural levels (swing H/L, session extremes, VWAP, pivot points) outperform round numbers when filtered by touch count ≥3 and regime (ADX < 25).

---

## Good places for future searches
- https://kruegeralgorithms.com/en/research/gaps-shocks-levels-round-numbers — Massive 15-market, 8-year study with placebo controls and holdout; the definitive modern replication of Osler's round-number claims.
- https://techkick.me/blog/gold-round-numbers-support-resistance — Clean XAUUSD M5 study with open data (Hugging Face), matched control levels, and cost-aware interpretation.
- https://arxiv.org/abs/2101.07410 — Chung & Bellotti 2021: provides a replicable heuristic SR detector with b_prev and temporal decay analysis; codeable on M1 bars.
- https://www.nature.com/articles/srep04487 — Garzarelli et al. 2014: the foundational "bounce probability rises with touches" result on tick data; Supporting Information has full statistical tables.
- https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr125.pdf — Osler 2003 (J. Finance): the order-flow mechanism paper; essential for understanding *why* round numbers might work (take-profit clustering) and why breaks accelerate (stop-loss clustering).