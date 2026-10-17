# JOB trend-mom12-volscaled | filter | keltner_breakout@v9, supertrend_ema200_trend@v12 | 2026-10-17 14:06 UTC | 140 runs in 1740s
Q: Do keltner_breakout v9's and supertrend v12's entries earn more when the year's move is large against its own volatility?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_breakout@v9 | base | 5Y | 1212 | +181.7 | +0.150 ±0.082 | +2.68 | screen ✓ |
| keltner_breakout@v9 | base | 10Y | 2205 | +268.7 | +0.122 ±0.059 | +2.98 | screen ✓ |
| keltner_breakout@v9 | +volk05 | 5Y | 937 | +193.6 | +0.207 ±0.096 | +3.21 | screen ✓ |
| keltner_breakout@v9 | +volk05 | 10Y | 1721 | +319.0 | +0.185 ±0.069 | +3.87 | screen ✓ |
| keltner_breakout@v9 | -volk05 | 5Y | 281 | -14.9 | -0.053 ±0.147 | -0.53 |  |
| keltner_breakout@v9 | -volk05 | 10Y | 491 | -53.3 | -0.109 ±0.104 | -1.59 |  |
| keltner_breakout@v9 | +volk10 | 5Y | 626 | +144.4 | +0.231 ±0.117 | +2.98 | screen ✓ |
| keltner_breakout@v9 | +volk10 | 10Y | 1203 | +180.7 | +0.150 ±0.081 | +2.72 | screen ✓ |
| keltner_breakout@v9 | -volk10 | 5Y | 609 | +40.3 | +0.066 ±0.111 | +0.89 | screen ✓ |
| keltner_breakout@v9 | -volk10 | 10Y | 1049 | +74.8 | +0.071 ±0.083 | +1.27 | screen ✓ |
| supertrend_ema200_trend@v12 | base | 5Y | 672 | +114.1 | +0.170 ±0.094 | +2.85 | screen ✓ |
| supertrend_ema200_trend@v12 | base | 10Y | 1114 | +202.4 | +0.182 ±0.083 | +3.36 | screen ✓ |
| supertrend_ema200_trend@v12 | +volk05 | 5Y | 438 | +120.3 | +0.275 ±0.125 | +3.51 | screen ✓ |
| supertrend_ema200_trend@v12 | +volk05 | 10Y | 717 | +191.2 | +0.267 ±0.112 | +3.70 | screen ✓ |
| supertrend_ema200_trend@v12 | -volk05 | 5Y | 234 | -6.2 | -0.027 ±0.129 | -0.32 |  |
| supertrend_ema200_trend@v12 | -volk05 | 10Y | 397 | +11.3 | +0.028 ±0.115 | +0.38 |  |
| supertrend_ema200_trend@v12 | +volk10 | 5Y | 267 | +91.2 | +0.342 ±0.168 | +3.18 | screen ✓ |
| supertrend_ema200_trend@v12 | +volk10 | 10Y | 440 | +127.2 | +0.289 ±0.132 | +3.35 | screen ✓ |
| supertrend_ema200_trend@v12 | -volk10 | 5Y | 405 | +22.8 | +0.056 ±0.108 | +0.82 | screen ✓ |
| supertrend_ema200_trend@v12 | -volk10 | 10Y | 674 | +75.3 | +0.112 ±0.107 | +1.66 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v9 | base | BTCUSD | H1 | 5Y | 172 | +30.6 | +0.178 ±0.256 | 1.357 | 14.8 |  |
| keltner_breakout@v9 | base | BTCUSD | H1 | 10Y | 287 | +60.5 | +0.211 ±0.201 | 1.409 | 14.8 | ! |
| keltner_breakout@v9 | base | BTCUSD | H4 | 5Y | 50 | +33.6 | +0.671 ±0.552 | 2.259 | 3.6 | n<100 |
| keltner_breakout@v9 | base | BTCUSD | H4 | 10Y | 104 | +52.1 | +0.501 ±0.346 | 1.968 | 5.4 | ! |
| keltner_breakout@v9 | base | XAUUSD | H1 | 5Y | 245 | +6.5 | +0.027 ±0.158 | 1.051 | 40.3 |  |
| keltner_breakout@v9 | base | XAUUSD | H1 | 10Y | 382 | +35.4 | +0.093 ±0.141 | 1.175 | 42.3 |  |
| keltner_breakout@v9 | base | XAUUSD | H4 | 5Y | 93 | +8.7 | +0.093 ±0.222 | 1.23 | 12.0 | n<100 |
| keltner_breakout@v9 | base | XAUUSD | H4 | 10Y | 137 | +25.0 | +0.182 ±0.212 | 1.426 | 13.3 |  |
| keltner_breakout@v9 | base | NAS100 | H1 | 5Y | 241 | +46.5 | +0.193 ±0.191 | 1.37 | 22.6 |  |
| keltner_breakout@v9 | base | NAS100 | H1 | 10Y | 469 | +43.8 | +0.093 ±0.123 | 1.179 | 27.5 |  |
| keltner_breakout@v9 | base | NAS100 | H4 | 5Y | 84 | +9.2 | +0.110 ±0.211 | 1.271 | 9.8 | n<100 |
| keltner_breakout@v9 | base | NAS100 | H4 | 10Y | 154 | +8.6 | +0.056 ±0.154 | 1.128 | 9.8 |  |
| keltner_breakout@v9 | base | XTIUSD | H1 | 5Y | 86 | -11.9 | -0.138 ±0.231 | 0.755 | 19.3 | n<100 |
| keltner_breakout@v9 | base | XTIUSD | H1 | 10Y | 187 | -27.6 | -0.148 ±0.153 | 0.739 | 34.1 | ! |
| keltner_breakout@v9 | base | XTIUSD | H4 | 5Y | 20 | +8.5 | +0.424 ±0.931 | 1.857 | 5.2 | n<100 |
| keltner_breakout@v9 | base | XTIUSD | H4 | 10Y | 58 | -1.0 | -0.018 ±0.361 | 0.966 | 16.0 | n<100 ! |
| keltner_breakout@v9 | base | GER40 | H1 | 5Y | 162 | +38.3 | +0.236 ±0.251 | 1.462 | 14.5 |  |
| keltner_breakout@v9 | base | GER40 | H1 | 10Y | 320 | +55.4 | +0.173 ±0.163 | 1.331 | 14.5 |  |
| keltner_breakout@v9 | base | GER40 | H4 | 5Y | 59 | +11.7 | +0.199 ±0.315 | 1.415 | 7.8 | n<100 |
| keltner_breakout@v9 | base | GER40 | H4 | 10Y | 107 | +16.6 | +0.155 ±0.219 | 1.331 | 7.8 |  |
| keltner_breakout@v9 | +volk05 | BTCUSD | H1 | 5Y | 131 | +43.0 | +0.328 ±0.324 | 1.684 | 12.6 |  |
| keltner_breakout@v9 | +volk05 | BTCUSD | H1 | 10Y | 232 | +83.8 | +0.361 ±0.241 | 1.738 | 12.6 | ! |
| keltner_breakout@v9 | +volk05 | BTCUSD | H4 | 5Y | 44 | +31.1 | +0.707 ±0.572 | 2.383 | 3.3 | n<100 |
| keltner_breakout@v9 | +volk05 | BTCUSD | H4 | 10Y | 92 | +46.7 | +0.508 ±0.345 | 2.031 | 8.1 | n<100 ! |
| keltner_breakout@v9 | +volk05 | XAUUSD | H1 | 5Y | 183 | +33.5 | +0.183 ±0.194 | 1.389 | 16.0 |  |
| keltner_breakout@v9 | +volk05 | XAUUSD | H1 | 10Y | 282 | +68.8 | +0.244 ±0.177 | 1.499 | 16.6 |  |
| keltner_breakout@v9 | +volk05 | XAUUSD | H4 | 5Y | 79 | +12.9 | +0.164 ±0.245 | 1.456 | 6.9 | n<100 |
| keltner_breakout@v9 | +volk05 | XAUUSD | H4 | 10Y | 113 | +26.5 | +0.235 ±0.243 | 1.581 | 9.1 |  |
| keltner_breakout@v9 | +volk05 | NAS100 | H1 | 5Y | 204 | +35.3 | +0.173 ±0.212 | 1.326 | 21.2 |  |
| keltner_breakout@v9 | +volk05 | NAS100 | H1 | 10Y | 380 | +51.5 | +0.135 ±0.141 | 1.266 | 21.2 |  |
| keltner_breakout@v9 | +volk05 | NAS100 | H4 | 5Y | 71 | +9.2 | +0.130 ±0.238 | 1.318 | 9.0 | n<100 |
| keltner_breakout@v9 | +volk05 | NAS100 | H4 | 10Y | 129 | +10.5 | +0.082 ±0.171 | 1.192 | 9.0 |  |
| keltner_breakout@v9 | +volk05 | XTIUSD | H1 | 5Y | 18 | -6.1 | -0.340 ±0.306 | 0.338 | 7.2 | n<100 |
| keltner_breakout@v9 | +volk05 | XTIUSD | H1 | 10Y | 110 | -26.1 | -0.237 ±0.177 | 0.587 | 26.3 | ! |
| keltner_breakout@v9 | +volk05 | XTIUSD | H4 | 5Y | 4 | -2.7 | -0.686 ±0.309 | 0.0 | 2.7 | n<100 |
| keltner_breakout@v9 | +volk05 | XTIUSD | H4 | 10Y | 36 | -14.9 | -0.415 ±0.232 | 0.339 | 16.3 | n<100 ! |
| keltner_breakout@v9 | +volk05 | GER40 | H1 | 5Y | 146 | +31.2 | +0.214 ±0.264 | 1.408 | 13.5 |  |
| keltner_breakout@v9 | +volk05 | GER40 | H1 | 10Y | 256 | +58.5 | +0.228 ±0.190 | 1.442 | 13.5 |  |
| keltner_breakout@v9 | +volk05 | GER40 | H4 | 5Y | 57 | +6.2 | +0.109 ±0.311 | 1.216 | 7.8 | n<100 |
| keltner_breakout@v9 | +volk05 | GER40 | H4 | 10Y | 91 | +13.7 | +0.151 ±0.232 | 1.329 | 7.8 | n<100 |
| keltner_breakout@v9 | -volk05 | BTCUSD | H1 | 5Y | 41 | -12.4 | -0.302 ±0.259 | 0.46 | 13.5 | n<100 |
| keltner_breakout@v9 | -volk05 | BTCUSD | H1 | 10Y | 55 | -23.4 | -0.425 ±0.206 | 0.316 | 24.5 | n<100 ! |
| keltner_breakout@v9 | -volk05 | BTCUSD | H4 | 5Y | 7 | +1.4 | +0.204 ±1.769 | 1.275 | 3.2 | n<100 |
| keltner_breakout@v9 | -volk05 | BTCUSD | H4 | 10Y | 13 | +4.4 | +0.339 ±1.363 | 1.458 | 4.3 | n<100 ! |
| keltner_breakout@v9 | -volk05 | XAUUSD | H1 | 5Y | 64 | -29.0 | -0.453 ±0.213 | 0.343 | 29.0 | n<100 |
| keltner_breakout@v9 | -volk05 | XAUUSD | H1 | 10Y | 103 | -35.3 | -0.343 ±0.177 | 0.47 | 40.2 |  |
| keltner_breakout@v9 | -volk05 | XAUUSD | H4 | 5Y | 14 | -4.2 | -0.304 ±0.503 | 0.548 | 5.3 | n<100 |
| keltner_breakout@v9 | -volk05 | XAUUSD | H4 | 10Y | 24 | -1.5 | -0.063 ±0.393 | 0.884 | 6.9 | n<100 |
| keltner_breakout@v9 | -volk05 | NAS100 | H1 | 5Y | 38 | +11.9 | +0.312 ±0.419 | 1.679 | 4.4 | n<100 |
| keltner_breakout@v9 | -volk05 | NAS100 | H1 | 10Y | 90 | -7.1 | -0.079 ±0.230 | 0.86 | 20.3 | n<100 |
| keltner_breakout@v9 | -volk05 | NAS100 | H4 | 5Y | 13 | -0.0 | -0.000 ±0.436 | 0.999 | 1.7 | n<100 |
| keltner_breakout@v9 | -volk05 | NAS100 | H4 | 10Y | 25 | -2.0 | -0.079 ±0.345 | 0.84 | 3.8 | n<100 |
| keltner_breakout@v9 | -volk05 | XTIUSD | H1 | 5Y | 68 | -5.8 | -0.085 ±0.280 | 0.853 | 13.1 | n<100 |
| keltner_breakout@v9 | -volk05 | XTIUSD | H1 | 10Y | 77 | -1.5 | -0.020 ±0.271 | 0.965 | 13.9 | n<100 ! |
| keltner_breakout@v9 | -volk05 | XTIUSD | H4 | 5Y | 17 | +10.9 | +0.639 ±1.075 | 2.452 | 5.0 | n<100 |
| keltner_breakout@v9 | -volk05 | XTIUSD | H4 | 10Y | 23 | +13.6 | +0.590 ±0.802 | 2.612 | 5.0 | n<100 ! |
| keltner_breakout@v9 | -volk05 | GER40 | H1 | 5Y | 16 | +7.1 | +0.444 ±0.804 | 2.087 | 2.1 | n<100 |
| keltner_breakout@v9 | -volk05 | GER40 | H1 | 10Y | 64 | -3.0 | -0.047 ±0.295 | 0.914 | 11.1 | n<100 |
| keltner_breakout@v9 | -volk05 | GER40 | H4 | 5Y | 3 | +5.2 | +1.739 ±1.415 | - | 0.0 | n<100 |
| keltner_breakout@v9 | -volk05 | GER40 | H4 | 10Y | 17 | +2.5 | +0.149 ±0.616 | 1.289 | 4.0 | n<100 |
| keltner_breakout@v9 | +volk10 | BTCUSD | H1 | 5Y | 84 | +23.1 | +0.275 ±0.410 | 1.555 | 10.5 | n<100 |
| keltner_breakout@v9 | +volk10 | BTCUSD | H1 | 10Y | 160 | +44.6 | +0.279 ±0.285 | 1.549 | 11.7 | ! |
| keltner_breakout@v9 | +volk10 | BTCUSD | H4 | 5Y | 29 | +18.5 | +0.639 ±0.709 | 2.151 | 3.1 | n<100 |
| keltner_breakout@v9 | +volk10 | BTCUSD | H4 | 10Y | 65 | +27.5 | +0.424 ±0.407 | 1.813 | 6.1 | n<100 ! |
| keltner_breakout@v9 | +volk10 | XAUUSD | H1 | 5Y | 114 | +40.5 | +0.355 ±0.238 | 1.905 | 9.4 |  |
| keltner_breakout@v9 | +volk10 | XAUUSD | H1 | 10Y | 170 | +51.5 | +0.303 ±0.208 | 1.677 | 13.8 |  |
| keltner_breakout@v9 | +volk10 | XAUUSD | H4 | 5Y | 55 | +7.8 | +0.142 ±0.242 | 1.45 | 6.6 | n<100 |
| keltner_breakout@v9 | +volk10 | XAUUSD | H4 | 10Y | 74 | +16.4 | +0.222 ±0.286 | 1.579 | 7.4 | n<100 |
| keltner_breakout@v9 | +volk10 | NAS100 | H1 | 5Y | 152 | +47.7 | +0.314 ±0.266 | 1.624 | 9.4 |  |
| keltner_breakout@v9 | +volk10 | NAS100 | H1 | 10Y | 293 | +48.1 | +0.164 ±0.172 | 1.315 | 19.4 |  |
| keltner_breakout@v9 | +volk10 | NAS100 | H4 | 5Y | 58 | +11.8 | +0.203 ±0.271 | 1.542 | 5.1 | n<100 |
| keltner_breakout@v9 | +volk10 | NAS100 | H4 | 10Y | 105 | +10.4 | +0.099 ±0.197 | 1.23 | 8.2 |  |
| keltner_breakout@v9 | +volk10 | XTIUSD | H1 | 5Y | 6 | -3.8 | -0.641 ±0.325 | 0.034 | 3.8 | n<100 |
| keltner_breakout@v9 | +volk10 | XTIUSD | H1 | 10Y | 81 | -24.9 | -0.308 ±0.196 | 0.493 | 24.9 | n<100 ! |
| keltner_breakout@v9 | +volk10 | XTIUSD | H4 | 5Y | 3 | -2.4 | -0.800 ±0.347 | 0.0 | 2.4 | n<100 |
| keltner_breakout@v9 | +volk10 | XTIUSD | H4 | 10Y | 30 | -9.6 | -0.321 ±0.268 | 0.443 | 11.0 | n<100 ! |
| keltner_breakout@v9 | +volk10 | GER40 | H1 | 5Y | 91 | +4.1 | +0.045 ±0.308 | 1.077 | 11.8 | n<100 |
| keltner_breakout@v9 | +volk10 | GER40 | H1 | 10Y | 167 | +13.7 | +0.082 ±0.220 | 1.143 | 13.5 |  |
| keltner_breakout@v9 | +volk10 | GER40 | H4 | 5Y | 34 | -2.9 | -0.085 ±0.349 | 0.854 | 6.5 | n<100 |
| keltner_breakout@v9 | +volk10 | GER40 | H4 | 10Y | 58 | +2.9 | +0.049 ±0.267 | 1.1 | 12.0 | n<100 |
| keltner_breakout@v9 | -volk10 | BTCUSD | H1 | 5Y | 91 | +5.5 | +0.060 ±0.304 | 1.119 | 13.4 | n<100 |
| keltner_breakout@v9 | -volk10 | BTCUSD | H1 | 10Y | 134 | +13.6 | +0.101 ±0.266 | 1.195 | 15.2 | ! |
| keltner_breakout@v9 | -volk10 | BTCUSD | H4 | 5Y | 22 | +17.5 | +0.797 ±0.867 | 2.663 | 2.5 | n<100 |
| keltner_breakout@v9 | -volk10 | BTCUSD | H4 | 10Y | 40 | +27.1 | +0.678 ±0.619 | 2.354 | 4.5 | n<100 ! |
| keltner_breakout@v9 | -volk10 | XAUUSD | H1 | 5Y | 134 | -36.0 | -0.269 ±0.198 | 0.578 | 36.5 |  |
| keltner_breakout@v9 | -volk10 | XAUUSD | H1 | 10Y | 217 | -20.3 | -0.093 ±0.186 | 0.844 | 38.5 |  |
| keltner_breakout@v9 | -volk10 | XAUUSD | H4 | 5Y | 39 | +2.2 | +0.057 ±0.413 | 1.109 | 11.0 | n<100 |
| keltner_breakout@v9 | -volk10 | XAUUSD | H4 | 10Y | 65 | +9.4 | +0.145 ±0.309 | 1.307 | 12.3 | n<100 |
| keltner_breakout@v9 | -volk10 | NAS100 | H1 | 5Y | 95 | +0.9 | +0.010 ±0.237 | 1.018 | 25.0 | n<100 |
| keltner_breakout@v9 | -volk10 | NAS100 | H1 | 10Y | 186 | -6.5 | -0.035 ±0.154 | 0.934 | 25.0 |  |
| keltner_breakout@v9 | -volk10 | NAS100 | H4 | 5Y | 27 | -2.5 | -0.092 ±0.302 | 0.8 | 5.7 | n<100 |
| keltner_breakout@v9 | -volk10 | NAS100 | H4 | 10Y | 55 | -5.5 | -0.101 ±0.217 | 0.785 | 6.2 | n<100 |
| keltner_breakout@v9 | -volk10 | XTIUSD | H1 | 5Y | 82 | -9.8 | -0.120 ±0.241 | 0.788 | 17.4 | n<100 |
| keltner_breakout@v9 | -volk10 | XTIUSD | H1 | 10Y | 114 | -7.7 | -0.068 ±0.211 | 0.877 | 17.8 | ! |
| keltner_breakout@v9 | -volk10 | XTIUSD | H4 | 5Y | 17 | +10.9 | +0.639 ±1.075 | 2.452 | 5.0 | n<100 |
| keltner_breakout@v9 | -volk10 | XTIUSD | H4 | 10Y | 28 | +8.6 | +0.307 ±0.684 | 1.642 | 5.4 | n<100 ! |
| keltner_breakout@v9 | -volk10 | GER40 | H1 | 5Y | 75 | +32.2 | +0.429 ±0.393 | 1.983 | 5.8 | n<100 |
| keltner_breakout@v9 | -volk10 | GER40 | H1 | 10Y | 159 | +37.6 | +0.237 ±0.235 | 1.489 | 10.6 |  |
| keltner_breakout@v9 | -volk10 | GER40 | H4 | 5Y | 27 | +19.4 | +0.720 ±0.537 | 3.327 | 2.7 | n<100 |
| keltner_breakout@v9 | -volk10 | GER40 | H4 | 10Y | 51 | +18.5 | +0.363 ±0.358 | 1.864 | 5.1 | n<100 |
| supertrend_ema200_trend@v12 | base | BTCUSD | H1 | 5Y | 206 | +42.2 | +0.205 ±0.192 | 1.518 | 6.5 |  |
| supertrend_ema200_trend@v12 | base | BTCUSD | H1 | 10Y | 351 | +64.3 | +0.183 ±0.169 | 1.41 | 20.7 | ! |
| supertrend_ema200_trend@v12 | base | BTCUSD | H4 | 5Y | 89 | +21.7 | +0.243 ±0.316 | 1.639 | 8.5 | n<100 |
| supertrend_ema200_trend@v12 | base | BTCUSD | H4 | 10Y | 157 | +49.8 | +0.317 ±0.278 | 1.76 | 8.6 | ! |
| supertrend_ema200_trend@v12 | base | XAUUSD | H1 | 5Y | 250 | +19.3 | +0.077 ±0.121 | 1.192 | 21.4 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H1 | 10Y | 406 | +43.0 | +0.106 ±0.106 | 1.258 | 21.4 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H4 | 5Y | 127 | +30.9 | +0.243 ±0.205 | 1.699 | 9.9 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H4 | 10Y | 200 | +45.3 | +0.227 ±0.183 | 1.641 | 9.9 |  |
| supertrend_ema200_trend@v12 | +volk05 | BTCUSD | H1 | 5Y | 143 | +34.0 | +0.238 ±0.238 | 1.603 | 5.9 |  |
| supertrend_ema200_trend@v12 | +volk05 | BTCUSD | H1 | 10Y | 249 | +47.3 | +0.190 ±0.207 | 1.406 | 20.4 | ! |
| supertrend_ema200_trend@v12 | +volk05 | BTCUSD | H4 | 5Y | 67 | +15.8 | +0.236 ±0.386 | 1.593 | 8.5 | n<100 |
| supertrend_ema200_trend@v12 | +volk05 | BTCUSD | H4 | 10Y | 117 | +33.9 | +0.290 ±0.331 | 1.699 | 8.5 | ! |
| supertrend_ema200_trend@v12 | +volk05 | XAUUSD | H1 | 5Y | 150 | +38.7 | +0.258 ±0.174 | 1.693 | 6.8 |  |
| supertrend_ema200_trend@v12 | +volk05 | XAUUSD | H1 | 10Y | 230 | +63.9 | +0.278 ±0.152 | 1.762 | 6.8 |  |
| supertrend_ema200_trend@v12 | +volk05 | XAUUSD | H4 | 5Y | 78 | +31.8 | +0.408 ±0.290 | 2.321 | 5.3 | n<100 |
| supertrend_ema200_trend@v12 | +volk05 | XAUUSD | H4 | 10Y | 121 | +46.1 | +0.381 ±0.273 | 2.144 | 6.9 |  |
| supertrend_ema200_trend@v12 | -volk05 | BTCUSD | H1 | 5Y | 63 | +8.2 | +0.130 ±0.321 | 1.325 | 6.5 | n<100 |
| supertrend_ema200_trend@v12 | -volk05 | BTCUSD | H1 | 10Y | 102 | +17.0 | +0.167 ±0.287 | 1.42 | 7.1 | ! |
| supertrend_ema200_trend@v12 | -volk05 | BTCUSD | H4 | 5Y | 22 | +5.9 | +0.266 ±0.512 | 1.809 | 2.8 | n<100 |
| supertrend_ema200_trend@v12 | -volk05 | BTCUSD | H4 | 10Y | 40 | +16.0 | +0.399 ±0.508 | 1.934 | 5.1 | n<100 ! |
| supertrend_ema200_trend@v12 | -volk05 | XAUUSD | H1 | 5Y | 100 | -19.3 | -0.193 ±0.145 | 0.571 | 23.0 |  |
| supertrend_ema200_trend@v12 | -volk05 | XAUUSD | H1 | 10Y | 176 | -21.0 | -0.119 ±0.136 | 0.747 | 23.0 |  |
| supertrend_ema200_trend@v12 | -volk05 | XAUUSD | H4 | 5Y | 49 | -0.9 | -0.019 ±0.258 | 0.955 | 7.3 | n<100 |
| supertrend_ema200_trend@v12 | -volk05 | XAUUSD | H4 | 10Y | 79 | -0.8 | -0.010 ±0.191 | 0.975 | 7.3 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | BTCUSD | H1 | 5Y | 78 | +28.5 | +0.365 ±0.383 | 1.994 | 5.3 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | BTCUSD | H1 | 10Y | 151 | +32.1 | +0.213 ±0.244 | 1.485 | 16.8 | ! |
| supertrend_ema200_trend@v12 | +volk10 | BTCUSD | H4 | 5Y | 35 | +8.6 | +0.247 ±0.545 | 1.629 | 6.2 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | BTCUSD | H4 | 10Y | 71 | +16.1 | +0.227 ±0.320 | 1.622 | 6.2 | n<100 ! |
| supertrend_ema200_trend@v12 | +volk10 | XAUUSD | H1 | 5Y | 101 | +25.1 | +0.248 ±0.202 | 1.699 | 8.2 |  |
| supertrend_ema200_trend@v12 | +volk10 | XAUUSD | H1 | 10Y | 140 | +43.6 | +0.312 ±0.186 | 1.901 | 10.3 |  |
| supertrend_ema200_trend@v12 | +volk10 | XAUUSD | H4 | 5Y | 53 | +29.0 | +0.547 ±0.358 | 3.308 | 2.3 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | XAUUSD | H4 | 10Y | 78 | +35.4 | +0.453 ±0.366 | 2.527 | 7.5 | n<100 |
| supertrend_ema200_trend@v12 | -volk10 | BTCUSD | H1 | 5Y | 128 | +13.7 | +0.107 ±0.203 | 1.259 | 8.4 |  |
| supertrend_ema200_trend@v12 | -volk10 | BTCUSD | H1 | 10Y | 200 | +32.2 | +0.161 ±0.232 | 1.355 | 10.6 | ! |
| supertrend_ema200_trend@v12 | -volk10 | BTCUSD | H4 | 5Y | 54 | +13.0 | +0.241 ±0.386 | 1.646 | 7.5 | n<100 |
| supertrend_ema200_trend@v12 | -volk10 | BTCUSD | H4 | 10Y | 86 | +33.8 | +0.393 ±0.434 | 1.85 | 7.5 | n<100 ! |
| supertrend_ema200_trend@v12 | -volk10 | XAUUSD | H1 | 5Y | 149 | -5.8 | -0.039 ±0.150 | 0.911 | 21.3 |  |
| supertrend_ema200_trend@v12 | -volk10 | XAUUSD | H1 | 10Y | 266 | -0.6 | -0.002 ±0.127 | 0.995 | 21.4 |  |
| supertrend_ema200_trend@v12 | -volk10 | XAUUSD | H4 | 5Y | 74 | +1.9 | +0.025 ±0.236 | 1.06 | 9.9 | n<100 |
| supertrend_ema200_trend@v12 | -volk10 | XAUUSD | H4 | 10Y | 122 | +10.0 | +0.082 ±0.186 | 1.209 | 9.9 |  |

Data warnings:
- keltner_breakout@v9|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|+volk05|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|+volk05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|+volk05|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|+volk05|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|-volk05|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|-volk05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|-volk05|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|-volk05|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|+volk10|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|+volk10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|+volk10|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|+volk10|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|-volk10|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|-volk10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|-volk10|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|-volk10|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- supertrend_ema200_trend@v12|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+volk05|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+volk05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-volk05|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-volk05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+volk10|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+volk10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-volk10|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-volk10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
