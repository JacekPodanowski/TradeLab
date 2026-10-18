# Under test: the loose rules, waiting for their tests

Every rule here waits for its test (its `**Tested by:**` line: a formation, a strategy, or, for a fact our tools
are built on, the unit test or tools-audit item that applies it). **Nothing here is proven: don't build on it as
if it were** (that is [worked.md](worked.md)). When the test answers, the rule leaves this file:
**confirmed → its full text moves to worked.md's Proven; failed → one line in [failed.md](failed.md)**.
`tradelab knowledge check` lists every rule here with its tests' state and says which one must move. A new rule
comes in only with its test (knowledge/README.md).

## Trends

### K-trends-001 · 1-12-month moves tend to continue (time-series momentum)
**Rule:** A market that rose (fell) over the past 1-12 months tends to keep rising (falling) over the next months; the effect partly reverses beyond about a year.
**Applies to:** equity indices, FX, commodities and bonds (58 futures, 1965-2009); days to months, so a context filter for us, not an intraday signal.
**Source:** Moskowitz, T.J., Ooi, Y.H. & Pedersen, L.H. (2012), Time Series Momentum, Journal of Financial Economics 104(2). For BTC: K-crypto-002.
**Evidence:** paper (widely replicated; the basis of CTA returns, K-algo-006).
**Tested by:** strategy tsmom_12m (built 2026-10-06; backfill pending)
**Result (strategy tsmom_12m, 2026-10-10):** v1 1Y +0.192 ±0.184R/tr, 66 trades n<100; 3Y +0.063 ±0.109R/tr, 207 trades; 5Y +0.078 ±0.084R/tr, 348 trades; 10Y -0.012 ±0.058R/tr, 677 trades · v2 1Y +0.170 ±0.132R/tr, 144 trades; 3Y +0.050 ±0.079R/tr, 447 trades; 5Y +0.013 ±0.058R/tr, 753 trades; 10Y -0.045 ±0.043R/tr, 1342 trades · v3 1Y +0.169 ±0.174R/tr, 78 trades n<100; 3Y +0.091 ±0.107R/tr, 242 trades; 5Y +0.085 ±0.080R/tr, 407 trades; 10Y -0.014 ±0.057R/tr, 760 trades → results/BACKFILL.md
**Use:** optional filter for donchian_trend, supertrend_adx and ema_pullback: trade only in the direction of the sign of the last ~3-month return.

### K-trends-004 · Short horizons reverse, medium horizons continue
**Rule:** Over a week to a month, past winners tend to underperform past losers (reversal); over 3-12 months they keep outperforming (momentum, K-trends-001).
**Applies to:** documented mainly on equities, internationally; the horizon split is the standard view across asset classes.
**Source:** Jegadeesh, N. (1990), Journal of Finance 45(3); Lehmann, B. (1990), Quarterly Journal of Economics 105(1); Jegadeesh, Luo, Subrahmanyam & Titman, Short-Term Reversals and Longer-Term Momentum Around the World, SSRN 4069575.
**Evidence:** paper.
**Tested by:** formation nas100_down_week_long (the short-horizon reversal) and strategy tsmom_12m (the medium-horizon continuation)
**Result (formation nas100_down_week_long, 2026-10-06):** rejected (archived): no edge: excess -0.07 R, 90% CI top +0.02 < 0.1; as a trade -0.09R after costs on 183 → results/formations/nas100_down_week_long.md
**Result (strategy tsmom_12m, 2026-10-10):** v1 1Y +0.192 ±0.184R/tr, 66 trades n<100; 3Y +0.063 ±0.109R/tr, 207 trades; 5Y +0.078 ±0.084R/tr, 348 trades; 10Y -0.012 ±0.058R/tr, 677 trades · v2 1Y +0.170 ±0.132R/tr, 144 trades; 3Y +0.050 ±0.079R/tr, 447 trades; 5Y +0.013 ±0.058R/tr, 753 trades; 10Y -0.045 ±0.043R/tr, 1342 trades · v3 1Y +0.169 ±0.174R/tr, 78 trades n<100; 3Y +0.091 ±0.107R/tr, 242 trades; 5Y +0.085 ±0.080R/tr, 407 trades; 10Y -0.014 ±0.057R/tr, 760 trades → results/BACKFILL.md
**Use:** why our reversal family (rsi2_reversion, vwap_reversion, pdh_pdl_sweep) and trend family (donchian_trend, supertrend_adx, ema_pullback) must be judged on their own horizons. No change to any file.

### K-trends-010 · A breakdown inside a falling year loses: the gate's short side does not pay
**Rule:** The mirror of K-trends-009 fails: a short on a downside break (a band, a channel) taken while the 12-month return is below 0 loses after costs; bear years rally hard and the late shorts are squeezed.
**Applies to:** keltner_d1_trend (8 markets, the daily band), crypto_donchian_trend (bitcoin, ether), keltner_breakout (the H1/H4 band, weakest).
**Source:** our own backfills (2026-10-17): keltner_d1_trend v4 10Y +21.5R on 400 against v3 +40.1R on 288 (its shorts about -0.17R), crypto_donchian_trend v4 +55.0R on 163 against v2 +67.8R on 126 (about -0.35R), keltner_breakout v10 +232.9R on 3,139 against v9 +268.7R on 2,205 (about -0.04R); Daniel & Moskowitz 2016 (momentum crashes come from the short side in rebounds) for the mechanism.
**Evidence:** three versions' totals, not yet a strategy built on it.
**Tested by:** strategy bear_year_breakdown_reversal (the daily breakdown bought inside a falling year)
**Result (strategy bear_year_breakdown_reversal, 2026-10-17):** v1 1Y -0.385 ±0.331R/tr, 8 trades n<100; 3Y -0.145 ±0.269R/tr, 15 trades n<100; 5Y +0.033 ±0.140R/tr, 73 trades n<100; 10Y -0.097 ±0.105R/tr, 155 trades → results/BACKFILL.md

### K-trends-011 · Our trend edge grows with the size of the year's move
**Rule:** Inside K-trends-009, a trend entry earns in proportion to the strength of the 12-month move: entries in a year moved more than ~10-25% carry the edge, entries in a barely rising (or falling) year earn about 0 or lose after costs.
**Applies to:** keltner_breakout v9 (BTCUSD, XAUUSD, NAS100, GER40; oil the exception: K-trends-012), supertrend_ema200_trend v12 (BTCUSD, XAUUSD).
**Source:** our own job trend-mom12-strength (2026-10-17): keltner v9 above +25% 10Y +0.217 ±0.086 on 1,145 (score 3.71 vs 2.98), 0-25% +0.010 on 1,084; supertrend v12 above 10% 10Y +0.271 ±0.105 on 815 (3.94 vs 3.36), 0-10% -0.060 on 299; the trend books size by signal strength (Moskowitz, Ooi & Pedersen 2012; K-trends-001).
**Evidence:** filter jobs on the families' own trades, then version backfills: keltner v11 (+25%) 3.46 / 3.41 / 3.71 and supertrend v13 (±10%) 3.70 / 3.71 / 3.94 against their parents' 3.13 / 2.68 / 2.98 and 3.24 / 2.85 / 3.36 (3Y / 5Y / 10Y swing score). In units of the year's own volatility (trend-mom12-volscaled, 2026-10-17: a move above 0.5 × ATR(63 d) × √252) the cut is cleaner: keltner v9 10Y 3.87 (removed -0.109 on 491), supertrend v12 3.70 (removed +0.028 on 397). Not on new markets (trend-strong-new-markets-*: about 0), nor on the pullback rules (golden_master, ger40's close trend: the removed side earns more).
**Tested by:** job trend-mom12-volscaled (is it the move in units of its volatility?), job trend-mom12-strength-wide (the library's other trend rules), job trend-strong-new-markets-keltner, job trend-strong-new-markets-supertrend, job trend-volk-wide, job trend-volk-fine, job supertrend-v13-sides, job gold-breakout-v3-target, strategy keltner_breakout (v11, v13), strategy supertrend_ema200_trend (v13, v14), strategy nas100_macd_session (v3, v4)
**Result (job supertrend-v13-sides, 2026-10-18):** supertrend_ema200_trend@v13 base 3Y: +0.298 ±0.127R/tr, 436 trades screen ✓; supertrend_ema200_trend@v13 base 5Y: +0.273 ±0.116R/tr, 512 trades screen ✓; supertrend_ema200_trend@v13 base 10Y: +0.271 ±0.105R/tr, 815 trades screen ✓; supertrend_ema200_trend@v13 +long_only 3Y: +0.289 ±0.131R/tr, 414 trades screen ✓; supertrend_ema200_trend@v13 +long_only 5Y: +0.284 ±0.127R/tr, 431 trades screen ✓; supertrend_ema200_trend@v13 +long_only 10Y: +0.267 ±0.107R/tr, 686 trades screen ✓; … 3 more → results/jobs/supertrend-v13-sides.md
**Result (job gold-breakout-v3-target, 2026-10-18):** xauusd_h4_breakout_ema@v3 base 3Y: +0.457 ±0.228R/tr, 106 trades screen ✓; xauusd_h4_breakout_ema@v3 base 5Y: +0.417 ±0.224R/tr, 111 trades screen ✓; xauusd_h4_breakout_ema@v3 base 10Y: +0.267 ±0.173R/tr, 178 trades screen ✓; xauusd_h4_breakout_ema@v3 tp_r=1.5 3Y: +0.428 ±0.173R/tr, 129 trades screen ✓; xauusd_h4_breakout_ema@v3 tp_r=1.5 5Y: +0.430 ±0.170R/tr, 134 trades screen ✓; xauusd_h4_breakout_ema@v3 tp_r=1.5 10Y: +0.283 ±0.136R/tr, 212 trades screen ✓; … 6 more → results/jobs/gold-breakout-v3-target.md
**Result (strategy supertrend_ema200_trend, 2026-10-18):** v1 1Y +0.120 ±0.123R/tr, 223 trades; 3Y +0.093 ±0.074R/tr, 639 trades; 5Y +0.040 ±0.055R/tr, 1004 trades; 10Y +0.048 ±0.046R/tr, 1754 trades · v10 1Y +0.250 ±0.188R/tr, 212 trades; 3Y +0.256 ±0.121R/tr, 579 trades; 5Y +0.184 ±0.092R/tr, 915 trades; 10Y +0.137 ±0.072R/tr, 1635 trades · v11 1Y +0.250 ±0.261R/tr, 91 trades n<100; 3Y +0.318 ±0.206R/tr, 247 trades; 5Y +0.234 ±0.147R/tr, 381 trades; 10Y +0.203 ±0.113R/tr, 707 trades · v12 1Y +0.365 ±0.187R/tr, 176 trades; 3Y +0.247 ±0.121R/tr, 468 trades; 5Y +0.170 ±0.094R/tr, 672 trades; 10Y +0.182 ±0.083R/tr, 1114 trades · v13 1Y +0.413 ±0.194R/tr, 167 trades; 3Y +0.298 ±0.127R/tr, 436 trades; 5Y +0.273 ±0.116R/tr, 512 trades; 10Y +0.271 ±0.105R/tr, 815 trades · v14 1Y +0.419 ±0.218R/tr, 133 trades; 3Y +0.295 ±0.134R/tr, 398 trades; 5Y +0.275 ±0.125R/tr, 438 trades; 10Y +0.267 ±0.112R/tr, 717 trades · v2 1Y +0.172 ±0.146R/tr, 169 trades; 3Y +0.112 ±0.085R/tr, 471 trades; 5Y +0.081 ±0.069R/tr, 755 trades; 10Y +0.096 ±0.058R/tr, 1312 trades · v3 1Y +0.222 ±0.263R/tr, 108 trades; 3Y +0.112 ±0.144R/tr, 313 trades; 5Y +0.095 ±0.120R/tr, 493 trades; 10Y +0.074 ±0.092R/tr, 882 trades · v4 1Y +0.334 ±0.238R/tr, 169 trades; 3Y +0.210 ±0.137R/tr, 471 trades; 5Y +0.139 ±0.110R/tr, 755 trades; 10Y +0.170 ±0.093R/tr, 1312 trades · v5 1Y +0.346 ±0.272R/tr, 94 trades n<100; 3Y +0.198 ±0.176R/tr, 274 trades; 5Y +0.093 ±0.121R/tr, 479 trades; 10Y +0.176 ±0.118R/tr, 845 trades · v6 1Y +0.434 ±0.283R/tr, 129 trades; 3Y +0.264 ±0.159R/tr, 368 trades; 5Y +0.160 ±0.127R/tr, 596 trades; 10Y +0.181 ±0.108R/tr, 1033 trades · v7 1Y +0.333 ±0.238R/tr, 169 trades; 3Y +0.211 ±0.137R/tr, 471 trades; 5Y +0.140 ±0.110R/tr, 755 trades; 10Y +0.171 ±0.093R/tr, 1312 trades · v8 1Y +0.324 ±0.262R/tr, 169 trades; 3Y +0.242 ±0.157R/tr, 471 trades; 5Y +0.159 ±0.126R/tr, 755 trades; 10Y +0.182 ±0.107R/tr, 1312 trades · v9 1Y +0.267 ±0.139R/tr, 276 trades; 3Y +0.174 ±0.091R/tr, 765 trades; 5Y +0.123 ±0.066R/tr, 1202 trades; 10Y +0.110 ±0.055R/tr, 2135 trades → results/BACKFILL.md
**Result (strategy nas100_macd_session, 2026-10-18):** v1 1Y -0.048 ±0.156R/tr, 119 trades; 3Y +0.049 ±0.088R/tr, 361 trades; 5Y +0.077 ±0.068R/tr, 599 trades; 10Y -0.029 ±0.048R/tr, 1180 trades · v2 1Y -0.032 ±0.193R/tr, 75 trades n<100; 3Y +0.065 ±0.111R/tr, 225 trades; 5Y +0.093 ±0.087R/tr, 360 trades; 10Y +0.032 ±0.064R/tr, 648 trades · v3 1Y +0.602 ±0.892R/tr, 4 trades n<100; 3Y +0.129 ±0.155R/tr, 113 trades; 5Y +0.140 ±0.120R/tr, 187 trades; 10Y +0.093 ±0.088R/tr, 337 trades · v4 1Y -0.035 ±0.234R/tr, 52 trades n<100; 3Y +0.070 ±0.123R/tr, 185 trades; 5Y +0.110 ±0.101R/tr, 269 trades; 10Y +0.082 ±0.074R/tr, 485 trades → results/BACKFILL.md
**Result (strategy keltner_breakout, 2026-10-18):** v1 1Y -0.002 ±0.074R/tr, 554 trades; 3Y +0.066 ±0.047R/tr, 1641 trades; 5Y +0.040 ±0.035R/tr, 2660 trades; 10Y +0.027 ±0.026R/tr, 4926 trades · v10 1Y +0.161 ±0.144R/tr, 370 trades; 3Y +0.181 ±0.087R/tr, 1129 trades; 5Y +0.092 ±0.066R/tr, 1728 trades; 10Y +0.074 ±0.048R/tr, 3139 trades · v11 5Y +0.277 ±0.121R/tr, 617 trades; 10Y +0.217 ±0.086R/tr, 1145 trades · v12 1Y +0.251 ±0.201R/tr, 206 trades; 3Y +0.276 ±0.115R/tr, 711 trades; 5Y +0.212 ±0.099R/tr, 877 trades; 10Y +0.156 ±0.069R/tr, 1620 trades · v13 3Y +0.225 ±0.104R/tr, 837 trades; 5Y +0.207 ±0.096R/tr, 937 trades; 10Y +0.185 ±0.069R/tr, 1721 trades · v2 1Y +0.050 ±0.112R/tr, 259 trades; 3Y +0.085 ±0.065R/tr, 957 trades; 5Y +0.033 ±0.048R/tr, 1464 trades; 10Y +0.022 ±0.035R/tr, 2927 trades · v3 1Y +0.028 ±0.109R/tr, 583 trades; 3Y +0.111 ±0.069R/tr, 1748 trades; 5Y +0.072 ±0.050R/tr, 2831 trades; 10Y +0.049 ±0.037R/tr, 5209 trades · v4 1Y +0.025 ±0.108R/tr, 585 trades; 3Y +0.113 ±0.068R/tr, 1753 trades; 5Y +0.074 ±0.050R/tr, 2837 trades; 10Y +0.053 ±0.037R/tr, 5220 trades · v5 1Y +0.071 ±0.134R/tr, 632 trades; 3Y +0.131 ±0.083R/tr, 1919 trades; 5Y +0.088 ±0.061R/tr, 3093 trades; 10Y +0.066 ±0.045R/tr, 5674 trades · v6 1Y +0.066 ±0.134R/tr, 373 trades; 3Y +0.141 ±0.083R/tr, 1180 trades; 5Y +0.095 ±0.062R/tr, 1860 trades; 10Y +0.073 ±0.046R/tr, 3454 trades · v7 1Y +0.040 ±0.097R/tr, 734 trades; 3Y +0.062 ±0.059R/tr, 2246 trades; 5Y +0.040 ±0.044R/tr, 3667 trades; 10Y +0.015 ±0.032R/tr, 6812 trades · v9 1Y +0.154 ±0.161R/tr, 285 trades; 3Y +0.205 ±0.095R/tr, 981 trades; 5Y +0.150 ±0.082R/tr, 1212 trades; 10Y +0.122 ±0.059R/tr, 2205 trades → results/BACKFILL.md
**Result (job trend-volk-wide, 2026-10-18):** xauusd_h4_donchian@v6 base 5Y: +0.398 ±0.210R/tr, 131 trades screen ✓; xauusd_h4_donchian@v6 base 10Y: +0.194 ±0.162R/tr, 215 trades screen ✓; xauusd_h4_donchian@v6 +volk05 5Y: +0.510 ±0.238R/tr, 103 trades screen ✓; xauusd_h4_donchian@v6 +volk05 10Y: +0.287 ±0.186R/tr, 167 trades screen ✓; xauusd_h4_donchian@v6 -volk05 5Y: -0.080 ±0.405R/tr, 30 trades n<100; xauusd_h4_donchian@v6 -volk05 10Y: -0.164 ±0.313R/tr, 50 trades n<100; … 64 more → results/jobs/trend-volk-wide.md
**Result (job trend-volk-fine, 2026-10-18):** keltner_breakout@v9 base 5Y: +0.150 ±0.082R/tr, 1212 trades screen ✓; keltner_breakout@v9 base 10Y: +0.122 ±0.059R/tr, 2205 trades screen ✓; keltner_breakout@v9 +volk025 5Y: +0.177 ±0.088R/tr, 1068 trades screen ✓; keltner_breakout@v9 +volk025 10Y: +0.145 ±0.064R/tr, 1920 trades screen ✓; keltner_breakout@v9 -volk025 5Y: -0.006 ±0.198R/tr, 165 trades; keltner_breakout@v9 -volk025 10Y: -0.020 ±0.136R/tr, 301 trades; … 22 more → results/jobs/trend-volk-fine.md
**Result (job trend-strong-new-markets-supertrend, 2026-10-17):** supertrend_ema200_trend@v12 base 5Y: -0.010 ±0.034R/tr, 3181 trades; supertrend_ema200_trend@v12 base 10Y: -0.053 ±0.024R/tr, 5945 trades; supertrend_ema200_trend@v12 +mom12_very 5Y: +0.009 ±0.081R/tr, 680 trades; supertrend_ema200_trend@v12 +mom12_very 10Y: +0.017R/tr, 1012 trades; supertrend_ema200_trend@v12 -mom12_very 5Y: -0.021 ±0.037R/tr, 2597 trades; supertrend_ema200_trend@v12 -mom12_very 10Y: -0.068 ±0.026R/tr, 4933 trades; … 4 more → results/jobs/trend-strong-new-markets-supertrend.md
**Result (job trend-strong-new-markets-keltner, 2026-10-17):** keltner_breakout@v9 base 5Y: -0.005 ±0.055R/tr, 2201 trades; keltner_breakout@v9 base 10Y: -0.020 ±0.042R/tr, 3734 trades; keltner_breakout@v9 +mom12_very 5Y: +0.049 ±0.120R/tr, 513 trades; keltner_breakout@v9 +mom12_very 10Y: +0.032 ±0.096R/tr, 777 trades; keltner_breakout@v9 -mom12_very 5Y: -0.015 ±0.061R/tr, 1723 trades; keltner_breakout@v9 -mom12_very 10Y: -0.033 ±0.046R/tr, 2988 trades; … 4 more → results/jobs/trend-strong-new-markets-keltner.md
**Result (job trend-mom12-volscaled, 2026-10-17):** keltner_breakout@v9 base 5Y: +0.150 ±0.082R/tr, 1212 trades screen ✓; keltner_breakout@v9 base 10Y: +0.122 ±0.059R/tr, 2205 trades screen ✓; keltner_breakout@v9 +volk05 5Y: +0.207 ±0.096R/tr, 937 trades screen ✓; keltner_breakout@v9 +volk05 10Y: +0.185 ±0.069R/tr, 1721 trades screen ✓; keltner_breakout@v9 -volk05 5Y: -0.053 ±0.147R/tr, 281 trades; keltner_breakout@v9 -volk05 10Y: -0.109 ±0.104R/tr, 491 trades; … 14 more → results/jobs/trend-mom12-volscaled.md
**Result (job trend-mom12-strength-wide, 2026-10-17):** xauusd_h4_donchian@v6 base 5Y: +0.398 ±0.210R/tr, 131 trades screen ✓; xauusd_h4_donchian@v6 base 10Y: +0.194 ±0.162R/tr, 215 trades screen ✓; xauusd_h4_donchian@v6 +mom12_strong 5Y: +0.526 ±0.242R/tr, 100 trades screen ✓; xauusd_h4_donchian@v6 +mom12_strong 10Y: +0.312 ±0.190R/tr, 160 trades screen ✓; xauusd_h4_donchian@v6 -mom12_strong 5Y: -0.046 ±0.397R/tr, 32 trades n<100; xauusd_h4_donchian@v6 -mom12_strong 10Y: -0.084 ±0.290R/tr, 60 trades n<100; … 64 more → results/jobs/trend-mom12-strength-wide.md

### K-trends-012 · Oil and gas rallies in a strong year are sold by the producers' hedges
**Rule:** In oil and gas, a close above the upper Keltner band while the 12-month return is above +10% is followed by a fall, not a continuation: producers sell their output forward into strong rallies (hedging pressure), so the trend books' buying meets a natural seller.
**Applies to:** XTIUSD, XNGUSD (H1, H4).
**Source:** trend-mom12-strength (2026-10-17): keltner v9's oil breaks above +10% lose 10Y -0.247 ±0.160 on 138 (H1); de Roon, Nijman & Veld 2000 (hedging pressure in futures) for the mechanism.
**Evidence:** one market's losing trades inside a filter job; the reverse trade not yet tested.
**Tested by:** formation commodity_strong_year_band_fade
**Result (formation commodity_strong_year_band_fade, 2026-10-17):** rejected (archived): no edge: excess -0.03 R, 90% CI top +0.04 < 0.1; as a trade -0.44R after costs on 674 → results/formations/commodity_strong_year_band_fade.md

### K-trends-013 · An opening-range break needs a year that moved
**Rule:** NAS100's NY opening-range break (index_orb) earns only in a year whose 12-month move, either way, is more than half of its own volatility; in a quiet year (within ±0.5 vol) its breaks earn about 0. The year's direction does not matter (with it and against it both pay), unlike the trend rules (K-trends-009).
**Applies to:** index_orb (NAS100 M5); maybe the US open on US500, GER40 and gold, and the other timed flows (tokyo_fix_gotobi, the GER40 cash close).
**Source:** our own job index-orb-year-strength (2026-10-18): quiet years 10Y +0.038 ±0.180 on 400, the rest +0.222 ±0.114 on 1,116 (score 3.21 vs 2.81); a market moved by big flows (trend books sizing up, de-risking) carries the open's imbalance through the day, a range-bound one undoes it.
**Evidence:** one filter job on v2's own trades; the version not yet backfilled.
**Tested by:** strategy index_orb (v5), job orb-strong-year-other-opens, job year-strength-flow-trades
**Result (job orb-strong-year-other-opens, 2026-10-18):** index_orb@v2 base 3Y: -0.044 ±0.105R/tr, 1132 trades; index_orb@v2 base 5Y: -0.025 ±0.082R/tr, 1888 trades; index_orb@v2 base 10Y: -0.061 ±0.060R/tr, 3499 trades; index_orb@v2 +strong 3Y: -0.048 ±0.112R/tr, 986 trades; index_orb@v2 +strong 5Y: -0.058 ±0.104R/tr, 1125 trades; index_orb@v2 +strong 10Y: -0.052 ±0.079R/tr, 1973 trades; … 3 more → results/jobs/orb-strong-year-other-opens.md
**Result (strategy index_orb, 2026-10-18):** v1 1Y +0.104 ±0.245R/tr, 172 trades; 3Y +0.118 ±0.156R/tr, 514 trades; 5Y +0.144 ±0.122R/tr, 868 trades; 10Y +0.149 ±0.090R/tr, 1687 trades · v2 1Y +0.117 ±0.247R/tr, 170 trades; 3Y +0.130 ±0.157R/tr, 508 trades; 5Y +0.154 ±0.123R/tr, 860 trades; 10Y +0.155 ±0.091R/tr, 1676 trades · v3 1Y +0.146 ±0.249R/tr, 170 trades; 3Y +0.131 ±0.153R/tr, 508 trades; 5Y +0.143 ±0.119R/tr, 860 trades; 10Y +0.142 ±0.088R/tr, 1675 trades · v4 1Y +0.085 ±0.229R/tr, 170 trades; 3Y +0.112 ±0.152R/tr, 508 trades; 5Y +0.150 ±0.120R/tr, 860 trades; 10Y +0.153 ±0.089R/tr, 1676 trades · v5 1Y +0.077 ±0.263R/tr, 132 trades; 3Y +0.155 ±0.171R/tr, 428 trades; 5Y +0.192 ±0.143R/tr, 628 trades; 10Y +0.222 ±0.114R/tr, 1116 trades → results/BACKFILL.md
**Result (job year-strength-flow-trades, 2026-10-18):** tokyo_fix_gotobi@v1 base 3Y: +0.179 ±0.051R/tr, 492 trades screen ✓; tokyo_fix_gotobi@v1 base 5Y: +0.166 ±0.036R/tr, 813 trades screen ✓; tokyo_fix_gotobi@v1 base 10Y: +0.078 ±0.023R/tr, 1629 trades screen ✓; tokyo_fix_gotobi@v1 +quiet 3Y: +0.272 ±0.076R/tr, 260 trades screen ✓; tokyo_fix_gotobi@v1 +quiet 5Y: +0.214 ±0.057R/tr, 390 trades screen ✓; tokyo_fix_gotobi@v1 +quiet 10Y: +0.087 ±0.033R/tr, 835 trades screen ✓; … 36 more → results/jobs/year-strength-flow-trades.md

### K-trends-014 · The monthly trend books rebalance with a strong year at the month turn
**Rule:** In a market whose 12-month move is more than half of its yearly volatility, the price moves further the year's way over the 3 days after the month's last trading day more than it does mid-month: the monthly-rebalanced trend products (TSMOM funds, CTA replicators) add on the turn.
**Applies to:** indices, metals, oil and FX (15 symbols, H1), both ways; crypto left out.
**Source:** Moskowitz, Ooi & Pedersen 2012 (positions scaled by signal ÷ vol, rebalanced monthly; K-trends-001); K-trends-011 (our trend edge sits in those years); the plain turn of the month failed (K-indices-003).
**Evidence:** none yet.
**Tested by:** formation cta_month_turn_strong_year, formation cta_mid_month_strong_year_control (the same rule mid-month: the drift alone)
**Result (formation cta_month_turn_strong_year, 2026-10-18):** needs_more_data (archived): inconclusive: excess +0.06 R, q 0.409; as a trade +0.02R after costs on 635 → results/formations/cta_month_turn_strong_year.md
**Result (formation cta_mid_month_strong_year_control, 2026-10-18):** rejected (archived): no edge: excess -0.06 R, 90% CI top -0.00 < 0.1; as a trade -0.10R after costs on 665 → results/formations/cta_mid_month_strong_year_control.md

### K-trends-009 · Our trend rules earn only on the side of the 12-month return
**Rule:** A trend entry (a breakout, a Supertrend flip) taken against the sign of the market's 12-month return earns about 0 or less after costs; the edge of our trend rules sits in the entries with it.
**Applies to:** keltner_breakout (H1/H4), supertrend_ema200_trend (BTCUSD, XAUUSD), the gold H4 breakouts; not index_orb (an intraday breakout, whose trades against the year earn more).
**Source:** our own job trend-mom12-gate (2026-10-16): keltner_breakout v6 +0.122 with the year on 2,205, -0.031 against on 884 (10Y); supertrend v9 +0.182 with, +0.013 against (supertrend-d1-gate); K-trends-001 (Moskowitz, Ooi & Pedersen 2012) for the mechanism.
**Evidence:** our backfills (one job per family, every row in the ledger); not yet a version backfill.
**Tested by:** job trend-mom12-strength (does it grow with the year's move?), job trend-year-dip-resume, job trend-mom-gate-length (is it robust to 3 and 6 months?), job trend-mom12-rescue-a, job trend-mom12-rescue-b, strategy keltner_breakout (v9, v10), strategy keltner_d1_trend (v3, v4), strategy crypto_donchian_trend (v4)
**Result (job trend-mom12-rescue-b, 2026-10-17):** lw_vol_breakout_f@v1 base 5Y: -0.030 ±0.077R/tr, 1210 trades; lw_vol_breakout_f@v1 base 10Y: -0.002 ±0.056R/tr, 2350 trades; lw_vol_breakout_f@v1 +d1_mom12_with 5Y: -0.004 ±0.106R/tr, 645 trades; lw_vol_breakout_f@v1 +d1_mom12_with 10Y: +0.001 ±0.082R/tr, 1104 trades; lw_vol_breakout_f@v1 -d1_mom12_with 5Y: -0.059 ±0.112R/tr, 568 trades; lw_vol_breakout_f@v1 -d1_mom12_with 10Y: -0.035 ±0.084R/tr, 1026 trades; … 42 more → results/jobs/trend-mom12-rescue-b.md
**Result (job trend-mom-gate-length, 2026-10-17):** keltner_breakout@v6 base 5Y: +0.095 ±0.062R/tr, 1860 trades screen ✓; keltner_breakout@v6 base 10Y: +0.073 ±0.046R/tr, 3454 trades screen ✓; keltner_breakout@v6 +d1_mom3_with 5Y: +0.113 ±0.080R/tr, 1210 trades screen ✓; keltner_breakout@v6 +d1_mom3_with 10Y: +0.088 ±0.057R/tr, 2314 trades screen ✓; keltner_breakout@v6 -d1_mom3_with 5Y: +0.062 ±0.098R/tr, 645 trades screen ✓; keltner_breakout@v6 -d1_mom3_with 10Y: +0.053 ±0.078R/tr, 1110 trades screen ✓; … 22 more → results/jobs/trend-mom-gate-length.md
**Result (strategy keltner_d1_trend, 2026-10-17):** v1 1Y +0.239 ±0.473R/tr, 46 trades n<100; 3Y +0.295 ±0.250R/tr, 131 trades; 5Y +0.282 ±0.198R/tr, 197 trades; 10Y +0.115 ±0.130R/tr, 377 trades · v2 1Y +0.439 ±0.617R/tr, 60 trades n<100; 3Y +0.309 ±0.264R/tr, 184 trades; 5Y +0.285 ±0.198R/tr, 280 trades; 10Y +0.122 ±0.127R/tr, 539 trades · v3 1Y +0.301 ±0.518R/tr, 41 trades n<100; 3Y +0.341 ±0.274R/tr, 115 trades; 5Y +0.305 ±0.244R/tr, 152 trades; 10Y +0.139 ±0.155R/tr, 288 trades · v4 1Y +0.333 ±0.470R/tr, 46 trades n<100; 3Y +0.322 ±0.254R/tr, 126 trades; 5Y +0.177 ±0.187R/tr, 206 trades; 10Y +0.054 ±0.120R/tr, 400 trades → results/BACKFILL.md
**Result (strategy keltner_breakout, 2026-10-18):** v1 1Y -0.002 ±0.074R/tr, 554 trades; 3Y +0.066 ±0.047R/tr, 1641 trades; 5Y +0.040 ±0.035R/tr, 2660 trades; 10Y +0.027 ±0.026R/tr, 4926 trades · v10 1Y +0.161 ±0.144R/tr, 370 trades; 3Y +0.181 ±0.087R/tr, 1129 trades; 5Y +0.092 ±0.066R/tr, 1728 trades; 10Y +0.074 ±0.048R/tr, 3139 trades · v11 5Y +0.277 ±0.121R/tr, 617 trades; 10Y +0.217 ±0.086R/tr, 1145 trades · v12 1Y +0.251 ±0.201R/tr, 206 trades; 3Y +0.276 ±0.115R/tr, 711 trades; 5Y +0.212 ±0.099R/tr, 877 trades; 10Y +0.156 ±0.069R/tr, 1620 trades · v13 3Y +0.225 ±0.104R/tr, 837 trades; 5Y +0.207 ±0.096R/tr, 937 trades; 10Y +0.185 ±0.069R/tr, 1721 trades · v2 1Y +0.050 ±0.112R/tr, 259 trades; 3Y +0.085 ±0.065R/tr, 957 trades; 5Y +0.033 ±0.048R/tr, 1464 trades; 10Y +0.022 ±0.035R/tr, 2927 trades · v3 1Y +0.028 ±0.109R/tr, 583 trades; 3Y +0.111 ±0.069R/tr, 1748 trades; 5Y +0.072 ±0.050R/tr, 2831 trades; 10Y +0.049 ±0.037R/tr, 5209 trades · v4 1Y +0.025 ±0.108R/tr, 585 trades; 3Y +0.113 ±0.068R/tr, 1753 trades; 5Y +0.074 ±0.050R/tr, 2837 trades; 10Y +0.053 ±0.037R/tr, 5220 trades · v5 1Y +0.071 ±0.134R/tr, 632 trades; 3Y +0.131 ±0.083R/tr, 1919 trades; 5Y +0.088 ±0.061R/tr, 3093 trades; 10Y +0.066 ±0.045R/tr, 5674 trades · v6 1Y +0.066 ±0.134R/tr, 373 trades; 3Y +0.141 ±0.083R/tr, 1180 trades; 5Y +0.095 ±0.062R/tr, 1860 trades; 10Y +0.073 ±0.046R/tr, 3454 trades · v7 1Y +0.040 ±0.097R/tr, 734 trades; 3Y +0.062 ±0.059R/tr, 2246 trades; 5Y +0.040 ±0.044R/tr, 3667 trades; 10Y +0.015 ±0.032R/tr, 6812 trades · v9 1Y +0.154 ±0.161R/tr, 285 trades; 3Y +0.205 ±0.095R/tr, 981 trades; 5Y +0.150 ±0.082R/tr, 1212 trades; 10Y +0.122 ±0.059R/tr, 2205 trades → results/BACKFILL.md
**Result (strategy crypto_donchian_trend, 2026-10-17):** v1 1Y +0.482 ±1.176R/tr, 16 trades n<100; 3Y +0.743 ±0.791R/tr, 45 trades n<100; 5Y +0.741 ±0.591R/tr, 69 trades n<100; 10Y +0.619 ±0.462R/tr, 119 trades · v2 1Y +0.303 ±0.809R/tr, 19 trades n<100; 3Y +0.534 ±0.624R/tr, 50 trades n<100; 5Y +0.539 ±0.482R/tr, 75 trades n<100; 10Y +0.538 ±0.388R/tr, 126 trades · v3 1Y -0.063 ±0.761R/tr, 24 trades n<100; 3Y +0.225 ±0.527R/tr, 67 trades n<100; 5Y +0.244 ±0.421R/tr, 106 trades; 10Y +0.178 ±0.345R/tr, 174 trades · v4 1Y +0.303 ±0.809R/tr, 19 trades n<100; 3Y +0.538 ±0.568R/tr, 57 trades n<100; 5Y +0.360 ±0.382R/tr, 100 trades; 10Y +0.338 ±0.315R/tr, 163 trades → results/BACKFILL.md
**Result (job trend-year-dip-resume, 2026-10-17):** supertrend_ema200_trend@v12 base 5Y: +0.170 ±0.094R/tr, 672 trades screen ✓; supertrend_ema200_trend@v12 base 10Y: +0.182 ±0.083R/tr, 1114 trades screen ✓; supertrend_ema200_trend@v12 +d1_mom1_against 5Y: +0.325 ±0.197R/tr, 167 trades screen ✓; supertrend_ema200_trend@v12 +d1_mom1_against 10Y: +0.223 ±0.172R/tr, 296 trades screen ✓; supertrend_ema200_trend@v12 -d1_mom1_against 5Y: +0.118 ±0.106R/tr, 505 trades screen ✓; supertrend_ema200_trend@v12 -d1_mom1_against 10Y: +0.167 ±0.095R/tr, 818 trades screen ✓; … 14 more → results/jobs/trend-year-dip-resume.md
**Result (job trend-mom12-strength, 2026-10-17):** keltner_breakout@v9 base 5Y: +0.150 ±0.082R/tr, 1212 trades screen ✓; keltner_breakout@v9 base 10Y: +0.122 ±0.059R/tr, 2205 trades screen ✓; keltner_breakout@v9 +mom12_strong 5Y: +0.179 ±0.091R/tr, 1018 trades screen ✓; keltner_breakout@v9 +mom12_strong 10Y: +0.151 ±0.066R/tr, 1838 trades screen ✓; keltner_breakout@v9 -mom12_strong 5Y: +0.024 ±0.180R/tr, 208 trades; keltner_breakout@v9 -mom12_strong 10Y: -0.009 ±0.122R/tr, 392 trades; … 14 more → results/jobs/trend-mom12-strength.md
**Result (job trend-mom12-rescue-a, 2026-10-17):** ichimoku_tk_cloud@v2 base 5Y: +0.017 ±0.058R/tr, 3102 trades; ichimoku_tk_cloud@v2 base 10Y: -0.056 ±0.041R/tr, 5747 trades; ichimoku_tk_cloud@v2 +d1_mom12_with 5Y: +0.040 ±0.067R/tr, 2478 trades screen ✓; ichimoku_tk_cloud@v2 +d1_mom12_with 10Y: -0.049 ±0.045R/tr, 4856 trades; ichimoku_tk_cloud@v2 -d1_mom12_with 5Y: -0.096 ±0.145R/tr, 424 trades; ichimoku_tk_cloud@v2 -d1_mom12_with 10Y: -0.069 ±0.107R/tr, 782 trades; … 12 more → results/jobs/trend-mom12-rescue-a.md
**Use:** the gate `mom_d = roc(252) on D1`, long only above 0, short only below; asked of every candidate by its auto-regime job (`d1_mom12_with`).

## Indices (NAS100)

## Gold (XAUUSD)

## Energy (XTIUSD)

## Crypto (BTCUSD)

## Sessions and time

### K-sessions-002 · The FX day ends at 17:00 New York
**Rule:** Brokers roll positions and charge swap at 17:00 New York (the FX daily candle boundary, a 5-day week); spreads widen for some minutes around it (K-costs-003).
**Applies to:** FX and gold; anything held over 17:00 New York.
**Source:** broker mechanics, e.g. Pepperstone, FX Swap Trading: How Do Forex Swaps Work? (pepperstone.com).
**Evidence:** practitioner (mechanics, undisputed).
**Tested by:** test test_the_trading_day_leaves_no_sunday_stub_and_yesterday_on_monday_is_friday (I-003)
**Use:** daily levels for FX and gold use `prev_day` with rollover "17:00" America/New_York, never the UTC day (TOOLS_AUDIT A-06). No entries in the minutes around 17:00 New York.

### K-sessions-003 · For two to three weeks a year, London and New York are one hour closer
**Rule:** The US moves its clocks on the second Sunday of March and the first Sunday of November, Europe on the last Sundays of March and October, so for about three weeks in March and one in October-November the London-New York gap is 4 hours instead of 5, and US releases (08:30 New York) come an hour earlier in London time.
**Applies to:** everything with a session window; most of all strategies anchored in London time that react to New York events.
**Source:** the official daylight-saving rules of the US and the EU (calendar fact). We also saw it in data: HistData's timestamps follow the European switch (research/DATA_SOURCES.md).
**Evidence:** practitioner (calendar fact, checked in data).
**Tested by:** test test_dst_switch_keeps_local_wall_clock (session times are local, so the DST weeks shift by themselves)
**Use:** define every window in the market's own time zone (`session.timezone`), never as a fixed UTC offset; our engine does this. A result that changes in those weeks is a time-zone effect, not an edge.

## Liquidity and stops

## Algo footprints

### K-algo-006 · Managed-futures (CTA) returns are mostly 1-12-month trend following
**Rule:** The returns of managed-futures funds and CTAs are largely explained by simple time-series momentum over 1-, 3- and 12-month lookbacks, so their collective flows follow multi-month trends and change slowly.
**Applies to:** every liquid futures market: indices, FX, gold, oil; days to months.
**Source:** Hurst, B., Ooi, Y.H. & Pedersen, L.H. (2013), Demystifying Managed Futures, Journal of Investment Management 11(3); the momentum itself: K-trends-001.
**Evidence:** paper.
**Tested by:** strategy tsmom_12m (built 2026-10-06: 12-month momentum on all 7 symbols, the CTA core signal; backfill pending)
**Result (strategy tsmom_12m, 2026-10-10):** v1 1Y +0.192 ±0.184R/tr, 66 trades n<100; 3Y +0.063 ±0.109R/tr, 207 trades; 5Y +0.078 ±0.084R/tr, 348 trades; 10Y -0.012 ±0.058R/tr, 677 trades · v2 1Y +0.170 ±0.132R/tr, 144 trades; 3Y +0.050 ±0.079R/tr, 447 trades; 5Y +0.013 ±0.058R/tr, 753 trades; 10Y -0.045 ±0.043R/tr, 1342 trades · v3 1Y +0.169 ±0.174R/tr, 78 trades n<100; 3Y +0.091 ±0.107R/tr, 242 trades; 5Y +0.085 ±0.080R/tr, 407 trades; 10Y -0.014 ±0.057R/tr, 760 trades → results/BACKFILL.md
**Use:** CTA flow is a slow tailwind for H1-H4 trend trades in the direction of the multi-month trend (optional filter for donchian_trend, supertrend_adx, ema_pullback), not an intraday signal.

## Costs and execution (facts our tools are built on)

### K-costs-001 · The fill is the next price, not the signal bar's close
**Rule:** A signal computed on a closed bar can only be filled after that bar: at the next bar's open plus the spread and slippage. Filling at the signal bar's own close is a small lookahead that flatters every short-horizon strategy.
**Applies to:** every strategy and backtest.
**Source:** standard practice in backtesting engines, e.g. backtrader executes market orders at the next bar's open by default (backtrader documentation, Order execution logic, backtrader.com/docu/order-creation-execution/order-creation-execution/).
**Evidence:** practitioner (industry standard).
**Tested by:** test test_the_signal_bar_close_never_fills (the backtester fills at the next bar's open, A-01)
**Use:** the backtester must fill at the next open plus costs (TOOLS_AUDIT A-01, high risk).

### K-costs-002 · Published raw spreads are a floor, not an average
**Rule:** Raw-spread accounts advertise spreads near 0.0-0.1 pip on EURUSD, GBPUSD and USDJPY, a few tenths on gold, plus a commission of about 3.5 USD per lot per side on FX and gold; indices and BTC are spread-only. These are minimums or averages over liquid hours: spreads are wider outside them.
**Applies to:** all our symbols, IC Markets Raw and Pepperstone Razor (our brokers).
**Source:** IC Markets, Raw Spread account page; Pepperstone, Trading spreads, swap rates and commissions page (both read 2026-09-29).
**Evidence:** practitioner (broker-published).
**Tested by:** audit A-02 (the Trader's recorded spreads against the cost model: SUMMARY.md COSTS)
**Use:** a lower bound only. The cost model uses the spreads the Trader records, per hour (TOOLS_AUDIT A-02); until then assume 1.5-2x the published figure.

### K-costs-003 · Spreads and slippage jump exactly when breakouts fire
**Rule:** Spreads widen and stop or market orders slip at the daily rollover (17:00 New York), at session opens (above all the Sunday open) and at scheduled releases (K-sessions-004): the moments breakout and sweep strategies are built to trade.
**Applies to:** stop and market entries on all our symbols in those windows.
**Source:** broker documentation of rollover and weekend-open spreads; practitioner reports on NFP and FOMC spreads (magnitudes not verified). The Trader's own spread records will measure it for us.
**Evidence:** practitioner (the direction is undisputed, the size is not verified).
**Tested by:** audit A-25 (the Trader's slippage and drift at index_orb's open entries; T-60)
**Use:** costs by hour and a slippage premium on breakout bars in the cost model (TOOLS_AUDIT A-02); affects london_breakout, index_orb, pdh_pdl_sweep, squeeze_breakout, donchian_trend, supertrend_adx.

### K-costs-005 · Holding overnight costs swap, three times on Wednesdays
**Rule:** Positions open at 17:00 New York pay (rarely earn) a financing charge: the rate differential plus the broker's markup for FX and gold, a financing rate for index and crypto CFDs (usually a cost on both sides for crypto). Wednesday's charge is tripled to cover the weekend.
**Applies to:** donchian_trend, ema_pullback, supertrend_adx (hold up to 48 h); not the flat-by-evening strategies.
**Source:** Pepperstone, FX Swap Trading: How Do Forex Swaps Work?; EBC Financial Group, Triple swap Wednesday (ebc.com). Per-symbol rates: the broker's symbol data.
**Evidence:** practitioner (broker mechanics).
**Tested by:** test test_a_position_held_over_the_rollover_pays_its_swap (swaps per rollover, the triple day: A-24)
**Use:** the cost model needs a swap term per symbol and side, tripled on Wednesdays, for every trade held over 17:00 New York.

## Mass psychology (the Researcher, 2026-10-13)

### K-mass-001 · A one-day panic is forced selling and rebounds within a week
**Rule:** When a market closes a day more than 2.5 daily ATR below the previous close, price recovers at least 0.5 ATR within the next 5 days more often than on random days.
**Applies to:** indices, gold, silver, oil and the major FX pairs, the daily close.
**Source:** De Bondt & Thaler (1985), Does the Stock Market Overreact?, Journal of Finance 40(3); Brunnermeier & Pedersen (2009), Market Liquidity and Funding Liquidity, Review of Financial Studies 22(6). Our trend_crash_rebound_wide (a fall with a volatility spike) was inconclusive: this is the simpler one-day form.
**Evidence:** paper.
**Owner:** Researcher
**Tested by:** formation herd_climax_reversal
**Result (formation herd_climax_reversal, 2026-10-13):** needs_more_data (archived): 39 events < 100 → results/formations/herd_climax_reversal.md
**Use:** if confirmed, a reversal entry after a capitulation day; if flat, a trend filter must not be switched off on panic days.

### K-mass-004 · Extreme greed does not mark a selling chance, or only a weak one
**Rule:** After the crypto Fear & Greed Index closes above 75, BTCUSD and ETHUSD fall over the next 4 weeks no more often than after random days; likewise US500 and NAS100 after CNN's index closes above 75. The mirror of K-mass-003: if fear pays and greed does not, a mood strategy is long-only.
**Applies to:** BTCUSD, ETHUSD (crypto index since 2018); US500, NAS100 (CNN's index since 2021).
**Source:** Baker & Wurgler (2006), Investor Sentiment and the Cross-Section of Stock Returns, Journal of Finance 61(4); Brown & Cliff (2004), Journal of Empirical Finance 11(1).
**Evidence:** paper.
**Owner:** Researcher
**Tested by:** formation crypto_extreme_greed_pullback (BTCUSD, ETHUSD), formation fear_index_extreme_greed_pullback (US500, NAS100); both read the `sentiment` indicator
**Result (formation fear_index_extreme_greed_pullback, 2026-10-14):** needs_more_data (archived): 20 events < 100 → results/formations/fear_index_extreme_greed_pullback.md
**Result (formation crypto_extreme_greed_pullback, 2026-10-14):** needs_more_data (archived): 42 events < 100 → results/formations/crypto_extreme_greed_pullback.md
**Use:** if greed does predict falls, a short or a risk-reduction filter at extreme greed; if not, mood is used only on the fear side.

### K-mass-003 · After the crowd's fear index falls below 25, stocks rise over the next month more often than on random days
**Rule:** The days after CNN's Fear & Greed Index closes below 25 (extreme fear), US500 rises over the next 20 trading days more often than after random days; the mirror above 75 (extreme greed) is weaker or absent.
**Applies to:** US500 and NAS100, daily, the index since 2021 (results/data/sentiment.csv); the crypto index since 2018 for BTCUSD.
**Source:** Brown & Cliff (2004), Investor Sentiment and the Near-Term Stock Market, Journal of Empirical Finance 11(1); Baker & Wurgler (2006), Investor Sentiment and the Cross-Section of Stock Returns, Journal of Finance 61(4).
**Evidence:** paper.
**Owner:** Researcher
**Tested by:** formation fear_index_extreme_fear_rebound (US500, NAS100), formation crypto_fear_extreme_fear_rebound (BTCUSD, ETHUSD); both read the `sentiment` indicator (point in time)
**Result (formation fear_index_extreme_fear_rebound, 2026-10-13):** needs_more_data (archived): 38 events < 100 → results/formations/fear_index_extreme_fear_rebound.md
**Result (formation crypto_fear_extreme_fear_rebound, 2026-10-13):** needs_more_data (archived): 82 events < 100 → results/formations/crypto_fear_extreme_fear_rebound.md
**Use:** a sizing or entry filter on long-only strategies in extreme fear; today's reading is 46 (neutral), so no signal now.

### K-mass-005 · Only extreme fear pays, not mild fear
**Rule:** After CNN's Fear & Greed Index closes from 25 up to 40 (fear, not extreme), US500 and NAS100 rise over the next 20 trading days no more often than after random days. The control for K-mass-003: if mild fear pays as much as extreme fear, the buying edge is stocks' drift, not the crowd's fear.
**Applies to:** US500 and NAS100, daily, the index since 2021 (results/data/sentiment.csv).
**Source:** Brown & Cliff (2004), Investor Sentiment and the Near-Term Stock Market, Journal of Empirical Finance 11(1); Baker & Wurgler (2006), Journal of Finance 61(4).
**Evidence:** paper.
**Owner:** Researcher
**Tested by:** formation fear_index_mild_fear_control (reads the `sentiment` indicator, point in time)
**Result (formation fear_index_mild_fear_control, 2026-10-15):** needs_more_data (archived): 66 events < 100 → results/formations/fear_index_mild_fear_control.md
**Use:** if it pays as much as extreme fear, a fear filter adds nothing over buy-and-hold on stocks; if not, the extreme threshold is the signal.

### K-mass-006 · A one-day collapse of the fear index is followed by a US stock rebound
**Rule:** After CNN's Fear & Greed Index closes 8 or more points below its reading of the day before, US500 and NAS100 reach +2 daily ATR before -1 ATR within the next 20 trading days more often than after random days. Tests the speed of the mood, K-mass-003 tests its level.
**Applies to:** US500 and NAS100, daily, the index since 2021 (results/data/sentiment.csv).
**Source:** forced de-risking in Brunnermeier & Pedersen (2009), Market Liquidity and Funding Liquidity, Review of Financial Studies 22(6); the 14 October 2026 case (45 to 27).
**Evidence:** paper.
**Owner:** Researcher
**Tested by:** formation fear_index_sharp_drop_rebound (reads the `sentiment` indicator, point in time)
**Result (formation fear_index_sharp_drop_rebound, 2026-10-16):** needs_more_data (archived): 64 events < 100 → results/formations/fear_index_sharp_drop_rebound.md
**Result (widened copy fear_index_sharp_drop_rebound_wide, 2026-10-17):** inconclusive: 576 events, excess -0.01 R, interval [-0.18, +0.15], +0.04R a trade after costs on 896 → results/formations/fear_index_sharp_drop_rebound_wide.md
**Use:** an entry trigger for a long-only mood strategy if it holds; it does not look like holding. 16 October (30 to 18) is a fresh case.

### K-mass-007 · Extreme fear is a streak, not a spike
**Rule:** After CNN's Fear & Greed Index closes below 25, it closes below 40 on each of the next 5 trading days in more than half of the cases (not a one-day dip that reverts at once).
**Applies to:** the index itself, since 2021 (results/data/sentiment.csv); a statistic on the mood series, no price test.
**Source:** loss aversion and risk limits keep de-risked crowds away (Kahneman & Tversky 1979; Brunnermeier & Pedersen 2009); the 14-16 October 2026 sequence (45, 27, 30, 18).
**Evidence:** none yet.
**Owner:** Researcher
**Tested by:** test being built (PLAN.md For the Developer: a mood-history statistic)
**Use:** decides whether a mood strategy buys the first extreme-fear close or waits for the index to recover.
