# JOB trend-mom12-gate | filter | keltner_breakout@v6, index_orb@v2, crypto_donchian_trend@v2, keltner_d1_trend@v1 | 2026-10-16 13:29 UTC | 189 runs in 988s
Q: Do our trend rules' trades against the 12-month return earn less than the rest?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_breakout@v6 | base | 3Y | 1180 | +166.0 | +0.141 ±0.083 | +2.43 | screen ✓ |
| keltner_breakout@v6 | base | 5Y | 1860 | +176.7 | +0.095 ±0.062 | +2.11 | screen ✓ |
| keltner_breakout@v6 | base | 10Y | 3454 | +251.0 | +0.073 ±0.046 | +2.20 | screen ✓ |
| keltner_breakout@v6 | +d1_mom12_with | 3Y | 981 | +201.4 | +0.205 ±0.095 | +3.13 | screen ✓ |
| keltner_breakout@v6 | +d1_mom12_with | 5Y | 1212 | +181.7 | +0.150 ±0.082 | +2.68 | screen ✓ |
| keltner_breakout@v6 | +d1_mom12_with | 10Y | 2205 | +268.7 | +0.122 ±0.059 | +2.98 | screen ✓ |
| keltner_breakout@v6 | -d1_mom12_with | 3Y | 129 | -30.5 | -0.236 | -1.98 |  |
| keltner_breakout@v6 | -d1_mom12_with | 5Y | 474 | -3.6 | -0.008 ±0.107 | -0.09 |  |
| keltner_breakout@v6 | -d1_mom12_with | 10Y | 884 | -27.1 | -0.031 ±0.082 | -0.51 |  |
| index_orb@v2 | base | 3Y | 508 | +65.9 | +0.130 ±0.157 | +1.36 | screen ✓ |
| index_orb@v2 | base | 5Y | 860 | +132.2 | +0.154 ±0.123 | +2.06 | screen ✓ |
| index_orb@v2 | base | 10Y | 1676 | +259.9 | +0.155 ±0.091 | +2.81 | screen ✓ |
| index_orb@v2 | +d1_mom12_with | 3Y | 257 | +16.7 | +0.065 ±0.209 | +0.51 |  |
| index_orb@v2 | +d1_mom12_with | 5Y | 430 | +52.2 | +0.121 ±0.165 | +1.21 | screen ✓ |
| index_orb@v2 | +d1_mom12_with | 10Y | 788 | +80.9 | +0.103 ±0.122 | +1.38 | screen ✓ |
| index_orb@v2 | -d1_mom12_with | 3Y | 251 | +49.2 | +0.196 ±0.236 | +1.36 | screen ✓ |
| index_orb@v2 | -d1_mom12_with | 5Y | 430 | +80.0 | +0.186 ±0.183 | +1.67 | screen ✓ |
| index_orb@v2 | -d1_mom12_with | 10Y | 728 | +181.9 | +0.250 ±0.151 | +2.72 | screen ✓ |
| crypto_donchian_trend@v2 | base | 3Y | 50 | +26.7 | +0.534 ±0.624 | +1.39 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | base | 5Y | 75 | +40.4 | +0.539 ±0.482 | +1.79 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | base | 10Y | 126 | +67.8 | +0.538 ±0.388 | +2.20 | screen ✓ |
| crypto_donchian_trend@v2 | +d1_mom12_with | 3Y | 37 | +23.3 | +0.630 ±0.775 | +1.32 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | +d1_mom12_with | 5Y | 46 | +19.9 | +0.434 ±0.632 | +1.12 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | +d1_mom12_with | 10Y | 84 | +44.3 | +0.528 ±0.454 | +1.83 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | -d1_mom12_with | 3Y | 9 | +8.2 | +0.914 ±1.375 | +1.08 | n<100 |
| crypto_donchian_trend@v2 | -d1_mom12_with | 5Y | 23 | +17.5 | +0.763 ±0.883 | +1.37 | n<100 |
| crypto_donchian_trend@v2 | -d1_mom12_with | 10Y | 40 | +8.1 | +0.201 ±0.626 | +0.53 | n<100 |
| keltner_d1_trend@v1 | base | 3Y | 131 | +38.6 | +0.295 ±0.250 | +1.91 | screen ✓ |
| keltner_d1_trend@v1 | base | 5Y | 197 | +55.5 | +0.282 ±0.198 | +2.26 | screen ✓ |
| keltner_d1_trend@v1 | base | 10Y | 377 | +43.4 | +0.115 ±0.130 | +1.42 | screen ✓ |
| keltner_d1_trend@v1 | +d1_mom12_with | 3Y | 115 | +39.2 | +0.341 ±0.274 | +2.02 | screen ✓ |
| keltner_d1_trend@v1 | +d1_mom12_with | 5Y | 152 | +46.3 | +0.305 ±0.244 | +2.03 | screen ✓ |
| keltner_d1_trend@v1 | +d1_mom12_with | 10Y | 288 | +40.1 | +0.139 ±0.155 | +1.46 | screen ✓ |
| keltner_d1_trend@v1 | -d1_mom12_with | 3Y | 12 | +2.8 | +0.237 | +0.64 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | 5Y | 38 | +9.1 | +0.240 ±0.315 | +1.10 | n<100 screen ✓ |
| keltner_d1_trend@v1 | -d1_mom12_with | 10Y | 75 | +4.5 | +0.060 ±0.232 | +0.39 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v6 | base | BTCUSD | H1 | 3Y | 177 | +37.0 | +0.209 ±0.252 | 1.423 | 14.8 |  |
| keltner_breakout@v6 | base | BTCUSD | H1 | 5Y | 270 | +63.5 | +0.235 ±0.194 | 1.482 | 14.8 |  |
| keltner_breakout@v6 | base | BTCUSD | H1 | 10Y | 446 | +106.3 | +0.238 ±0.166 | 1.456 | 14.8 | ! |
| keltner_breakout@v6 | base | BTCUSD | H4 | 3Y | 53 | +31.0 | +0.586 ±0.528 | 2.06 | 4.9 | n<100 |
| keltner_breakout@v6 | base | BTCUSD | H4 | 5Y | 81 | +40.6 | +0.501 ±0.426 | 1.935 | 9.1 | n<100 |
| keltner_breakout@v6 | base | BTCUSD | H4 | 10Y | 158 | +62.0 | +0.392 ±0.293 | 1.708 | 9.1 | ! |
| keltner_breakout@v6 | base | XAUUSD | H1 | 3Y | 193 | +30.5 | +0.158 ±0.187 | 1.332 | 19.0 |  |
| keltner_breakout@v6 | base | XAUUSD | H1 | 5Y | 311 | +9.0 | +0.029 ±0.139 | 1.055 | 37.8 |  |
| keltner_breakout@v6 | base | XAUUSD | H1 | 10Y | 567 | +34.7 | +0.061 ±0.111 | 1.112 | 39.8 |  |
| keltner_breakout@v6 | base | XAUUSD | H4 | 3Y | 79 | +12.8 | +0.162 ±0.245 | 1.45 | 6.9 | n<100 |
| keltner_breakout@v6 | base | XAUUSD | H4 | 5Y | 111 | +8.0 | +0.072 ±0.198 | 1.174 | 12.7 |  |
| keltner_breakout@v6 | base | XAUUSD | H4 | 10Y | 196 | +16.9 | +0.086 ±0.162 | 1.193 | 14.0 |  |
| keltner_breakout@v6 | base | NAS100 | H1 | 3Y | 183 | +24.8 | +0.136 ±0.226 | 1.25 | 22.6 |  |
| keltner_breakout@v6 | base | NAS100 | H1 | 5Y | 299 | +64.7 | +0.216 ±0.165 | 1.431 | 22.6 |  |
| keltner_breakout@v6 | base | NAS100 | H1 | 10Y | 602 | +45.6 | +0.076 ±0.105 | 1.145 | 30.2 |  |
| keltner_breakout@v6 | base | NAS100 | H4 | 3Y | 64 | +5.6 | +0.087 ±0.254 | 1.193 | 9.8 | n<100 |
| keltner_breakout@v6 | base | NAS100 | H4 | 5Y | 104 | +4.7 | +0.046 ±0.181 | 1.108 | 9.8 |  |
| keltner_breakout@v6 | base | NAS100 | H4 | 10Y | 200 | -7.8 | -0.039 ±0.129 | 0.917 | 14.3 |  |
| keltner_breakout@v6 | base | XTIUSD | H1 | 3Y | 176 | -29.0 | -0.165 ±0.153 | 0.704 | 42.0 |  |
| keltner_breakout@v6 | base | XTIUSD | H1 | 5Y | 283 | -53.1 | -0.188 ±0.117 | 0.668 | 58.2 |  |
| keltner_breakout@v6 | base | XTIUSD | H1 | 10Y | 487 | -76.0 | -0.156 ±0.094 | 0.726 | 91.0 | ! |
| keltner_breakout@v6 | base | XTIUSD | H4 | 3Y | 42 | +7.9 | +0.188 ±0.486 | 1.387 | 6.5 | n<100 |
| keltner_breakout@v6 | base | XTIUSD | H4 | 5Y | 66 | -0.6 | -0.009 ±0.330 | 0.982 | 14.0 | n<100 |
| keltner_breakout@v6 | base | XTIUSD | H4 | 10Y | 135 | -4.9 | -0.037 ±0.193 | 0.927 | 22.6 | ! |
| keltner_breakout@v6 | base | GER40 | H1 | 3Y | 156 | +34.6 | +0.222 ±0.256 | 1.429 | 15.3 |  |
| keltner_breakout@v6 | base | GER40 | H1 | 5Y | 250 | +33.4 | +0.134 ±0.180 | 1.256 | 15.3 |  |
| keltner_breakout@v6 | base | GER40 | H1 | 10Y | 506 | +53.7 | +0.106 ±0.124 | 1.193 | 23.0 |  |
| keltner_breakout@v6 | base | GER40 | H4 | 3Y | 57 | +10.7 | +0.188 ±0.325 | 1.38 | 7.8 | n<100 |
| keltner_breakout@v6 | base | GER40 | H4 | 5Y | 85 | +6.5 | +0.077 ±0.244 | 1.152 | 10.0 | n<100 |
| keltner_breakout@v6 | base | GER40 | H4 | 10Y | 157 | +20.6 | +0.131 ±0.174 | 1.284 | 17.2 |  |
| keltner_breakout@v6 | +d1_mom12_with | BTCUSD | H1 | 3Y | 164 | +34.5 | +0.210 ±0.267 | 1.427 | 14.8 |  |
| keltner_breakout@v6 | +d1_mom12_with | BTCUSD | H1 | 5Y | 172 | +30.6 | +0.178 ±0.256 | 1.357 | 14.8 |  |
| keltner_breakout@v6 | +d1_mom12_with | BTCUSD | H1 | 10Y | 287 | +60.5 | +0.211 ±0.201 | 1.409 | 14.8 | ! |
| keltner_breakout@v6 | +d1_mom12_with | BTCUSD | H4 | 3Y | 49 | +34.0 | +0.693 ±0.563 | 2.295 | 3.6 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | BTCUSD | H4 | 5Y | 50 | +33.6 | +0.671 ±0.552 | 2.259 | 3.6 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | BTCUSD | H4 | 10Y | 104 | +52.1 | +0.501 ±0.346 | 1.968 | 5.4 | ! |
| keltner_breakout@v6 | +d1_mom12_with | XAUUSD | H1 | 3Y | 193 | +30.5 | +0.158 ±0.187 | 1.332 | 19.0 |  |
| keltner_breakout@v6 | +d1_mom12_with | XAUUSD | H1 | 5Y | 245 | +6.5 | +0.027 ±0.158 | 1.051 | 40.3 |  |
| keltner_breakout@v6 | +d1_mom12_with | XAUUSD | H1 | 10Y | 382 | +35.4 | +0.093 ±0.141 | 1.175 | 42.3 |  |
| keltner_breakout@v6 | +d1_mom12_with | XAUUSD | H4 | 3Y | 79 | +12.8 | +0.162 ±0.245 | 1.45 | 6.9 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | XAUUSD | H4 | 5Y | 93 | +8.7 | +0.093 ±0.222 | 1.23 | 12.0 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | XAUUSD | H4 | 10Y | 137 | +25.0 | +0.182 ±0.212 | 1.426 | 13.3 |  |
| keltner_breakout@v6 | +d1_mom12_with | NAS100 | H1 | 3Y | 178 | +23.5 | +0.132 ±0.229 | 1.243 | 22.6 |  |
| keltner_breakout@v6 | +d1_mom12_with | NAS100 | H1 | 5Y | 241 | +46.5 | +0.193 ±0.191 | 1.37 | 22.6 |  |
| keltner_breakout@v6 | +d1_mom12_with | NAS100 | H1 | 10Y | 469 | +43.8 | +0.093 ±0.123 | 1.179 | 27.5 |  |
| keltner_breakout@v6 | +d1_mom12_with | NAS100 | H4 | 3Y | 64 | +5.6 | +0.087 ±0.254 | 1.193 | 9.8 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | NAS100 | H4 | 5Y | 84 | +9.2 | +0.110 ±0.211 | 1.271 | 9.8 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | NAS100 | H4 | 10Y | 154 | +8.6 | +0.056 ±0.154 | 1.128 | 9.8 |  |
| keltner_breakout@v6 | +d1_mom12_with | XTIUSD | H1 | 3Y | 31 | +0.7 | +0.024 ±0.400 | 1.051 | 5.8 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | XTIUSD | H1 | 5Y | 86 | -11.9 | -0.138 ±0.231 | 0.755 | 19.3 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | XTIUSD | H1 | 10Y | 187 | -27.6 | -0.148 ±0.153 | 0.739 | 34.1 | ! |
| keltner_breakout@v6 | +d1_mom12_with | XTIUSD | H4 | 3Y | 11 | +13.6 | +1.239 ±1.559 | 5.805 | 1.6 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | XTIUSD | H4 | 5Y | 20 | +8.5 | +0.424 ±0.931 | 1.857 | 5.2 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | XTIUSD | H4 | 10Y | 58 | -1.0 | -0.018 ±0.361 | 0.966 | 16.0 | n<100 ! |
| keltner_breakout@v6 | +d1_mom12_with | GER40 | H1 | 3Y | 155 | +35.4 | +0.229 ±0.258 | 1.444 | 14.5 |  |
| keltner_breakout@v6 | +d1_mom12_with | GER40 | H1 | 5Y | 162 | +38.3 | +0.236 ±0.251 | 1.462 | 14.5 |  |
| keltner_breakout@v6 | +d1_mom12_with | GER40 | H1 | 10Y | 320 | +55.4 | +0.173 ±0.163 | 1.331 | 14.5 |  |
| keltner_breakout@v6 | +d1_mom12_with | GER40 | H4 | 3Y | 57 | +10.7 | +0.188 ±0.325 | 1.38 | 7.8 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | GER40 | H4 | 5Y | 59 | +11.7 | +0.199 ±0.315 | 1.415 | 7.8 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | GER40 | H4 | 10Y | 107 | +16.6 | +0.155 ±0.219 | 1.331 | 7.8 |  |
| keltner_breakout@v6 | -d1_mom12_with | BTCUSD | H1 | 3Y | 14 | +3.0 | +0.212 ±0.628 | 1.459 | 2.0 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | BTCUSD | H1 | 5Y | 69 | +21.7 | +0.314 ±0.340 | 1.695 | 5.3 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | BTCUSD | H1 | 10Y | 120 | +35.8 | +0.298 ±0.324 | 1.591 | 9.3 | ! |
| keltner_breakout@v6 | -d1_mom12_with | BTCUSD | H4 | 3Y | 4 | -2.9 | -0.728 ±0.485 | 0.051 | 2.9 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | BTCUSD | H4 | 5Y | 18 | +6.1 | +0.341 ±1.074 | 1.579 | 5.3 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | BTCUSD | H4 | 10Y | 38 | +8.0 | +0.211 ±0.692 | 1.348 | 6.8 | n<100 ! |
| keltner_breakout@v6 | -d1_mom12_with | XAUUSD | H1 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | XAUUSD | H1 | 5Y | 66 | +2.5 | +0.038 ±0.295 | 1.068 | 13.1 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | XAUUSD | H1 | 10Y | 134 | +2.1 | +0.016 ±0.206 | 1.028 | 15.4 |  |
| keltner_breakout@v6 | -d1_mom12_with | XAUUSD | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | XAUUSD | H4 | 5Y | 19 | -1.7 | -0.089 ±0.415 | 0.815 | 5.7 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | XAUUSD | H4 | 10Y | 40 | -2.9 | -0.073 ±0.277 | 0.849 | 8.1 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | NAS100 | H1 | 3Y | 5 | +1.3 | +0.262 ±1.515 | 1.508 | 2.1 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | NAS100 | H1 | 5Y | 59 | +17.1 | +0.290 ±0.316 | 1.679 | 3.8 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | NAS100 | H1 | 10Y | 71 | +19.6 | +0.276 ±0.275 | 1.676 | 3.8 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | NAS100 | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | NAS100 | H4 | 5Y | 20 | -4.5 | -0.225 ±0.304 | 0.532 | 6.4 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | NAS100 | H4 | 10Y | 22 | -4.9 | -0.221 ±0.281 | 0.528 | 6.4 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | XTIUSD | H1 | 3Y | 86 | -29.8 | -0.347 ±0.200 | 0.446 | 35.6 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | XTIUSD | H1 | 5Y | 142 | -38.2 | -0.269 ±0.152 | 0.54 | 41.5 |  |
| keltner_breakout@v6 | -d1_mom12_with | XTIUSD | H1 | 10Y | 246 | -59.8 | -0.243 ±0.119 | 0.59 | 63.1 | ! |
| keltner_breakout@v6 | -d1_mom12_with | XTIUSD | H4 | 3Y | 19 | -1.2 | -0.061 ±0.452 | 0.89 | 4.7 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | XTIUSD | H4 | 5Y | 25 | -2.2 | -0.090 ±0.357 | 0.822 | 6.1 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | XTIUSD | H4 | 10Y | 52 | -6.9 | -0.132 ±0.223 | 0.731 | 12.7 | n<100 ! |
| keltner_breakout@v6 | -d1_mom12_with | GER40 | H1 | 3Y | 1 | -0.8 | -0.839 | 0.0 | 0.8 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | GER40 | H1 | 5Y | 44 | -4.1 | -0.094 ±0.317 | 0.836 | 9.0 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | GER40 | H1 | 10Y | 124 | -12.2 | -0.099 ±0.200 | 0.836 | 17.1 |  |
| keltner_breakout@v6 | -d1_mom12_with | GER40 | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | GER40 | H4 | 5Y | 12 | -0.2 | -0.019 ±0.608 | 0.964 | 4.7 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | GER40 | H4 | 10Y | 37 | -5.9 | -0.160 ±0.295 | 0.702 | 14.2 | n<100 |
| index_orb@v2 | base | NAS100 | M5 | 3Y | 508 | +65.9 | +0.130 ±0.157 | 1.183 | 23.5 |  |
| index_orb@v2 | base | NAS100 | M5 | 5Y | 860 | +132.2 | +0.154 ±0.123 | 1.214 | 26.1 |  |
| index_orb@v2 | base | NAS100 | M5 | 10Y | 1676 | +259.9 | +0.155 ±0.091 | 1.213 | 47.2 |  |
| index_orb@v2 | +d1_mom12_with | NAS100 | M5 | 3Y | 257 | +16.7 | +0.065 ±0.209 | 1.091 | 17.2 |  |
| index_orb@v2 | +d1_mom12_with | NAS100 | M5 | 5Y | 430 | +52.2 | +0.121 ±0.165 | 1.17 | 17.2 |  |
| index_orb@v2 | +d1_mom12_with | NAS100 | M5 | 10Y | 788 | +80.9 | +0.103 ±0.122 | 1.143 | 33.5 |  |
| index_orb@v2 | -d1_mom12_with | NAS100 | M5 | 3Y | 251 | +49.2 | +0.196 ±0.236 | 1.279 | 16.0 |  |
| index_orb@v2 | -d1_mom12_with | NAS100 | M5 | 5Y | 430 | +80.0 | +0.186 ±0.183 | 1.258 | 28.6 |  |
| index_orb@v2 | -d1_mom12_with | NAS100 | M5 | 10Y | 728 | +181.9 | +0.250 ±0.151 | 1.343 | 28.6 |  |
| crypto_donchian_trend@v2 | base | BTCUSD | H4 | 3Y | 27 | +13.2 | +0.488 ±0.879 | 1.911 | 5.4 | n<100 |
| crypto_donchian_trend@v2 | base | BTCUSD | H4 | 5Y | 41 | +14.9 | +0.364 ±0.677 | 1.585 | 7.3 | n<100 |
| crypto_donchian_trend@v2 | base | BTCUSD | H4 | 10Y | 68 | +40.0 | +0.589 ±0.591 | 1.894 | 9.6 | n<100 ! |
| crypto_donchian_trend@v2 | base | ETHUSD | H4 | 3Y | 23 | +13.5 | +0.587 ±0.900 | 2.131 | 5.2 | n<100 |
| crypto_donchian_trend@v2 | base | ETHUSD | H4 | 5Y | 34 | +25.5 | +0.749 ±0.688 | 2.643 | 5.2 | n<100 |
| crypto_donchian_trend@v2 | base | ETHUSD | H4 | 10Y | 58 | +27.8 | +0.479 ±0.484 | 1.887 | 10.5 | n<100 ! |
| crypto_donchian_trend@v2 | +d1_mom12_with | BTCUSD | H4 | 3Y | 23 | +16.0 | +0.695 ±1.017 | 2.37 | 2.6 | n<100 |
| crypto_donchian_trend@v2 | +d1_mom12_with | BTCUSD | H4 | 5Y | 24 | +14.9 | +0.621 ±0.981 | 2.168 | 2.6 | n<100 |
| crypto_donchian_trend@v2 | +d1_mom12_with | BTCUSD | H4 | 10Y | 44 | +28.7 | +0.652 ±0.701 | 2.136 | 6.3 | n<100 ! |
| crypto_donchian_trend@v2 | +d1_mom12_with | ETHUSD | H4 | 3Y | 14 | +7.3 | +0.524 ±1.231 | 1.999 | 3.5 | n<100 |
| crypto_donchian_trend@v2 | +d1_mom12_with | ETHUSD | H4 | 5Y | 22 | +5.0 | +0.229 ±0.794 | 1.472 | 3.5 | n<100 |
| crypto_donchian_trend@v2 | +d1_mom12_with | ETHUSD | H4 | 10Y | 40 | +15.7 | +0.391 ±0.568 | 1.775 | 4.0 | n<100 ! |
| crypto_donchian_trend@v2 | -d1_mom12_with | BTCUSD | H4 | 3Y | 4 | -2.8 | -0.701 ±0.317 | 0.0 | 2.8 | n<100 |
| crypto_donchian_trend@v2 | -d1_mom12_with | BTCUSD | H4 | 5Y | 12 | -0.7 | -0.061 ±1.143 | 0.92 | 5.2 | n<100 |
| crypto_donchian_trend@v2 | -d1_mom12_with | BTCUSD | H4 | 10Y | 19 | -1.8 | -0.094 ±0.951 | 0.894 | 7.3 | n<100 ! |
| crypto_donchian_trend@v2 | -d1_mom12_with | ETHUSD | H4 | 3Y | 5 | +11.0 | +2.206 ±2.052 | 7.525 | 1.7 | n<100 |
| crypto_donchian_trend@v2 | -d1_mom12_with | ETHUSD | H4 | 5Y | 11 | +18.3 | +1.662 ±1.266 | 5.77 | 1.7 | n<100 |
| crypto_donchian_trend@v2 | -d1_mom12_with | ETHUSD | H4 | 10Y | 21 | +9.8 | +0.468 ±0.836 | 1.7 | 8.4 | n<100 ! |
| keltner_d1_trend@v1 | base | BTCUSD | H4 | 3Y | 16 | +12.4 | +0.775 ±1.011 | 3.054 | 2.1 | n<100 |
| keltner_d1_trend@v1 | base | BTCUSD | H4 | 5Y | 24 | +16.7 | +0.695 ±0.735 | 2.74 | 2.3 | n<100 |
| keltner_d1_trend@v1 | base | BTCUSD | H4 | 10Y | 45 | +29.4 | +0.653 ±0.522 | 2.667 | 2.9 | n<100 ! |
| keltner_d1_trend@v1 | base | XAUUSD | H4 | 3Y | 21 | +4.7 | +0.224 ±0.668 | 1.457 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base | XAUUSD | H4 | 5Y | 26 | +9.5 | +0.366 ±0.562 | 1.896 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base | XAUUSD | H4 | 10Y | 49 | +9.7 | +0.199 ±0.365 | 1.456 | 5.4 | n<100 |
| keltner_d1_trend@v1 | base | NAS100 | H4 | 3Y | 15 | +2.9 | +0.192 ±0.499 | 1.592 | 1.9 | n<100 |
| keltner_d1_trend@v1 | base | NAS100 | H4 | 5Y | 24 | +1.9 | +0.078 ±0.334 | 1.242 | 1.9 | n<100 |
| keltner_d1_trend@v1 | base | NAS100 | H4 | 10Y | 51 | -5.9 | -0.116 ±0.199 | 0.706 | 9.9 | n<100 |
| keltner_d1_trend@v1 | base | GER40 | H4 | 3Y | 15 | +1.5 | +0.102 ±0.567 | 1.232 | 2.9 | n<100 |
| keltner_d1_trend@v1 | base | GER40 | H4 | 5Y | 20 | +2.0 | +0.100 ±0.451 | 1.244 | 2.9 | n<100 |
| keltner_d1_trend@v1 | base | GER40 | H4 | 10Y | 45 | -5.4 | -0.119 ±0.242 | 0.74 | 9.8 | n<100 |
| keltner_d1_trend@v1 | base | US500 | H4 | 3Y | 13 | +4.1 | +0.314 ±0.547 | 2.152 | 2.2 | n<100 |
| keltner_d1_trend@v1 | base | US500 | H4 | 5Y | 21 | +2.2 | +0.106 ±0.364 | 1.345 | 2.2 | n<100 |
| keltner_d1_trend@v1 | base | US500 | H4 | 10Y | 47 | -6.3 | -0.134 ±0.284 | 0.702 | 12.3 | n<100 |
| keltner_d1_trend@v1 | base | XAGUSD | H4 | 3Y | 15 | +12.6 | +0.842 ±1.125 | 3.532 | 2.5 | n<100 |
| keltner_d1_trend@v1 | base | XAGUSD | H4 | 5Y | 24 | +9.0 | +0.375 ±0.733 | 1.973 | 4.7 | n<100 |
| keltner_d1_trend@v1 | base | XAGUSD | H4 | 10Y | 47 | +6.5 | +0.138 ±0.447 | 1.285 | 10.1 | n<100 |
| keltner_d1_trend@v1 | base | ETHUSD | H4 | 3Y | 17 | +5.5 | +0.323 ±0.676 | 1.686 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base | ETHUSD | H4 | 5Y | 28 | +9.1 | +0.325 ±0.452 | 1.861 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base | ETHUSD | H4 | 10Y | 49 | +8.8 | +0.179 ±0.332 | 1.396 | 7.6 | n<100 ! |
| keltner_d1_trend@v1 | base | USDJPY | H4 | 3Y | 19 | -5.1 | -0.269 ±0.310 | 0.463 | 5.3 | n<100 |
| keltner_d1_trend@v1 | base | USDJPY | H4 | 5Y | 30 | +5.1 | +0.169 ±0.629 | 1.356 | 5.7 | n<100 |
| keltner_d1_trend@v1 | base | USDJPY | H4 | 10Y | 44 | +6.6 | +0.151 ±0.462 | 1.345 | 5.7 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | BTCUSD | H4 | 3Y | 15 | +13.2 | +0.878 ±1.066 | 3.499 | 1.4 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | BTCUSD | H4 | 5Y | 16 | +12.6 | +0.785 ±1.008 | 3.139 | 2.0 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | BTCUSD | H4 | 10Y | 33 | +19.6 | +0.593 ±0.604 | 2.553 | 4.2 | n<100 ! |
| keltner_d1_trend@v1 | +d1_mom12_with | XAUUSD | H4 | 3Y | 21 | +4.7 | +0.224 ±0.668 | 1.457 | 3.6 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | XAUUSD | H4 | 5Y | 26 | +7.0 | +0.269 ±0.564 | 1.593 | 3.6 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | XAUUSD | H4 | 10Y | 38 | +10.5 | +0.277 ±0.437 | 1.623 | 3.6 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | NAS100 | H4 | 3Y | 14 | +3.5 | +0.249 ±0.527 | 1.819 | 1.9 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | NAS100 | H4 | 5Y | 20 | +2.5 | +0.123 ±0.392 | 1.38 | 1.9 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | NAS100 | H4 | 10Y | 43 | -4.6 | -0.107 ±0.222 | 0.728 | 8.2 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | GER40 | H4 | 3Y | 15 | +1.5 | +0.102 ±0.567 | 1.232 | 2.9 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | GER40 | H4 | 5Y | 16 | +1.1 | +0.068 ±0.534 | 1.156 | 3.3 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | GER40 | H4 | 10Y | 34 | -4.5 | -0.132 ±0.293 | 0.721 | 8.9 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | US500 | H4 | 3Y | 13 | +4.1 | +0.314 ±0.547 | 2.152 | 2.2 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | US500 | H4 | 5Y | 14 | +3.4 | +0.242 ±0.520 | 1.799 | 2.2 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | US500 | H4 | 10Y | 41 | -4.4 | -0.108 ±0.324 | 0.769 | 11.4 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | XAGUSD | H4 | 3Y | 11 | +12.1 | +1.097 ±1.469 | 4.585 | 2.5 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | XAGUSD | H4 | 5Y | 16 | +11.6 | +0.727 ±1.065 | 3.065 | 2.5 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | XAGUSD | H4 | 10Y | 31 | +11.6 | +0.376 ±0.642 | 1.848 | 5.9 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | ETHUSD | H4 | 3Y | 10 | +3.6 | +0.359 ±0.979 | 1.836 | 2.7 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | ETHUSD | H4 | 5Y | 17 | +1.4 | +0.084 ±0.619 | 1.177 | 2.8 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | ETHUSD | H4 | 10Y | 34 | +5.7 | +0.168 ±0.421 | 1.358 | 3.2 | n<100 ! |
| keltner_d1_trend@v1 | +d1_mom12_with | USDJPY | H4 | 3Y | 16 | -3.4 | -0.214 ±0.332 | 0.521 | 3.7 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | USDJPY | H4 | 5Y | 27 | +6.8 | +0.250 ±0.689 | 1.568 | 4.0 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_with | USDJPY | H4 | 10Y | 34 | +6.2 | +0.183 ±0.558 | 1.43 | 4.0 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | BTCUSD | H4 | 3Y | 1 | -0.8 | -0.769 | 0.0 | 0.8 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | BTCUSD | H4 | 5Y | 6 | +1.9 | +0.318 ±1.211 | 1.612 | 1.6 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | BTCUSD | H4 | 10Y | 10 | +3.9 | +0.386 ±0.920 | 1.771 | 1.9 | n<100 ! |
| keltner_d1_trend@v1 | -d1_mom12_with | XAUUSD | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | XAUUSD | H4 | 5Y | 3 | +2.5 | +0.845 ±1.487 | 4.031 | 0.8 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | XAUUSD | H4 | 10Y | 9 | +6.2 | +0.692 ±0.990 | 3.225 | 1.0 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | NAS100 | H4 | 3Y | 1 | -0.6 | -0.606 | 0.0 | 0.6 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | NAS100 | H4 | 5Y | 4 | -0.6 | -0.150 ±0.462 | 0.505 | 0.8 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | NAS100 | H4 | 10Y | 4 | -0.6 | -0.150 ±0.462 | 0.505 | 0.8 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | GER40 | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | GER40 | H4 | 5Y | 2 | +2.1 | +1.061 ±0.138 | - | 0.0 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | GER40 | H4 | 10Y | 6 | +1.8 | +0.303 ±0.482 | 2.911 | 0.8 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | US500 | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | US500 | H4 | 5Y | 3 | -0.9 | -0.298 ±0.402 | 0.175 | 1.1 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | US500 | H4 | 10Y | 3 | -0.9 | -0.298 ±0.402 | 0.175 | 1.1 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | XAGUSD | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | XAGUSD | H4 | 5Y | 4 | -0.9 | -0.230 ±0.725 | 0.517 | 1.9 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | XAGUSD | H4 | 10Y | 14 | -7.2 | -0.517 ±0.251 | 0.126 | 8.2 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | ETHUSD | H4 | 3Y | 4 | +5.4 | +1.350 ±1.317 | 6.89 | 0.9 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | ETHUSD | H4 | 5Y | 10 | +6.2 | +0.615 ±0.695 | 3.423 | 0.9 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | ETHUSD | H4 | 10Y | 17 | +1.4 | +0.083 ±0.521 | 1.171 | 5.5 | n<100 ! |
| keltner_d1_trend@v1 | -d1_mom12_with | USDJPY | H4 | 3Y | 6 | -1.2 | -0.197 ±0.544 | 0.56 | 2.7 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | USDJPY | H4 | 5Y | 6 | -1.2 | -0.197 ±0.544 | 0.56 | 2.7 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_with | USDJPY | H4 | 10Y | 12 | -0.1 | -0.007 ±0.454 | 0.981 | 2.7 | n<100 |

Data warnings:
- keltner_breakout@v6|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|+d1_mom12_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|+d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|+d1_mom12_with|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|+d1_mom12_with|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|-d1_mom12_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|-d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|-d1_mom12_with|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|-d1_mom12_with|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- crypto_donchian_trend@v2|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|+d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|+d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|-d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|-d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|+d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|+d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|-d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|-d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
