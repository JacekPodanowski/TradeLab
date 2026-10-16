# JOB breakout-expanding-vol-markets | filter | xauusd_h4_breakout_ema@v1, xauusd_h4_donchian@v1 | 2026-10-16 06:52 UTC | 120 runs in 411s
Q: Do the gold H4 breakouts earn on other markets when volatility is expanding at the break?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v1 | base | 5Y | 1551 | +30.8 | +0.020 ±0.056 |  |
| xauusd_h4_breakout_ema@v1 | base | 10Y | 2942 | -21.2 | -0.007 ±0.040 |  |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | 5Y | 448 | +31.8 | +0.071 ±0.104 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | 10Y | 824 | +68.1 | +0.083 ±0.076 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | 5Y | 1283 | +0.5 | +0.000 ±0.062 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | 10Y | 2427 | -113.0 | -0.047 ±0.044 |  |
| xauusd_h4_donchian@v1 | base | 5Y | 1430 | -13.9 | -0.010 ±0.060 |  |
| xauusd_h4_donchian@v1 | base | 10Y | 2687 | -72.9 | -0.027 ±0.043 |  |
| xauusd_h4_donchian@v1 | +vol_expanding | 5Y | 391 | +12.9 | +0.033 ±0.115 |  |
| xauusd_h4_donchian@v1 | +vol_expanding | 10Y | 736 | +50.2 | +0.068 ±0.083 | screen ✓ |
| xauusd_h4_donchian@v1 | -vol_expanding | 5Y | 1173 | -21.8 | -0.019 ±0.066 |  |
| xauusd_h4_donchian@v1 | -vol_expanding | 10Y | 2206 | -127.3 | -0.058 ±0.047 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v1 | base | BTCUSD | H4 | 5Y | 144 | +11.4 | +0.079 ±0.190 | 1.129 | 12.4 |  |
| xauusd_h4_breakout_ema@v1 | base | BTCUSD | H4 | 10Y | 267 | +14.7 | +0.055 ±0.143 | 1.085 | 21.5 | ! |
| xauusd_h4_breakout_ema@v1 | base | ETHUSD | H4 | 5Y | 159 | +20.6 | +0.129 ±0.185 | 1.212 | 8.9 |  |
| xauusd_h4_breakout_ema@v1 | base | ETHUSD | H4 | 10Y | 263 | +21.5 | +0.082 ±0.144 | 1.129 | 18.8 | ! |
| xauusd_h4_breakout_ema@v1 | base | NAS100 | H4 | 5Y | 161 | +23.4 | +0.145 ±0.180 | 1.248 | 9.2 |  |
| xauusd_h4_breakout_ema@v1 | base | NAS100 | H4 | 10Y | 340 | +18.2 | +0.054 ±0.119 | 1.089 | 22.5 |  |
| xauusd_h4_breakout_ema@v1 | base | US500 | H4 | 5Y | 166 | -10.8 | -0.065 ±0.163 | 0.898 | 16.8 |  |
| xauusd_h4_breakout_ema@v1 | base | US500 | H4 | 10Y | 340 | -34.1 | -0.100 ±0.111 | 0.844 | 34.5 |  |
| xauusd_h4_breakout_ema@v1 | base | GER40 | H4 | 5Y | 152 | +4.2 | +0.028 ±0.178 | 1.046 | 17.7 |  |
| xauusd_h4_breakout_ema@v1 | base | GER40 | H4 | 10Y | 294 | +4.7 | +0.016 ±0.126 | 1.026 | 23.9 |  |
| xauusd_h4_breakout_ema@v1 | base | JP225 | H4 | 5Y | 161 | -23.3 | -0.145 ±0.169 | 0.791 | 34.1 |  |
| xauusd_h4_breakout_ema@v1 | base | JP225 | H4 | 10Y | 311 | -28.4 | -0.091 ±0.121 | 0.861 | 44.3 |  |
| xauusd_h4_breakout_ema@v1 | base | UK100 | H4 | 5Y | 142 | -29.7 | -0.209 ±0.164 | 0.685 | 38.8 |  |
| xauusd_h4_breakout_ema@v1 | base | UK100 | H4 | 10Y | 282 | -51.9 | -0.184 ±0.119 | 0.724 | 66.7 |  |
| xauusd_h4_breakout_ema@v1 | base | XAGUSD | H4 | 5Y | 148 | +7.0 | +0.047 ±0.180 | 1.078 | 12.3 |  |
| xauusd_h4_breakout_ema@v1 | base | XAGUSD | H4 | 10Y | 289 | -0.2 | -0.001 ±0.124 | 0.999 | 28.2 |  |
| xauusd_h4_breakout_ema@v1 | base | USDJPY | H4 | 5Y | 173 | +39.3 | +0.227 ±0.178 | 1.405 | 10.6 |  |
| xauusd_h4_breakout_ema@v1 | base | USDJPY | H4 | 10Y | 299 | +47.1 | +0.158 ±0.133 | 1.273 | 20.9 |  |
| xauusd_h4_breakout_ema@v1 | base | XTIUSD | H4 | 5Y | 145 | -11.3 | -0.078 ±0.179 | 0.881 | 23.5 |  |
| xauusd_h4_breakout_ema@v1 | base | XTIUSD | H4 | 10Y | 257 | -12.8 | -0.050 ±0.134 | 0.923 | 32.9 | ! |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | BTCUSD | H4 | 5Y | 53 | +6.3 | +0.119 ±0.312 | 1.202 | 6.5 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | BTCUSD | H4 | 10Y | 114 | +8.7 | +0.076 ±0.218 | 1.12 | 12.3 | ! |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | ETHUSD | H4 | 5Y | 65 | +2.4 | +0.037 ±0.287 | 1.057 | 13.1 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | ETHUSD | H4 | 10Y | 115 | +15.1 | +0.132 ±0.215 | 1.219 | 13.6 | ! |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | NAS100 | H4 | 5Y | 37 | +12.1 | +0.326 ±0.392 | 1.624 | 5.8 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | NAS100 | H4 | 10Y | 78 | +16.4 | +0.210 ±0.247 | 1.414 | 5.8 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | US500 | H4 | 5Y | 47 | +3.7 | +0.080 ±0.317 | 1.138 | 6.1 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | US500 | H4 | 10Y | 84 | +3.5 | +0.041 ±0.229 | 1.072 | 6.2 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | GER40 | H4 | 5Y | 27 | -8.8 | -0.324 ±0.360 | 0.534 | 8.8 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | GER40 | H4 | 10Y | 58 | -1.0 | -0.017 ±0.271 | 0.97 | 13.0 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | JP225 | H4 | 5Y | 39 | +3.3 | +0.084 ±0.363 | 1.14 | 7.7 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | JP225 | H4 | 10Y | 68 | +16.8 | +0.247 ±0.275 | 1.456 | 7.7 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | UK100 | H4 | 5Y | 40 | -12.6 | -0.314 ±0.290 | 0.542 | 14.4 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | UK100 | H4 | 10Y | 69 | -15.4 | -0.223 ±0.236 | 0.67 | 21.2 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | XAGUSD | H4 | 5Y | 62 | +16.3 | +0.263 ±0.284 | 1.509 | 6.8 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | XAGUSD | H4 | 10Y | 107 | +8.1 | +0.075 ±0.209 | 1.13 | 20.9 |  |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | USDJPY | H4 | 5Y | 42 | +7.3 | +0.174 ±0.353 | 1.313 | 7.1 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | USDJPY | H4 | 10Y | 68 | +15.3 | +0.225 ±0.265 | 1.452 | 7.1 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | XTIUSD | H4 | 5Y | 36 | +1.8 | +0.049 ±0.372 | 1.082 | 8.3 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | XTIUSD | H4 | 10Y | 63 | +0.6 | +0.009 ±0.270 | 1.016 | 10.0 | n<100 ! |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | BTCUSD | H4 | 5Y | 104 | +6.2 | +0.060 ±0.226 | 1.095 | 9.7 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | BTCUSD | H4 | 10Y | 180 | +11.9 | +0.066 ±0.176 | 1.103 | 12.1 | ! |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | ETHUSD | H4 | 5Y | 107 | +19.1 | +0.178 ±0.227 | 1.3 | 10.6 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | ETHUSD | H4 | 10Y | 170 | -3.8 | -0.023 ±0.182 | 0.967 | 26.6 | ! |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | NAS100 | H4 | 5Y | 147 | +3.5 | +0.024 ±0.182 | 1.038 | 17.5 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | NAS100 | H4 | 10Y | 311 | -11.2 | -0.036 ±0.123 | 0.944 | 26.9 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | US500 | H4 | 5Y | 149 | -14.8 | -0.100 ±0.171 | 0.847 | 25.2 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | US500 | H4 | 10Y | 299 | -35.9 | -0.120 ±0.118 | 0.816 | 36.2 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | GER40 | H4 | 5Y | 140 | +10.1 | +0.072 ±0.188 | 1.12 | 13.6 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | GER40 | H4 | 10Y | 263 | +6.0 | +0.023 ±0.134 | 1.038 | 23.4 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | JP225 | H4 | 5Y | 134 | -17.3 | -0.129 ±0.186 | 0.812 | 26.6 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | JP225 | H4 | 10Y | 267 | -32.9 | -0.123 ±0.129 | 0.816 | 44.1 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | UK100 | H4 | 5Y | 120 | -26.2 | -0.218 ±0.179 | 0.676 | 33.6 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | UK100 | H4 | 10Y | 240 | -53.7 | -0.224 ±0.127 | 0.673 | 64.2 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | XAGUSD | H4 | 5Y | 110 | -1.9 | -0.017 ±0.209 | 0.973 | 14.0 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | XAGUSD | H4 | 10Y | 215 | -1.8 | -0.009 ±0.145 | 0.986 | 21.1 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | USDJPY | H4 | 5Y | 153 | +33.6 | +0.220 ±0.190 | 1.387 | 10.5 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | USDJPY | H4 | 10Y | 267 | +25.7 | +0.096 ±0.141 | 1.158 | 26.6 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | XTIUSD | H4 | 5Y | 119 | -11.8 | -0.099 ±0.198 | 0.852 | 20.5 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | XTIUSD | H4 | 10Y | 215 | -17.2 | -0.080 ±0.146 | 0.878 | 28.2 | ! |
| xauusd_h4_donchian@v1 | base | BTCUSD | H4 | 5Y | 128 | +13.7 | +0.107 ±0.206 | 1.173 | 11.0 |  |
| xauusd_h4_donchian@v1 | base | BTCUSD | H4 | 10Y | 244 | +11.8 | +0.048 ±0.150 | 1.074 | 21.4 | ! |
| xauusd_h4_donchian@v1 | base | ETHUSD | H4 | 5Y | 150 | -0.6 | -0.004 ±0.188 | 0.995 | 18.2 |  |
| xauusd_h4_donchian@v1 | base | ETHUSD | H4 | 10Y | 248 | -2.5 | -0.010 ±0.148 | 0.985 | 21.2 | ! |
| xauusd_h4_donchian@v1 | base | NAS100 | H4 | 5Y | 144 | +26.2 | +0.182 ±0.197 | 1.303 | 6.6 |  |
| xauusd_h4_donchian@v1 | base | NAS100 | H4 | 10Y | 311 | +12.6 | +0.040 ±0.129 | 1.063 | 27.1 |  |
| xauusd_h4_donchian@v1 | base | US500 | H4 | 5Y | 153 | -16.8 | -0.110 ±0.176 | 0.84 | 23.7 |  |
| xauusd_h4_donchian@v1 | base | US500 | H4 | 10Y | 306 | -30.4 | -0.099 ±0.122 | 0.852 | 33.3 |  |
| xauusd_h4_donchian@v1 | base | GER40 | H4 | 5Y | 143 | -6.2 | -0.044 ±0.188 | 0.935 | 19.0 |  |
| xauusd_h4_donchian@v1 | base | GER40 | H4 | 10Y | 269 | -5.5 | -0.020 ±0.136 | 0.969 | 26.0 |  |
| xauusd_h4_donchian@v1 | base | JP225 | H4 | 5Y | 145 | -19.4 | -0.134 ±0.184 | 0.811 | 26.2 |  |
| xauusd_h4_donchian@v1 | base | JP225 | H4 | 10Y | 274 | -20.8 | -0.076 ±0.132 | 0.887 | 26.9 |  |
| xauusd_h4_donchian@v1 | base | UK100 | H4 | 5Y | 133 | -27.0 | -0.203 ±0.180 | 0.712 | 35.1 |  |
| xauusd_h4_donchian@v1 | base | UK100 | H4 | 10Y | 260 | -43.4 | -0.167 ±0.132 | 0.763 | 59.9 |  |
| xauusd_h4_donchian@v1 | base | XAGUSD | H4 | 5Y | 139 | +7.7 | +0.055 ±0.191 | 1.088 | 12.9 |  |
| xauusd_h4_donchian@v1 | base | XAGUSD | H4 | 10Y | 263 | +11.8 | +0.045 ±0.135 | 1.072 | 19.5 |  |
| xauusd_h4_donchian@v1 | base | USDJPY | H4 | 5Y | 159 | +31.3 | +0.197 ±0.189 | 1.334 | 9.4 |  |
| xauusd_h4_donchian@v1 | base | USDJPY | H4 | 10Y | 271 | +25.7 | +0.095 ±0.140 | 1.155 | 24.0 |  |
| xauusd_h4_donchian@v1 | base | XTIUSD | H4 | 5Y | 136 | -22.6 | -0.167 ±0.187 | 0.769 | 32.1 |  |
| xauusd_h4_donchian@v1 | base | XTIUSD | H4 | 10Y | 241 | -32.2 | -0.134 ±0.140 | 0.808 | 43.3 | ! |
| xauusd_h4_donchian@v1 | +vol_expanding | BTCUSD | H4 | 5Y | 43 | +6.8 | +0.158 ±0.351 | 1.274 | 7.3 | n<100 |
| xauusd_h4_donchian@v1 | +vol_expanding | BTCUSD | H4 | 10Y | 98 | +10.2 | +0.104 ±0.234 | 1.168 | 8.7 | n<100 ! |
| xauusd_h4_donchian@v1 | +vol_expanding | ETHUSD | H4 | 5Y | 61 | -7.7 | -0.127 ±0.288 | 0.823 | 14.8 | n<100 |
| xauusd_h4_donchian@v1 | +vol_expanding | ETHUSD | H4 | 10Y | 106 | +2.2 | +0.021 ±0.226 | 1.031 | 16.4 | ! |
| xauusd_h4_donchian@v1 | +vol_expanding | NAS100 | H4 | 5Y | 34 | +8.6 | +0.253 ±0.424 | 1.429 | 6.3 | n<100 |
| xauusd_h4_donchian@v1 | +vol_expanding | NAS100 | H4 | 10Y | 73 | +15.2 | +0.208 ±0.270 | 1.373 | 6.3 | n<100 |
| xauusd_h4_donchian@v1 | +vol_expanding | US500 | H4 | 5Y | 40 | +5.1 | +0.128 ±0.362 | 1.214 | 4.9 | n<100 |
| xauusd_h4_donchian@v1 | +vol_expanding | US500 | H4 | 10Y | 72 | +13.9 | +0.192 ±0.262 | 1.348 | 4.9 | n<100 |
| xauusd_h4_donchian@v1 | +vol_expanding | GER40 | H4 | 5Y | 24 | -6.9 | -0.288 ±0.416 | 0.613 | 6.9 | n<100 |
| xauusd_h4_donchian@v1 | +vol_expanding | GER40 | H4 | 10Y | 51 | +5.3 | +0.104 ±0.307 | 1.182 | 8.3 | n<100 |
| xauusd_h4_donchian@v1 | +vol_expanding | JP225 | H4 | 5Y | 35 | +2.3 | +0.064 ±0.397 | 1.101 | 7.8 | n<100 |
| xauusd_h4_donchian@v1 | +vol_expanding | JP225 | H4 | 10Y | 64 | +4.9 | +0.076 ±0.284 | 1.123 | 7.8 | n<100 |
| xauusd_h4_donchian@v1 | +vol_expanding | UK100 | H4 | 5Y | 35 | -9.7 | -0.278 ±0.339 | 0.613 | 11.5 | n<100 |
| xauusd_h4_donchian@v1 | +vol_expanding | UK100 | H4 | 10Y | 63 | -10.8 | -0.172 ±0.265 | 0.751 | 16.9 | n<100 |
| xauusd_h4_donchian@v1 | +vol_expanding | XAGUSD | H4 | 5Y | 52 | +8.0 | +0.154 ±0.318 | 1.261 | 7.9 | n<100 |
| xauusd_h4_donchian@v1 | +vol_expanding | XAGUSD | H4 | 10Y | 91 | +2.1 | +0.023 ±0.232 | 1.037 | 14.9 | n<100 |
| xauusd_h4_donchian@v1 | +vol_expanding | USDJPY | H4 | 5Y | 36 | +12.0 | +0.333 ±0.403 | 1.619 | 6.1 | n<100 |
| xauusd_h4_donchian@v1 | +vol_expanding | USDJPY | H4 | 10Y | 60 | +17.0 | +0.283 ±0.294 | 1.552 | 7.2 | n<100 |
| xauusd_h4_donchian@v1 | +vol_expanding | XTIUSD | H4 | 5Y | 31 | -5.5 | -0.177 ±0.401 | 0.758 | 13.9 | n<100 |
| xauusd_h4_donchian@v1 | +vol_expanding | XTIUSD | H4 | 10Y | 58 | -9.6 | -0.166 ±0.285 | 0.767 | 17.6 | n<100 ! |
| xauusd_h4_donchian@v1 | -vol_expanding | BTCUSD | H4 | 5Y | 96 | +4.0 | +0.041 ±0.238 | 1.063 | 10.8 | n<100 |
| xauusd_h4_donchian@v1 | -vol_expanding | BTCUSD | H4 | 10Y | 166 | +4.1 | +0.025 ±0.182 | 1.038 | 14.0 | ! |
| xauusd_h4_donchian@v1 | -vol_expanding | ETHUSD | H4 | 5Y | 99 | +5.5 | +0.056 ±0.233 | 1.086 | 13.0 | n<100 |
| xauusd_h4_donchian@v1 | -vol_expanding | ETHUSD | H4 | 10Y | 158 | -12.8 | -0.081 ±0.187 | 0.887 | 23.7 | ! |
| xauusd_h4_donchian@v1 | -vol_expanding | NAS100 | H4 | 5Y | 130 | +8.1 | +0.062 ±0.202 | 1.098 | 12.9 |  |
| xauusd_h4_donchian@v1 | -vol_expanding | NAS100 | H4 | 10Y | 279 | -11.2 | -0.040 ±0.135 | 0.941 | 32.4 |  |
| xauusd_h4_donchian@v1 | -vol_expanding | US500 | H4 | 5Y | 135 | -15.1 | -0.112 ±0.187 | 0.837 | 24.1 |  |
| xauusd_h4_donchian@v1 | -vol_expanding | US500 | H4 | 10Y | 270 | -34.3 | -0.127 ±0.129 | 0.814 | 34.6 |  |
| xauusd_h4_donchian@v1 | -vol_expanding | GER40 | H4 | 5Y | 128 | -0.0 | -0.000 ±0.202 | 1.0 | 14.4 |  |
| xauusd_h4_donchian@v1 | -vol_expanding | GER40 | H4 | 10Y | 241 | -9.6 | -0.040 ±0.145 | 0.94 | 30.9 |  |
| xauusd_h4_donchian@v1 | -vol_expanding | JP225 | H4 | 5Y | 121 | -16.9 | -0.140 ±0.200 | 0.802 | 20.1 |  |
| xauusd_h4_donchian@v1 | -vol_expanding | JP225 | H4 | 10Y | 235 | -23.4 | -0.100 ±0.142 | 0.853 | 27.4 |  |
| xauusd_h4_donchian@v1 | -vol_expanding | UK100 | H4 | 5Y | 114 | -26.2 | -0.229 ±0.195 | 0.683 | 31.5 |  |
| xauusd_h4_donchian@v1 | -vol_expanding | UK100 | H4 | 10Y | 223 | -50.4 | -0.226 ±0.140 | 0.691 | 59.2 |  |
| xauusd_h4_donchian@v1 | -vol_expanding | XAGUSD | H4 | 5Y | 101 | +1.7 | +0.017 ±0.224 | 1.026 | 9.9 |  |
| xauusd_h4_donchian@v1 | -vol_expanding | XAGUSD | H4 | 10Y | 196 | +11.3 | +0.058 ±0.157 | 1.093 | 15.2 |  |
| xauusd_h4_donchian@v1 | -vol_expanding | USDJPY | H4 | 5Y | 139 | +30.7 | +0.221 ±0.203 | 1.379 | 9.4 |  |
| xauusd_h4_donchian@v1 | -vol_expanding | USDJPY | H4 | 10Y | 241 | +21.9 | +0.091 ±0.150 | 1.147 | 25.5 |  |
| xauusd_h4_donchian@v1 | -vol_expanding | XTIUSD | H4 | 5Y | 110 | -13.6 | -0.123 ±0.210 | 0.824 | 23.6 |  |
| xauusd_h4_donchian@v1 | -vol_expanding | XTIUSD | H4 | 10Y | 197 | -22.9 | -0.116 ±0.154 | 0.831 | 29.9 | ! |

Data warnings:
- xauusd_h4_breakout_ema@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xauusd_h4_breakout_ema@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xauusd_h4_breakout_ema@v1|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- xauusd_h4_breakout_ema@v1|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xauusd_h4_breakout_ema@v1|+vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xauusd_h4_breakout_ema@v1|+vol_expanding|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- xauusd_h4_breakout_ema@v1|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xauusd_h4_breakout_ema@v1|-vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xauusd_h4_breakout_ema@v1|-vol_expanding|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- xauusd_h4_donchian@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xauusd_h4_donchian@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xauusd_h4_donchian@v1|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- xauusd_h4_donchian@v1|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xauusd_h4_donchian@v1|+vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xauusd_h4_donchian@v1|+vol_expanding|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- xauusd_h4_donchian@v1|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xauusd_h4_donchian@v1|-vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xauusd_h4_donchian@v1|-vol_expanding|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
