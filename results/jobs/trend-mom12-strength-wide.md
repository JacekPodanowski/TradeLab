# JOB trend-mom12-strength-wide | filter | xauusd_h4_donchian@v6, xauusd_h4_breakout_ema@v2, golden_master@v10, ger40_h1_dual_ma_long_trend@v7, keltner_d1_trend@v3, nas100_macd_session@v2, crypto_donchian_trend@v2 | 2026-10-17 13:32 UTC | 150 runs in 1367s
Q: Do the library's other trend rules earn more when the year's move is large?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v6 | base | 5Y | 131 | +52.2 | +0.398 ±0.210 | +3.07 | screen ✓ |
| xauusd_h4_donchian@v6 | base | 10Y | 215 | +41.8 | +0.194 ±0.162 | +2.00 | screen ✓ |
| xauusd_h4_donchian@v6 | +mom12_strong | 5Y | 100 | +52.6 | +0.526 ±0.242 | +3.40 | screen ✓ |
| xauusd_h4_donchian@v6 | +mom12_strong | 10Y | 160 | +49.9 | +0.312 ±0.190 | +2.69 | screen ✓ |
| xauusd_h4_donchian@v6 | -mom12_strong | 5Y | 32 | -1.5 | -0.046 ±0.397 | -0.20 | n<100 |
| xauusd_h4_donchian@v6 | -mom12_strong | 10Y | 60 | -5.1 | -0.084 ±0.290 | -0.49 | n<100 |
| xauusd_h4_donchian@v6 | +mom12_very | 5Y | 64 | +39.0 | +0.610 ±0.300 | +3.12 | n<100 screen ✓ |
| xauusd_h4_donchian@v6 | +mom12_very | 10Y | 93 | +30.7 | +0.330 ±0.249 | +2.16 | n<100 screen ✓ |
| xauusd_h4_donchian@v6 | -mom12_very | 5Y | 67 | +13.1 | +0.196 ±0.291 | +1.14 | n<100 screen ✓ |
| xauusd_h4_donchian@v6 | -mom12_very | 10Y | 126 | +9.9 | +0.079 ±0.209 | +0.63 |  |
| xauusd_h4_breakout_ema@v2 | base | 5Y | 142 | +46.6 | +0.328 ±0.195 | +2.73 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | base | 10Y | 241 | +40.9 | +0.170 ±0.147 | +1.91 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | +mom12_strong | 5Y | 111 | +46.2 | +0.417 ±0.224 | +2.94 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | +mom12_strong | 10Y | 178 | +47.5 | +0.267 ±0.173 | +2.51 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | -mom12_strong | 5Y | 31 | +2.9 | +0.093 ±0.391 | +0.40 | n<100 |
| xauusd_h4_breakout_ema@v2 | -mom12_strong | 10Y | 65 | -0.8 | -0.012 ±0.273 | -0.07 | n<100 |
| xauusd_h4_breakout_ema@v2 | +mom12_very | 5Y | 72 | +35.5 | +0.493 ±0.279 | +2.75 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v2 | +mom12_very | 10Y | 103 | +24.8 | +0.241 ±0.229 | +1.70 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | -mom12_very | 5Y | 71 | +10.0 | +0.141 ±0.268 | +0.89 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v2 | -mom12_very | 10Y | 142 | +13.1 | +0.092 ±0.189 | +0.82 |  |
| golden_master@v10 | base | 5Y | 183 | +66.2 | +0.362 ±0.231 | +2.50 | screen ✓ |
| golden_master@v10 | base | 10Y | 311 | +55.4 | +0.178 ±0.171 | +1.68 | screen ✓ |
| golden_master@v10 | +mom12_strong | 5Y | 143 | +53.1 | +0.371 ±0.260 | +2.28 | screen ✓ |
| golden_master@v10 | +mom12_strong | 10Y | 216 | +33.0 | +0.153 ±0.199 | +1.23 | screen ✓ |
| golden_master@v10 | -mom12_strong | 5Y | 42 | +10.9 | +0.261 ±0.492 | +0.87 | n<100 screen ✓ |
| golden_master@v10 | -mom12_strong | 10Y | 97 | +20.2 | +0.208 ±0.324 | +1.06 | n<100 screen ✓ |
| golden_master@v10 | +mom12_very | 5Y | 88 | +17.4 | +0.198 ±0.311 | +1.01 | n<100 screen ✓ |
| golden_master@v10 | +mom12_very | 10Y | 123 | +9.1 | +0.074 ±0.252 | +0.47 |  |
| golden_master@v10 | -mom12_very | 5Y | 95 | +48.9 | +0.514 ±0.339 | +2.42 | n<100 screen ✓ |
| golden_master@v10 | -mom12_very | 10Y | 188 | +46.4 | +0.247 ±0.230 | +1.74 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | base | 5Y | 300 | +85.2 | +0.284 ±0.142 | +3.35 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | base | 10Y | 642 | +92.1 | +0.144 ±0.085 | +2.84 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | +mom12_strong | 5Y | 265 | +65.8 | +0.248 ±0.149 | +2.81 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | +mom12_strong | 10Y | 492 | +73.9 | +0.150 ±0.097 | +2.61 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | -mom12_strong | 5Y | 35 | +19.3 | +0.552 ±0.465 | +1.98 | n<100 screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | -mom12_strong | 10Y | 150 | +18.3 | +0.122 ±0.180 | +1.15 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | +mom12_very | 5Y | 70 | +8.8 | +0.126 ±0.320 | +0.68 | n<100 |
| ger40_h1_dual_ma_long_trend@v7 | +mom12_very | 10Y | 145 | +33.5 | +0.231 ±0.193 | +2.01 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | -mom12_very | 5Y | 230 | +76.3 | +0.332 ±0.158 | +3.48 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | -mom12_very | 10Y | 497 | +58.6 | +0.118 ±0.094 | +2.10 | screen ✓ |
| keltner_d1_trend@v3 | base | 5Y | 152 | +46.3 | +0.305 ±0.244 | +2.03 | screen ✓ |
| keltner_d1_trend@v3 | base | 10Y | 288 | +40.1 | +0.139 ±0.155 | +1.46 | screen ✓ |
| keltner_d1_trend@v3 | +mom12_strong | 5Y | 125 | +38.4 | +0.307 ±0.258 | +1.94 | screen ✓ |
| keltner_d1_trend@v3 | +mom12_strong | 10Y | 233 | +36.6 | +0.157 ±0.169 | +1.50 | screen ✓ |
| keltner_d1_trend@v3 | -mom12_strong | 5Y | 41 | +19.7 | +0.480 ±0.500 | +1.57 | n<100 screen ✓ |
| keltner_d1_trend@v3 | -mom12_strong | 10Y | 80 | +13.5 | +0.169 | +0.95 | n<100 |
| keltner_d1_trend@v3 | +mom12_very | 5Y | 79 | +30.3 | +0.384 ±0.367 | +1.70 | n<100 screen ✓ |
| keltner_d1_trend@v3 | +mom12_very | 10Y | 151 | +27.9 | +0.185 ±0.226 | +1.32 | screen ✓ |
| keltner_d1_trend@v3 | -mom12_very | 5Y | 85 | +20.2 | +0.238 ±0.286 | +1.38 | n<100 screen ✓ |
| keltner_d1_trend@v3 | -mom12_very | 10Y | 162 | +7.4 | +0.045 ±0.187 | +0.40 |  |
| nas100_macd_session@v2 | base | 5Y | 360 | +33.6 | +0.093 ±0.087 | +1.76 | screen ✓ |
| nas100_macd_session@v2 | base | 10Y | 648 | +20.6 | +0.032 ±0.064 | +0.82 |  |
| nas100_macd_session@v2 | +mom12_strong | 5Y | 314 | +30.6 | +0.098 ±0.093 | +1.73 | screen ✓ |
| nas100_macd_session@v2 | +mom12_strong | 10Y | 541 | +36.2 | +0.067 ±0.070 | +1.59 | screen ✓ |
| nas100_macd_session@v2 | -mom12_strong | 5Y | 47 | +4.2 | +0.089 ±0.250 | +0.58 | n<100 |
| nas100_macd_session@v2 | -mom12_strong | 10Y | 108 | -14.4 | -0.133 ±0.158 | -1.35 |  |
| nas100_macd_session@v2 | +mom12_very | 5Y | 187 | +26.1 | +0.140 ±0.120 | +1.93 | screen ✓ |
| nas100_macd_session@v2 | +mom12_very | 10Y | 337 | +31.3 | +0.093 ±0.088 | +1.75 | screen ✓ |
| nas100_macd_session@v2 | -mom12_very | 5Y | 174 | +6.5 | +0.037 ±0.126 | +0.48 |  |
| nas100_macd_session@v2 | -mom12_very | 10Y | 312 | -11.8 | -0.038 ±0.093 | -0.67 |  |
| crypto_donchian_trend@v2 | base | 5Y | 75 | +40.4 | +0.539 ±0.482 | +1.79 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | base | 10Y | 126 | +67.8 | +0.538 ±0.388 | +2.20 | screen ✓ |
| crypto_donchian_trend@v2 | +mom12_strong | 5Y | 46 | +15.8 | +0.344 ±0.632 | +0.89 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | +mom12_strong | 10Y | 82 | +41.6 | +0.507 ±0.462 | +1.73 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | -mom12_strong | 5Y | 25 | +18.2 | +0.728 ±0.817 | +1.42 | n<100 |
| crypto_donchian_trend@v2 | -mom12_strong | 10Y | 42 | +9.5 | +0.227 ±0.601 | +0.62 | n<100 |
| crypto_donchian_trend@v2 | +mom12_very | 5Y | 38 | +20.1 | +0.530 ±0.756 | +1.14 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | +mom12_very | 10Y | 72 | +45.4 | +0.630 ±0.516 | +1.93 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | -mom12_very | 5Y | 33 | +12.5 | +0.380 ±0.643 | +0.96 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | -mom12_very | 10Y | 52 | +6.2 | +0.120 ±0.505 | +0.39 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v6 | base | XAUUSD | H4 | 5Y | 131 | +52.2 | +0.398 ±0.210 | 1.764 | 10.0 |  |
| xauusd_h4_donchian@v6 | base | XAUUSD | H4 | 10Y | 215 | +41.8 | +0.194 ±0.162 | 1.324 | 14.4 |  |
| xauusd_h4_donchian@v6 | +mom12_strong | XAUUSD | H4 | 5Y | 100 | +52.6 | +0.526 ±0.242 | 2.095 | 5.7 |  |
| xauusd_h4_donchian@v6 | +mom12_strong | XAUUSD | H4 | 10Y | 160 | +49.9 | +0.312 ±0.190 | 1.56 | 12.5 |  |
| xauusd_h4_donchian@v6 | -mom12_strong | XAUUSD | H4 | 5Y | 32 | -1.5 | -0.046 ±0.397 | 0.931 | 10.6 | n<100 |
| xauusd_h4_donchian@v6 | -mom12_strong | XAUUSD | H4 | 10Y | 60 | -5.1 | -0.084 ±0.290 | 0.879 | 10.6 | n<100 |
| xauusd_h4_donchian@v6 | +mom12_very | XAUUSD | H4 | 5Y | 64 | +39.0 | +0.610 ±0.300 | 2.38 | 5.4 | n<100 |
| xauusd_h4_donchian@v6 | +mom12_very | XAUUSD | H4 | 10Y | 93 | +30.7 | +0.330 ±0.249 | 1.606 | 11.0 | n<100 |
| xauusd_h4_donchian@v6 | -mom12_very | XAUUSD | H4 | 5Y | 67 | +13.1 | +0.196 ±0.291 | 1.329 | 10.0 | n<100 |
| xauusd_h4_donchian@v6 | -mom12_very | XAUUSD | H4 | 10Y | 126 | +9.9 | +0.079 ±0.209 | 1.122 | 10.0 |  |
| xauusd_h4_breakout_ema@v2 | base | XAUUSD | H4 | 5Y | 142 | +46.6 | +0.328 ±0.195 | 1.636 | 9.2 |  |
| xauusd_h4_breakout_ema@v2 | base | XAUUSD | H4 | 10Y | 241 | +40.9 | +0.170 ±0.147 | 1.296 | 11.5 |  |
| xauusd_h4_breakout_ema@v2 | +mom12_strong | XAUUSD | H4 | 5Y | 111 | +46.2 | +0.417 ±0.224 | 1.846 | 6.3 |  |
| xauusd_h4_breakout_ema@v2 | +mom12_strong | XAUUSD | H4 | 10Y | 178 | +47.5 | +0.267 ±0.173 | 1.496 | 13.6 |  |
| xauusd_h4_breakout_ema@v2 | -mom12_strong | XAUUSD | H4 | 5Y | 31 | +2.9 | +0.093 ±0.391 | 1.165 | 9.5 | n<100 |
| xauusd_h4_breakout_ema@v2 | -mom12_strong | XAUUSD | H4 | 10Y | 65 | -0.8 | -0.012 ±0.273 | 0.981 | 11.7 | n<100 |
| xauusd_h4_breakout_ema@v2 | +mom12_very | XAUUSD | H4 | 5Y | 72 | +35.5 | +0.493 ±0.279 | 2.066 | 6.3 | n<100 |
| xauusd_h4_breakout_ema@v2 | +mom12_very | XAUUSD | H4 | 10Y | 103 | +24.8 | +0.241 ±0.229 | 1.443 | 12.3 |  |
| xauusd_h4_breakout_ema@v2 | -mom12_very | XAUUSD | H4 | 5Y | 71 | +10.0 | +0.141 ±0.268 | 1.245 | 9.2 | n<100 |
| xauusd_h4_breakout_ema@v2 | -mom12_very | XAUUSD | H4 | 10Y | 142 | +13.1 | +0.092 ±0.189 | 1.154 | 11.5 |  |
| golden_master@v10 | base | XAUUSD | H1 | 5Y | 183 | +66.2 | +0.362 ±0.231 | 1.632 | 8.2 |  |
| golden_master@v10 | base | XAUUSD | H1 | 10Y | 311 | +55.4 | +0.178 ±0.171 | 1.283 | 36.0 |  |
| golden_master@v10 | +mom12_strong | XAUUSD | H1 | 5Y | 143 | +53.1 | +0.371 ±0.260 | 1.663 | 7.7 |  |
| golden_master@v10 | +mom12_strong | XAUUSD | H1 | 10Y | 216 | +33.0 | +0.153 ±0.199 | 1.252 | 24.7 |  |
| golden_master@v10 | -mom12_strong | XAUUSD | H1 | 5Y | 42 | +10.9 | +0.261 ±0.492 | 1.408 | 7.6 | n<100 |
| golden_master@v10 | -mom12_strong | XAUUSD | H1 | 10Y | 97 | +20.2 | +0.208 ±0.324 | 1.304 | 17.3 | n<100 |
| golden_master@v10 | +mom12_very | XAUUSD | H1 | 5Y | 88 | +17.4 | +0.198 ±0.311 | 1.34 | 7.7 | n<100 |
| golden_master@v10 | +mom12_very | XAUUSD | H1 | 10Y | 123 | +9.1 | +0.074 ±0.252 | 1.122 | 13.0 |  |
| golden_master@v10 | -mom12_very | XAUUSD | H1 | 5Y | 95 | +48.9 | +0.514 ±0.339 | 1.912 | 8.2 | n<100 |
| golden_master@v10 | -mom12_very | XAUUSD | H1 | 10Y | 188 | +46.4 | +0.247 ±0.230 | 1.382 | 27.7 |  |
| ger40_h1_dual_ma_long_trend@v7 | base | GER40 | H1 | 5Y | 300 | +85.2 | +0.284 ±0.142 | 1.622 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v7 | base | GER40 | H1 | 10Y | 642 | +92.1 | +0.144 ±0.085 | 1.325 | 14.6 |  |
| ger40_h1_dual_ma_long_trend@v7 | +mom12_strong | GER40 | H1 | 5Y | 265 | +65.8 | +0.248 ±0.149 | 1.535 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v7 | +mom12_strong | GER40 | H1 | 10Y | 492 | +73.9 | +0.150 ±0.097 | 1.345 | 10.7 |  |
| ger40_h1_dual_ma_long_trend@v7 | -mom12_strong | GER40 | H1 | 5Y | 35 | +19.3 | +0.552 ±0.465 | 2.378 | 5.6 | n<100 |
| ger40_h1_dual_ma_long_trend@v7 | -mom12_strong | GER40 | H1 | 10Y | 150 | +18.3 | +0.122 ±0.180 | 1.262 | 14.1 |  |
| ger40_h1_dual_ma_long_trend@v7 | +mom12_very | GER40 | H1 | 5Y | 70 | +8.8 | +0.126 ±0.320 | 1.216 | 9.1 | n<100 |
| ger40_h1_dual_ma_long_trend@v7 | +mom12_very | GER40 | H1 | 10Y | 145 | +33.5 | +0.231 ±0.193 | 1.52 | 9.1 |  |
| ger40_h1_dual_ma_long_trend@v7 | -mom12_very | GER40 | H1 | 5Y | 230 | +76.3 | +0.332 ±0.158 | 1.794 | 8.2 |  |
| ger40_h1_dual_ma_long_trend@v7 | -mom12_very | GER40 | H1 | 10Y | 497 | +58.6 | +0.118 ±0.094 | 1.267 | 26.6 |  |
| keltner_d1_trend@v3 | base | BTCUSD | H4 | 5Y | 16 | +12.6 | +0.785 ±1.008 | 3.139 | 2.0 | n<100 |
| keltner_d1_trend@v3 | base | BTCUSD | H4 | 10Y | 33 | +19.6 | +0.593 ±0.604 | 2.553 | 4.2 | n<100 ! |
| keltner_d1_trend@v3 | base | XAUUSD | H4 | 5Y | 26 | +7.0 | +0.269 ±0.564 | 1.593 | 3.6 | n<100 |
| keltner_d1_trend@v3 | base | XAUUSD | H4 | 10Y | 38 | +10.5 | +0.277 ±0.437 | 1.623 | 3.6 | n<100 |
| keltner_d1_trend@v3 | base | NAS100 | H4 | 5Y | 20 | +2.5 | +0.123 ±0.392 | 1.38 | 1.9 | n<100 |
| keltner_d1_trend@v3 | base | NAS100 | H4 | 10Y | 43 | -4.6 | -0.107 ±0.222 | 0.728 | 8.2 | n<100 |
| keltner_d1_trend@v3 | base | GER40 | H4 | 5Y | 16 | +1.1 | +0.068 ±0.534 | 1.156 | 3.3 | n<100 |
| keltner_d1_trend@v3 | base | GER40 | H4 | 10Y | 34 | -4.5 | -0.132 ±0.293 | 0.721 | 8.9 | n<100 |
| keltner_d1_trend@v3 | base | US500 | H4 | 5Y | 14 | +3.4 | +0.242 ±0.520 | 1.799 | 2.2 | n<100 |
| keltner_d1_trend@v3 | base | US500 | H4 | 10Y | 41 | -4.4 | -0.108 ±0.324 | 0.769 | 11.4 | n<100 |
| keltner_d1_trend@v3 | base | XAGUSD | H4 | 5Y | 16 | +11.6 | +0.727 ±1.065 | 3.065 | 2.5 | n<100 |
| keltner_d1_trend@v3 | base | XAGUSD | H4 | 10Y | 31 | +11.6 | +0.376 ±0.642 | 1.848 | 5.9 | n<100 |
| keltner_d1_trend@v3 | base | ETHUSD | H4 | 5Y | 17 | +1.4 | +0.084 ±0.619 | 1.177 | 2.8 | n<100 |
| keltner_d1_trend@v3 | base | ETHUSD | H4 | 10Y | 34 | +5.7 | +0.168 ±0.421 | 1.358 | 3.2 | n<100 ! |
| keltner_d1_trend@v3 | base | USDJPY | H4 | 5Y | 27 | +6.8 | +0.250 ±0.689 | 1.568 | 4.0 | n<100 |
| keltner_d1_trend@v3 | base | USDJPY | H4 | 10Y | 34 | +6.2 | +0.183 ±0.558 | 1.43 | 4.0 | n<100 |
| keltner_d1_trend@v3 | +mom12_strong | BTCUSD | H4 | 5Y | 16 | +12.6 | +0.785 ±1.008 | 3.139 | 2.0 | n<100 |
| keltner_d1_trend@v3 | +mom12_strong | BTCUSD | H4 | 10Y | 33 | +19.3 | +0.585 ±0.606 | 2.501 | 4.5 | n<100 ! |
| keltner_d1_trend@v3 | +mom12_strong | XAUUSD | H4 | 5Y | 22 | +5.2 | +0.234 ±0.638 | 1.496 | 3.6 | n<100 |
| keltner_d1_trend@v3 | +mom12_strong | XAUUSD | H4 | 10Y | 31 | +5.4 | +0.174 ±0.485 | 1.369 | 3.6 | n<100 |
| keltner_d1_trend@v3 | +mom12_strong | NAS100 | H4 | 5Y | 20 | +2.3 | +0.114 ±0.393 | 1.346 | 2.0 | n<100 |
| keltner_d1_trend@v3 | +mom12_strong | NAS100 | H4 | 10Y | 42 | -4.9 | -0.117 ±0.227 | 0.711 | 8.3 | n<100 |
| keltner_d1_trend@v3 | +mom12_strong | GER40 | H4 | 5Y | 15 | -1.2 | -0.082 ±0.525 | 0.831 | 3.6 | n<100 |
| keltner_d1_trend@v3 | +mom12_strong | GER40 | H4 | 10Y | 26 | -3.4 | -0.129 ±0.349 | 0.734 | 5.8 | n<100 |
| keltner_d1_trend@v3 | +mom12_strong | US500 | H4 | 5Y | 14 | +2.6 | +0.187 ±0.497 | 1.619 | 2.4 | n<100 |
| keltner_d1_trend@v3 | +mom12_strong | US500 | H4 | 10Y | 36 | -2.2 | -0.060 ±0.358 | 0.865 | 8.4 | n<100 |
| keltner_d1_trend@v3 | +mom12_strong | XAGUSD | H4 | 5Y | 13 | +12.6 | +0.966 ±1.292 | 3.752 | 2.5 | n<100 |
| keltner_d1_trend@v3 | +mom12_strong | XAGUSD | H4 | 10Y | 23 | +13.3 | +0.580 ±0.811 | 2.518 | 3.4 | n<100 |
| keltner_d1_trend@v3 | +mom12_strong | ETHUSD | H4 | 5Y | 14 | +0.8 | +0.055 ±0.719 | 1.103 | 2.8 | n<100 |
| keltner_d1_trend@v3 | +mom12_strong | ETHUSD | H4 | 10Y | 30 | +5.5 | +0.185 ±0.462 | 1.382 | 3.2 | n<100 ! |
| keltner_d1_trend@v3 | +mom12_strong | USDJPY | H4 | 5Y | 11 | +3.7 | +0.332 ±0.648 | 2.018 | 1.9 | n<100 |
| keltner_d1_trend@v3 | +mom12_strong | USDJPY | H4 | 10Y | 12 | +3.5 | +0.288 ±0.596 | 1.911 | 2.1 | n<100 |
| keltner_d1_trend@v3 | -mom12_strong | BTCUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v3 | -mom12_strong | BTCUSD | H4 | 10Y | 1 | -0.5 | -0.511 | 0.0 | 0.5 | n<100 ! |
| keltner_d1_trend@v3 | -mom12_strong | XAUUSD | H4 | 5Y | 7 | +4.4 | +0.628 ±0.919 | 3.107 | 1.1 | n<100 |
| keltner_d1_trend@v3 | -mom12_strong | XAUUSD | H4 | 10Y | 12 | +6.8 | +0.569 ±0.718 | 2.768 | 1.6 | n<100 |
| keltner_d1_trend@v3 | -mom12_strong | NAS100 | H4 | 5Y | 4 | +2.5 | +0.636 ±1.309 | 4.065 | 0.8 | n<100 |
| keltner_d1_trend@v3 | -mom12_strong | NAS100 | H4 | 10Y | 6 | +3.4 | +0.561 ±0.845 | 5.06 | 0.8 | n<100 |
| keltner_d1_trend@v3 | -mom12_strong | GER40 | H4 | 5Y | 2 | +1.6 | +0.802 ±2.034 | 4.689 | 0.4 | n<100 |
| keltner_d1_trend@v3 | -mom12_strong | GER40 | H4 | 10Y | 10 | -1.4 | -0.138 ±0.462 | 0.664 | 3.4 | n<100 |
| keltner_d1_trend@v3 | -mom12_strong | US500 | H4 | 5Y | 2 | +2.2 | +1.113 ±1.432 | - | 0.0 | n<100 |
| keltner_d1_trend@v3 | -mom12_strong | US500 | H4 | 10Y | 8 | -1.7 | -0.211 ±0.579 | 0.569 | 3.9 | n<100 |
| keltner_d1_trend@v3 | -mom12_strong | XAGUSD | H4 | 5Y | 4 | +1.6 | +0.402 ±1.199 | 2.5 | 1.1 | n<100 |
| keltner_d1_trend@v3 | -mom12_strong | XAGUSD | H4 | 10Y | 11 | +1.4 | +0.124 ±0.741 | 1.268 | 2.5 | n<100 |
| keltner_d1_trend@v3 | -mom12_strong | ETHUSD | H4 | 5Y | 5 | +1.4 | +0.272 ±0.885 | 2.103 | 0.6 | n<100 |
| keltner_d1_trend@v3 | -mom12_strong | ETHUSD | H4 | 10Y | 8 | +0.2 | +0.023 ±0.652 | 1.057 | 1.8 | n<100 ! |
| keltner_d1_trend@v3 | -mom12_strong | USDJPY | H4 | 5Y | 17 | +5.9 | +0.349 ±1.058 | 1.713 | 4.3 | n<100 |
| keltner_d1_trend@v3 | -mom12_strong | USDJPY | H4 | 10Y | 24 | +5.4 | +0.223 ±0.762 | 1.492 | 4.3 | n<100 |
| keltner_d1_trend@v3 | +mom12_very | BTCUSD | H4 | 5Y | 15 | +12.9 | +0.862 ±1.070 | 3.347 | 2.0 | n<100 |
| keltner_d1_trend@v3 | +mom12_very | BTCUSD | H4 | 10Y | 31 | +20.4 | +0.659 ±0.639 | 2.743 | 3.7 | n<100 ! |
| keltner_d1_trend@v3 | +mom12_very | XAUUSD | H4 | 5Y | 13 | +5.3 | +0.404 ±0.951 | 1.932 | 2.0 | n<100 |
| keltner_d1_trend@v3 | +mom12_very | XAUUSD | H4 | 10Y | 18 | +4.5 | +0.250 ±0.730 | 1.527 | 2.9 | n<100 |
| keltner_d1_trend@v3 | +mom12_very | NAS100 | H4 | 5Y | 16 | +0.2 | +0.013 ±0.366 | 1.036 | 3.1 | n<100 |
| keltner_d1_trend@v3 | +mom12_very | NAS100 | H4 | 10Y | 36 | -9.1 | -0.254 ±0.215 | 0.466 | 10.5 | n<100 |
| keltner_d1_trend@v3 | +mom12_very | GER40 | H4 | 5Y | 5 | +2.1 | +0.411 ±1.333 | 2.001 | 1.3 | n<100 |
| keltner_d1_trend@v3 | +mom12_very | GER40 | H4 | 10Y | 11 | +1.2 | +0.110 ±0.640 | 1.292 | 1.9 | n<100 |
| keltner_d1_trend@v3 | +mom12_very | US500 | H4 | 5Y | 5 | -1.1 | -0.212 ±0.495 | 0.449 | 1.7 | n<100 |
| keltner_d1_trend@v3 | +mom12_very | US500 | H4 | 10Y | 11 | -2.5 | -0.225 ±0.309 | 0.414 | 2.5 | n<100 |
| keltner_d1_trend@v3 | +mom12_very | XAGUSD | H4 | 5Y | 11 | +8.1 | +0.733 ±1.525 | 2.548 | 4.4 | n<100 |
| keltner_d1_trend@v3 | +mom12_very | XAGUSD | H4 | 10Y | 15 | +5.9 | +0.391 ±1.133 | 1.793 | 6.6 | n<100 |
| keltner_d1_trend@v3 | +mom12_very | ETHUSD | H4 | 5Y | 12 | +2.6 | +0.217 ±0.844 | 1.423 | 3.2 | n<100 |
| keltner_d1_trend@v3 | +mom12_very | ETHUSD | H4 | 10Y | 27 | +7.2 | +0.268 ±0.510 | 1.563 | 3.2 | n<100 ! |
| keltner_d1_trend@v3 | +mom12_very | USDJPY | H4 | 5Y | 2 | +0.3 | +0.149 ±0.439 | 3.532 | 0.1 | n<100 |
| keltner_d1_trend@v3 | +mom12_very | USDJPY | H4 | 10Y | 2 | +0.3 | +0.149 ±0.439 | 3.532 | 0.1 | n<100 |
| keltner_d1_trend@v3 | -mom12_very | BTCUSD | H4 | 5Y | 2 | -1.3 | -0.649 ±0.303 | 0.0 | 1.3 | n<100 |
| keltner_d1_trend@v3 | -mom12_very | BTCUSD | H4 | 10Y | 4 | -2.8 | -0.712 ±0.224 | 0.0 | 2.8 | n<100 ! |
| keltner_d1_trend@v3 | -mom12_very | XAUUSD | H4 | 5Y | 13 | +1.7 | +0.134 ±0.643 | 1.282 | 2.8 | n<100 |
| keltner_d1_trend@v3 | -mom12_very | XAUUSD | H4 | 10Y | 22 | +4.7 | +0.213 ±0.489 | 1.484 | 2.8 | n<100 |
| keltner_d1_trend@v3 | -mom12_very | NAS100 | H4 | 5Y | 7 | +1.9 | +0.276 ±0.929 | 1.765 | 1.5 | n<100 |
| keltner_d1_trend@v3 | -mom12_very | NAS100 | H4 | 10Y | 14 | +1.2 | +0.083 ±0.487 | 1.251 | 1.8 | n<100 |
| keltner_d1_trend@v3 | -mom12_very | GER40 | H4 | 5Y | 13 | +2.8 | +0.215 ±0.632 | 1.563 | 3.3 | n<100 |
| keltner_d1_trend@v3 | -mom12_very | GER40 | H4 | 10Y | 28 | -2.6 | -0.092 ±0.337 | 0.797 | 10.3 | n<100 |
| keltner_d1_trend@v3 | -mom12_very | US500 | H4 | 5Y | 9 | +6.1 | +0.681 ±0.676 | 5.79 | 0.7 | n<100 |
| keltner_d1_trend@v3 | -mom12_very | US500 | H4 | 10Y | 32 | -2.5 | -0.078 ±0.409 | 0.846 | 12.2 | n<100 |
| keltner_d1_trend@v3 | -mom12_very | XAGUSD | H4 | 5Y | 7 | +2.1 | +0.305 ±0.760 | 2.145 | 1.1 | n<100 |
| keltner_d1_trend@v3 | -mom12_very | XAGUSD | H4 | 10Y | 18 | +4.3 | +0.241 ±0.625 | 1.559 | 3.1 | n<100 |
| keltner_d1_trend@v3 | -mom12_very | ETHUSD | H4 | 5Y | 8 | -0.1 | -0.010 ±0.595 | 0.97 | 2.1 | n<100 |
| keltner_d1_trend@v3 | -mom12_very | ETHUSD | H4 | 10Y | 11 | -1.3 | -0.115 ±0.492 | 0.73 | 3.2 | n<100 ! |
| keltner_d1_trend@v3 | -mom12_very | USDJPY | H4 | 5Y | 26 | +6.9 | +0.265 ±0.716 | 1.584 | 3.9 | n<100 |
| keltner_d1_trend@v3 | -mom12_very | USDJPY | H4 | 10Y | 33 | +6.3 | +0.192 ±0.575 | 1.442 | 3.9 | n<100 |
| nas100_macd_session@v2 | base | NAS100 | H1 | 5Y | 360 | +33.6 | +0.093 ±0.087 | 1.217 | 9.8 |  |
| nas100_macd_session@v2 | base | NAS100 | H1 | 10Y | 648 | +20.6 | +0.032 ±0.064 | 1.07 | 31.9 |  |
| nas100_macd_session@v2 | +mom12_strong | NAS100 | H1 | 5Y | 314 | +30.6 | +0.098 ±0.093 | 1.229 | 10.4 |  |
| nas100_macd_session@v2 | +mom12_strong | NAS100 | H1 | 10Y | 541 | +36.2 | +0.067 ±0.070 | 1.153 | 13.6 |  |
| nas100_macd_session@v2 | -mom12_strong | NAS100 | H1 | 5Y | 47 | +4.2 | +0.089 ±0.250 | 1.195 | 5.0 | n<100 |
| nas100_macd_session@v2 | -mom12_strong | NAS100 | H1 | 10Y | 108 | -14.4 | -0.133 ±0.158 | 0.756 | 22.6 |  |
| nas100_macd_session@v2 | +mom12_very | NAS100 | H1 | 5Y | 187 | +26.1 | +0.140 ±0.120 | 1.344 | 7.1 |  |
| nas100_macd_session@v2 | +mom12_very | NAS100 | H1 | 10Y | 337 | +31.3 | +0.093 ±0.088 | 1.222 | 13.6 |  |
| nas100_macd_session@v2 | -mom12_very | NAS100 | H1 | 5Y | 174 | +6.5 | +0.037 ±0.126 | 1.081 | 7.8 |  |
| nas100_macd_session@v2 | -mom12_very | NAS100 | H1 | 10Y | 312 | -11.8 | -0.038 ±0.093 | 0.924 | 27.0 |  |
| crypto_donchian_trend@v2 | base | BTCUSD | H4 | 5Y | 41 | +14.9 | +0.364 ±0.677 | 1.585 | 7.3 | n<100 |
| crypto_donchian_trend@v2 | base | BTCUSD | H4 | 10Y | 68 | +40.0 | +0.589 ±0.591 | 1.894 | 9.6 | n<100 ! |
| crypto_donchian_trend@v2 | base | ETHUSD | H4 | 5Y | 34 | +25.5 | +0.749 ±0.688 | 2.643 | 5.2 | n<100 |
| crypto_donchian_trend@v2 | base | ETHUSD | H4 | 10Y | 58 | +27.8 | +0.479 ±0.484 | 1.887 | 10.5 | n<100 ! |
| crypto_donchian_trend@v2 | +mom12_strong | BTCUSD | H4 | 5Y | 24 | +14.9 | +0.621 ±0.981 | 2.168 | 2.6 | n<100 |
| crypto_donchian_trend@v2 | +mom12_strong | BTCUSD | H4 | 10Y | 44 | +28.7 | +0.652 ±0.701 | 2.136 | 6.3 | n<100 ! |
| crypto_donchian_trend@v2 | +mom12_strong | ETHUSD | H4 | 5Y | 22 | +0.9 | +0.042 ±0.787 | 1.076 | 7.2 | n<100 |
| crypto_donchian_trend@v2 | +mom12_strong | ETHUSD | H4 | 10Y | 38 | +12.9 | +0.339 ±0.587 | 1.677 | 7.2 | n<100 ! |
| crypto_donchian_trend@v2 | -mom12_strong | BTCUSD | H4 | 5Y | 12 | -0.7 | -0.061 ±1.143 | 0.92 | 5.2 | n<100 |
| crypto_donchian_trend@v2 | -mom12_strong | BTCUSD | H4 | 10Y | 19 | -1.8 | -0.094 ±0.951 | 0.894 | 7.3 | n<100 ! |
| crypto_donchian_trend@v2 | -mom12_strong | ETHUSD | H4 | 5Y | 13 | +18.9 | +1.457 ±1.102 | 5.229 | 1.7 | n<100 |
| crypto_donchian_trend@v2 | -mom12_strong | ETHUSD | H4 | 10Y | 23 | +11.3 | +0.491 ±0.773 | 1.77 | 7.6 | n<100 ! |
| crypto_donchian_trend@v2 | +mom12_very | BTCUSD | H4 | 5Y | 22 | +16.5 | +0.749 ±1.060 | 2.477 | 2.6 | n<100 |
| crypto_donchian_trend@v2 | +mom12_very | BTCUSD | H4 | 10Y | 41 | +30.0 | +0.732 ±0.738 | 2.334 | 5.1 | n<100 ! |
| crypto_donchian_trend@v2 | +mom12_very | ETHUSD | H4 | 5Y | 16 | +3.6 | +0.228 ±1.076 | 1.401 | 3.5 | n<100 |
| crypto_donchian_trend@v2 | +mom12_very | ETHUSD | H4 | 10Y | 31 | +15.4 | +0.496 ±0.708 | 1.973 | 3.5 | n<100 ! |
| crypto_donchian_trend@v2 | -mom12_very | BTCUSD | H4 | 5Y | 15 | -3.3 | -0.222 ±0.918 | 0.717 | 5.4 | n<100 |
| crypto_donchian_trend@v2 | -mom12_very | BTCUSD | H4 | 10Y | 24 | -2.0 | -0.083 ±0.800 | 0.903 | 6.4 | n<100 ! |
| crypto_donchian_trend@v2 | -mom12_very | ETHUSD | H4 | 5Y | 18 | +15.9 | +0.881 ±0.873 | 3.099 | 2.5 | n<100 |
| crypto_donchian_trend@v2 | -mom12_very | ETHUSD | H4 | 10Y | 28 | +8.2 | +0.294 ±0.648 | 1.463 | 8.0 | n<100 ! |

Data warnings:
- keltner_d1_trend@v3|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v3|+mom12_strong|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|+mom12_strong|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v3|-mom12_strong|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|-mom12_strong|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v3|+mom12_very|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|+mom12_very|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v3|-mom12_very|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|-mom12_very|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|+mom12_strong|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|+mom12_strong|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|-mom12_strong|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|-mom12_strong|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|+mom12_very|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|+mom12_very|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|-mom12_very|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|-mom12_very|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
