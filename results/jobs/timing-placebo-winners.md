# JOB timing-placebo-winners | placebo | xauusd_h4_donchian@v1, xauusd_h4_breakout_ema@v1, w52wh_long@v1, supertrend_ema200_trend@v4, index_orb@v2, golden_master@v1, crypto_donchian_trend@v1 | 2026-10-11 17:19 UTC | 88 runs in 1471s
Q: Do our proven and candidate versions pick better moments than entering at any moment their filters allow?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v1 | base | 5Y | 156 | +49.5 | +0.318 ±0.192 | screen ✓ |
| xauusd_h4_donchian@v1 | base | 10Y | 291 | +40.7 | +0.140 ±0.138 | screen ✓ |
| xauusd_h4_donchian@v1 | flip | 5Y | 201 | -65.5 | -0.326 ±0.145 |  |
| xauusd_h4_donchian@v1 | flip | 10Y | 359 | -89.0 | -0.248 ±0.112 |  |
| xauusd_h4_donchian@v1 | anytime | 5Y | 307 | +50.9 | +0.166 ±0.134 | screen ✓ |
| xauusd_h4_donchian@v1 | anytime | 10Y | 564 | +45.2 | +0.080 ±0.098 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | base | 5Y | 168 | +45.7 | +0.272 ±0.178 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | base | 10Y | 325 | +32.6 | +0.100 ±0.127 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | flip | 5Y | 229 | -74.0 | -0.323 ±0.133 |  |
| xauusd_h4_breakout_ema@v1 | flip | 10Y | 425 | -93.4 | -0.220 ±0.101 |  |
| xauusd_h4_breakout_ema@v1 | anytime | 5Y | 317 | +43.4 | +0.137 ±0.128 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | anytime | 10Y | 584 | +43.0 | +0.074 ±0.093 | screen ✓ |
| w52wh_long@v1 | base | 5Y | 120 | +14.4 | +0.120 ±0.132 | screen ✓ |
| w52wh_long@v1 | base | 10Y | 227 | +18.9 | +0.083 ±0.093 | screen ✓ |
| w52wh_long@v1 | flip | 5Y | 142 | -27.7 | -0.195 ±0.111 |  |
| w52wh_long@v1 | flip | 10Y | 265 | -52.9 | -0.200 ±0.081 |  |
| w52wh_long@v1 | anytime | 5Y | 302 | +13.0 | +0.043 ±0.082 | screen ✓ |
| w52wh_long@v1 | anytime | 10Y | 599 | +1.1 | +0.002 ±0.057 |  |
| supertrend_ema200_trend@v4 | base | 5Y | 755 | +105.2 | +0.139 ±0.110 | screen ✓ |
| supertrend_ema200_trend@v4 | base | 10Y | 1312 | +223.3 | +0.170 ±0.093 | screen ✓ |
| supertrend_ema200_trend@v4 | flip | 5Y | 755 | -54.4 | -0.072 ±0.059 |  |
| supertrend_ema200_trend@v4 | flip | 10Y | 1311 | -192.1 | -0.147 ±0.046 |  |
| supertrend_ema200_trend@v4 | anytime_long | 5Y | 4387 | +77.6 | +0.018 ±0.022 | screen ✓ |
| supertrend_ema200_trend@v4 | anytime_long | 10Y | 7985 | -99.6 | -0.012 ±0.016 |  |
| supertrend_ema200_trend@v4 | anytime_short | 5Y | 4513 | -174.4 | -0.039 ±0.015 |  |
| supertrend_ema200_trend@v4 | anytime_short | 10Y | 8262 | -490.7 | -0.059 ±0.012 |  |
| index_orb@v2 | base | 5Y | 860 | +132.2 | +0.154 ±0.123 | screen ✓ |
| index_orb@v2 | base | 10Y | 1676 | +259.9 | +0.155 ±0.091 | screen ✓ |
| index_orb@v2 | flip | 5Y | 858 | -85.0 | -0.099 ±0.112 |  |
| index_orb@v2 | flip | 10Y | 1673 | -293.7 | -0.176 ±0.078 |  |
| index_orb@v2 | anytime_long | 5Y | 736 | +38.7 | +0.053 ±0.145 |  |
| index_orb@v2 | anytime_long | 10Y | 1466 | -60.7 | -0.041 ±0.096 |  |
| index_orb@v2 | anytime_short | 5Y | 733 | -47.6 | -0.065 ±0.151 |  |
| index_orb@v2 | anytime_short | 10Y | 1398 | -159.7 | -0.114 ±0.109 |  |
| golden_master@v1 | base | 5Y | 228 | +47.4 | +0.208 ±0.182 | screen ✓ |
| golden_master@v1 | base | 10Y | 429 | +26.3 | +0.061 ±0.128 |  |
| golden_master@v1 | flip | 5Y | 191 | -26.1 | -0.137 ±0.183 |  |
| golden_master@v1 | flip | 10Y | 363 | -57.7 | -0.159 ±0.131 |  |
| golden_master@v1 | anytime | 5Y | 3114 | -421.1 | -0.135 ±0.047 |  |
| golden_master@v1 | anytime | 10Y | 6350 | -1223.4 | -0.193 ±0.032 |  |
| crypto_donchian_trend@v1 | base | 5Y | 69 | +51.1 | +0.741 ±0.591 | n<100 screen ✓ |
| crypto_donchian_trend@v1 | base | 10Y | 119 | +73.7 | +0.619 ±0.462 | screen ✓ |
| crypto_donchian_trend@v1 | flip | 5Y | 107 | -20.4 | -0.191 ±0.253 |  |
| crypto_donchian_trend@v1 | flip | 10Y | 196 | -89.6 | -0.457 ±0.183 |  |
| crypto_donchian_trend@v1 | anytime | 5Y | 203 | +1.7 | +0.008 ±0.214 |  |
| crypto_donchian_trend@v1 | anytime | 10Y | 340 | -52.6 | -0.155 ±0.175 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v1 | 5Y | 128 (28 + 73 unpaired) | +0.248 | -0.340 | -0.040 | +0.130 | 0.005 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| xauusd_h4_donchian@v1 | 10Y | 234 (57 + 125 unpaired) | +0.137 | -0.303 | -0.087 | +0.035 | 0.002 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| xauusd_h4_breakout_ema@v1 | 5Y | 127 (41 + 102 unpaired) | +0.237 | -0.355 | -0.058 | +0.118 | 0.002 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| xauusd_h4_breakout_ema@v1 | 10Y | 238 (87 + 187 unpaired) | +0.128 | -0.336 | -0.103 | +0.014 | 0.002 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| w52wh_long@v1 | 5Y | 52 (68 + 90 unpaired) | +0.239 | -0.351 | -0.057 | +0.122 | 0.002 | too few to conclude; weak pairing: over 20% of trades unpaired (positions block later signals) |
| w52wh_long@v1 | 10Y | 120 (107 + 145 unpaired) | +0.158 | -0.298 | -0.068 | +0.041 | 0.001 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| supertrend_ema200_trend@v4 | 5Y | 755 | +0.139 | -0.072 | +0.034 | +0.111 | 0.015 | beats the placebo |
| supertrend_ema200_trend@v4 | 10Y | 1311 (1 + 0 unpaired) | +0.171 | -0.146 | +0.011 | +0.075 | 0.001 | beats the placebo |
| index_orb@v2 | 5Y | 858 (2 + 0 unpaired) | +0.157 | -0.099 | +0.025 | +0.123 | 0.012 | beats the placebo |
| index_orb@v2 | 10Y | 1672 (4 + 1 unpaired) | +0.156 | -0.175 | -0.008 | +0.057 | 0.001 | beats the placebo |
| golden_master@v1 | 5Y | 181 (47 + 10 unpaired) | +0.165 | -0.144 | +0.012 | +0.175 | 0.061 | no better than a random direction |
| golden_master@v1 | 10Y | 344 (85 + 19 unpaired) | +0.027 | -0.157 | -0.062 | +0.045 | 0.093 | no better than a random direction |
| crypto_donchian_trend@v1 | 5Y | 56 (13 + 51 unpaired) | +0.789 | -0.382 | +0.205 | +0.627 | 0.007 | too few to conclude; weak pairing: over 20% of trades unpaired (positions block later signals) |
| crypto_donchian_trend@v1 | 10Y | 90 (29 + 106 unpaired) | +0.567 | -0.467 | +0.050 | +0.371 | 0.004 | too few to conclude; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v1 (timing) | 5Y | 156 | 307 | +0.318 | +0.166 | +0.168 | +0.296 | 0.030 | beats any moment |
| xauusd_h4_donchian@v1 (timing) | 10Y | 291 | 564 | +0.140 | +0.080 | +0.083 | +0.174 | 0.144 | no better than any moment its filters allow |
| xauusd_h4_breakout_ema@v1 (timing) | 5Y | 168 | 317 | +0.272 | +0.137 | +0.133 | +0.255 | 0.028 | beats any moment |
| xauusd_h4_breakout_ema@v1 (timing) | 10Y | 325 | 584 | +0.100 | +0.074 | +0.072 | +0.153 | 0.289 | no better than any moment its filters allow |
| w52wh_long@v1 (timing) | 5Y | 120 | 302 | +0.120 | +0.043 | +0.054 | +0.153 | 0.132 | no better than any moment its filters allow |
| w52wh_long@v1 (timing) | 10Y | 227 | 599 | +0.083 | +0.002 | +0.003 | +0.076 | 0.035 | beats any moment |
| supertrend_ema200_trend@v4 (timing) | 5Y | 755 | 8900 | +0.139 | -0.011 | -0.011 | +0.034 | 0.001 | beats any moment |
| supertrend_ema200_trend@v4 (timing) | 10Y | 1312 | 16247 | +0.170 | -0.036 | -0.036 | -0.001 | 0.001 | beats any moment |
| index_orb@v2 (timing) | 5Y | 860 | 1469 | +0.154 | -0.006 | -0.006 | +0.084 | 0.001 | beats any moment |
| index_orb@v2 (timing) | 10Y | 1676 | 2864 | +0.155 | -0.077 | -0.078 | -0.017 | 0.001 | beats any moment |
| golden_master@v1 (timing) | 5Y | 228 | 3114 | +0.208 | -0.135 | -0.137 | +0.032 | 0.002 | beats any moment |
| golden_master@v1 (timing) | 10Y | 429 | 6350 | +0.061 | -0.193 | -0.195 | -0.075 | 0.001 | beats any moment |
| crypto_donchian_trend@v1 (timing) | 5Y | 69 | 203 | +0.741 | +0.008 | +0.003 | +0.298 | 0.001 | too few to conclude |
| crypto_donchian_trend@v1 (timing) | 10Y | 119 | 340 | +0.619 | -0.155 | -0.146 | +0.093 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v1 | base | XAUUSD | H4 | 5Y | 156 | +49.5 | +0.318 ±0.192 | 1.574 | 11.3 |  |
| xauusd_h4_donchian@v1 | base | XAUUSD | H4 | 10Y | 291 | +40.7 | +0.140 ±0.138 | 1.225 | 25.9 |  |
| xauusd_h4_donchian@v1 | flip | XAUUSD | H4 | 5Y | 201 | -65.5 | -0.326 ±0.145 | 0.577 | 69.5 |  |
| xauusd_h4_donchian@v1 | flip | XAUUSD | H4 | 10Y | 359 | -89.0 | -0.248 ±0.112 | 0.666 | 92.0 |  |
| xauusd_h4_donchian@v1 | anytime | XAUUSD | H4 | 5Y | 307 | +50.9 | +0.166 ±0.134 | 1.277 | 16.0 |  |
| xauusd_h4_donchian@v1 | anytime | XAUUSD | H4 | 10Y | 564 | +45.2 | +0.080 ±0.098 | 1.126 | 28.7 |  |
| xauusd_h4_breakout_ema@v1 | base | XAUUSD | H4 | 5Y | 168 | +45.7 | +0.272 ±0.178 | 1.508 | 7.8 |  |
| xauusd_h4_breakout_ema@v1 | base | XAUUSD | H4 | 10Y | 325 | +32.6 | +0.100 ±0.127 | 1.166 | 20.1 |  |
| xauusd_h4_breakout_ema@v1 | flip | XAUUSD | H4 | 5Y | 229 | -74.0 | -0.323 ±0.133 | 0.572 | 80.0 |  |
| xauusd_h4_breakout_ema@v1 | flip | XAUUSD | H4 | 10Y | 425 | -93.4 | -0.220 ±0.101 | 0.689 | 99.3 |  |
| xauusd_h4_breakout_ema@v1 | anytime | XAUUSD | H4 | 5Y | 317 | +43.4 | +0.137 ±0.128 | 1.233 | 16.4 |  |
| xauusd_h4_breakout_ema@v1 | anytime | XAUUSD | H4 | 10Y | 584 | +43.0 | +0.074 ±0.093 | 1.121 | 26.7 |  |
| w52wh_long@v1 | base | NAS100 | H4 | 5Y | 54 | +1.8 | +0.034 ±0.184 | 1.101 | 4.6 | n<100 |
| w52wh_long@v1 | base | NAS100 | H4 | 10Y | 102 | +1.0 | +0.010 ±0.124 | 1.031 | 5.2 |  |
| w52wh_long@v1 | base | XAUUSD | H4 | 5Y | 38 | +12.7 | +0.333 ±0.269 | 2.458 | 2.0 | n<100 |
| w52wh_long@v1 | base | XAUUSD | H4 | 10Y | 63 | +15.7 | +0.250 ±0.220 | 1.908 | 3.7 | n<100 |
| w52wh_long@v1 | base | EURUSD | H4 | 5Y | 28 | -0.1 | -0.003 ±0.239 | 0.99 | 1.6 | n<100 |
| w52wh_long@v1 | base | EURUSD | H4 | 10Y | 62 | +2.2 | +0.036 ±0.156 | 1.128 | 3.3 | n<100 |
| w52wh_long@v1 | flip | NAS100 | H4 | 5Y | 53 | -9.5 | -0.180 ±0.181 | 0.558 | 11.6 | n<100 |
| w52wh_long@v1 | flip | NAS100 | H4 | 10Y | 107 | -22.0 | -0.205 ±0.128 | 0.532 | 23.6 |  |
| w52wh_long@v1 | flip | XAUUSD | H4 | 5Y | 54 | -18.4 | -0.340 ±0.189 | 0.396 | 22.4 | n<100 |
| w52wh_long@v1 | flip | XAUUSD | H4 | 10Y | 87 | -25.6 | -0.294 ±0.153 | 0.455 | 31.3 | n<100 |
| w52wh_long@v1 | flip | EURUSD | H4 | 5Y | 35 | +0.2 | +0.007 ±0.202 | 1.023 | 4.2 | n<100 |
| w52wh_long@v1 | flip | EURUSD | H4 | 10Y | 71 | -5.3 | -0.075 ±0.139 | 0.77 | 7.7 | n<100 |
| w52wh_long@v1 | anytime | NAS100 | H4 | 5Y | 103 | +4.8 | +0.047 ±0.138 | 1.138 | 6.7 |  |
| w52wh_long@v1 | anytime | NAS100 | H4 | 10Y | 205 | +2.3 | +0.011 ±0.095 | 1.032 | 7.9 |  |
| w52wh_long@v1 | anytime | XAUUSD | H4 | 5Y | 98 | +16.5 | +0.168 ±0.157 | 1.566 | 6.4 | n<100 |
| w52wh_long@v1 | anytime | XAUUSD | H4 | 10Y | 197 | +9.4 | +0.048 ±0.104 | 1.147 | 13.0 |  |
| w52wh_long@v1 | anytime | EURUSD | H4 | 5Y | 101 | -8.3 | -0.083 ±0.127 | 0.777 | 14.4 |  |
| w52wh_long@v1 | anytime | EURUSD | H4 | 10Y | 197 | -10.6 | -0.054 ±0.097 | 0.845 | 17.8 |  |
| supertrend_ema200_trend@v4 | base | BTCUSD | H1 | 5Y | 282 | +45.7 | +0.162 ±0.217 | 1.297 | 19.2 |  |
| supertrend_ema200_trend@v4 | base | BTCUSD | H1 | 10Y | 429 | +96.2 | +0.224 ±0.199 | 1.388 | 20.8 | ! |
| supertrend_ema200_trend@v4 | base | BTCUSD | H4 | 5Y | 118 | -0.7 | -0.006 ±0.223 | 0.989 | 17.3 |  |
| supertrend_ema200_trend@v4 | base | BTCUSD | H4 | 10Y | 182 | +34.7 | +0.191 ±0.261 | 1.339 | 17.3 | ! |
| supertrend_ema200_trend@v4 | base | XAUUSD | H1 | 5Y | 251 | +41.5 | +0.166 ±0.164 | 1.347 | 22.1 |  |
| supertrend_ema200_trend@v4 | base | XAUUSD | H1 | 10Y | 485 | +73.1 | +0.151 ±0.132 | 1.303 | 23.3 |  |
| supertrend_ema200_trend@v4 | base | XAUUSD | H4 | 5Y | 104 | +18.6 | +0.179 ±0.262 | 1.375 | 10.4 |  |
| supertrend_ema200_trend@v4 | base | XAUUSD | H4 | 10Y | 216 | +19.3 | +0.089 ±0.174 | 1.181 | 16.7 |  |
| supertrend_ema200_trend@v4 | flip | BTCUSD | H1 | 5Y | 282 | +5.0 | +0.018 ±0.096 | 1.039 | 13.4 |  |
| supertrend_ema200_trend@v4 | flip | BTCUSD | H1 | 10Y | 428 | -64.5 | -0.151 ±0.082 | 0.729 | 74.5 | ! |
| supertrend_ema200_trend@v4 | flip | BTCUSD | H4 | 5Y | 118 | -18.3 | -0.155 ±0.147 | 0.718 | 22.8 |  |
| supertrend_ema200_trend@v4 | flip | BTCUSD | H4 | 10Y | 182 | -52.8 | -0.290 ±0.122 | 0.536 | 56.0 | ! |
| supertrend_ema200_trend@v4 | flip | XAUUSD | H1 | 5Y | 251 | -26.6 | -0.106 ±0.105 | 0.8 | 29.3 |  |
| supertrend_ema200_trend@v4 | flip | XAUUSD | H1 | 10Y | 485 | -49.4 | -0.102 ±0.075 | 0.808 | 58.7 |  |
| supertrend_ema200_trend@v4 | flip | XAUUSD | H4 | 5Y | 104 | -14.6 | -0.141 ±0.162 | 0.744 | 21.5 |  |
| supertrend_ema200_trend@v4 | flip | XAUUSD | H4 | 10Y | 216 | -25.5 | -0.118 ±0.111 | 0.778 | 28.5 |  |
| supertrend_ema200_trend@v4 | anytime_long | BTCUSD | H1 | 5Y | 1379 | +0.9 | +0.001 ±0.049 | 1.003 | 45.6 |  |
| supertrend_ema200_trend@v4 | anytime_long | BTCUSD | H1 | 10Y | 2291 | -92.4 | -0.040 ±0.038 | 0.835 | 132.9 | ! |
| supertrend_ema200_trend@v4 | anytime_long | BTCUSD | H4 | 5Y | 1020 | -1.0 | -0.001 ±0.041 | 0.993 | 18.3 |  |
| supertrend_ema200_trend@v4 | anytime_long | BTCUSD | H4 | 10Y | 1710 | -51.1 | -0.030 ±0.031 | 0.811 | 72.3 | ! |
| supertrend_ema200_trend@v4 | anytime_long | XAUUSD | H1 | 5Y | 1206 | +48.9 | +0.041 ±0.041 | 1.229 | 22.1 |  |
| supertrend_ema200_trend@v4 | anytime_long | XAUUSD | H1 | 10Y | 2392 | +35.7 | +0.015 ±0.029 | 1.08 | 56.7 |  |
| supertrend_ema200_trend@v4 | anytime_long | XAUUSD | H4 | 5Y | 782 | +28.8 | +0.037 ±0.039 | 1.312 | 14.2 |  |
| supertrend_ema200_trend@v4 | anytime_long | XAUUSD | H4 | 10Y | 1592 | +8.1 | +0.005 ±0.026 | 1.041 | 34.3 |  |
| supertrend_ema200_trend@v4 | anytime_short | BTCUSD | H1 | 5Y | 1384 | -52.0 | -0.038 ±0.032 | 0.817 | 77.9 |  |
| supertrend_ema200_trend@v4 | anytime_short | BTCUSD | H1 | 10Y | 2353 | -209.7 | -0.089 ±0.029 | 0.632 | 218.3 | ! |
| supertrend_ema200_trend@v4 | anytime_short | BTCUSD | H4 | 5Y | 1005 | -28.7 | -0.029 ±0.024 | 0.777 | 43.4 |  |
| supertrend_ema200_trend@v4 | anytime_short | BTCUSD | H4 | 10Y | 1697 | -112.2 | -0.066 ±0.022 | 0.587 | 117.9 | ! |
| supertrend_ema200_trend@v4 | anytime_short | XAUUSD | H1 | 5Y | 1264 | -54.3 | -0.043 ±0.030 | 0.772 | 67.9 |  |
| supertrend_ema200_trend@v4 | anytime_short | XAUUSD | H1 | 10Y | 2504 | -100.9 | -0.040 ±0.020 | 0.78 | 109.8 |  |
| supertrend_ema200_trend@v4 | anytime_short | XAUUSD | H4 | 5Y | 860 | -39.4 | -0.046 ±0.024 | 0.674 | 41.7 |  |
| supertrend_ema200_trend@v4 | anytime_short | XAUUSD | H4 | 10Y | 1708 | -67.9 | -0.040 ±0.017 | 0.708 | 72.5 |  |
| index_orb@v2 | base | NAS100 | M5 | 5Y | 860 | +132.2 | +0.154 ±0.123 | 1.214 | 26.1 |  |
| index_orb@v2 | base | NAS100 | M5 | 10Y | 1676 | +259.9 | +0.155 ±0.091 | 1.213 | 47.2 |  |
| index_orb@v2 | flip | NAS100 | M5 | 5Y | 858 | -85.0 | -0.099 ±0.112 | 0.872 | 129.3 |  |
| index_orb@v2 | flip | NAS100 | M5 | 10Y | 1673 | -293.7 | -0.176 ±0.078 | 0.779 | 301.8 |  |
| index_orb@v2 | anytime_long | NAS100 | M5 | 5Y | 736 | +38.7 | +0.053 ±0.145 | 1.066 | 43.6 |  |
| index_orb@v2 | anytime_long | NAS100 | M5 | 10Y | 1466 | -60.7 | -0.041 ±0.096 | 0.949 | 104.6 |  |
| index_orb@v2 | anytime_short | NAS100 | M5 | 5Y | 733 | -47.6 | -0.065 ±0.151 | 0.922 | 97.1 |  |
| index_orb@v2 | anytime_short | NAS100 | M5 | 10Y | 1398 | -159.7 | -0.114 ±0.109 | 0.868 | 192.6 |  |
| golden_master@v1 | base | XAUUSD | H1 | 5Y | 228 | +47.4 | +0.208 ±0.182 | 1.332 | 11.7 |  |
| golden_master@v1 | base | XAUUSD | H1 | 10Y | 429 | +26.3 | +0.061 ±0.128 | 1.091 | 47.3 |  |
| golden_master@v1 | flip | XAUUSD | H1 | 5Y | 191 | -26.1 | -0.137 ±0.183 | 0.813 | 39.4 |  |
| golden_master@v1 | flip | XAUUSD | H1 | 10Y | 363 | -57.7 | -0.159 ±0.131 | 0.784 | 71.6 |  |
| golden_master@v1 | anytime | XAUUSD | H1 | 5Y | 3114 | -421.1 | -0.135 ±0.047 | 0.827 | 467.8 |  |
| golden_master@v1 | anytime | XAUUSD | H1 | 10Y | 6350 | -1223.4 | -0.193 ±0.032 | 0.76 | 1280.4 |  |
| crypto_donchian_trend@v1 | base | BTCUSD | H4 | 5Y | 37 | +20.1 | +0.544 ±0.824 | 1.785 | 5.8 | n<100 |
| crypto_donchian_trend@v1 | base | BTCUSD | H4 | 10Y | 64 | +43.8 | +0.684 ±0.664 | 1.908 | 11.0 | n<100 ! |
| crypto_donchian_trend@v1 | base | ETHUSD | H4 | 5Y | 32 | +31.0 | +0.968 ±0.855 | 2.658 | 5.3 | n<100 |
| crypto_donchian_trend@v1 | base | ETHUSD | H4 | 10Y | 55 | +29.9 | +0.544 ±0.640 | 1.677 | 19.4 | n<100 ! |
| crypto_donchian_trend@v1 | flip | BTCUSD | H4 | 5Y | 53 | -10.6 | -0.200 ±0.361 | 0.724 | 22.3 | n<100 |
| crypto_donchian_trend@v1 | flip | BTCUSD | H4 | 10Y | 99 | -50.6 | -0.511 ±0.241 | 0.421 | 61.9 | n<100 ! |
| crypto_donchian_trend@v1 | flip | ETHUSD | H4 | 5Y | 54 | -9.8 | -0.181 ±0.357 | 0.745 | 21.8 | n<100 |
| crypto_donchian_trend@v1 | flip | ETHUSD | H4 | 10Y | 97 | -39.0 | -0.402 ±0.278 | 0.538 | 54.9 | n<100 ! |
| crypto_donchian_trend@v1 | anytime | BTCUSD | H4 | 5Y | 103 | -1.4 | -0.013 ±0.283 | 0.98 | 18.3 |  |
| crypto_donchian_trend@v1 | anytime | BTCUSD | H4 | 10Y | 172 | -13.7 | -0.080 ±0.248 | 0.9 | 40.4 | ! |
| crypto_donchian_trend@v1 | anytime | ETHUSD | H4 | 5Y | 100 | +3.1 | +0.031 ±0.323 | 1.045 | 12.8 |  |
| crypto_donchian_trend@v1 | anytime | ETHUSD | H4 | 10Y | 168 | -38.9 | -0.232 ±0.247 | 0.727 | 62.0 | ! |

Data warnings:
- supertrend_ema200_trend@v4|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|anytime_long|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|anytime_long|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|anytime_short|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|anytime_short|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v1|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v1|flip|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v1|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v1|anytime|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
