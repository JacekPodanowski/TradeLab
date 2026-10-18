# JOB year-strength-flow-trades | filter | tokyo_fix_gotobi@v1, ger40_h1_dual_ma_long_trend@v6 | 2026-10-18 09:11 UTC | 84 runs in 577s
Q: Do tokyo_fix_gotobi and the GER40 cash-close long earn less in quiet years, like index_orb?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 | base | 3Y | 492 | +87.9 | +0.179 ±0.051 | +3.33 | screen ✓ |
| tokyo_fix_gotobi@v1 | base | 5Y | 813 | +134.9 | +0.166 ±0.036 | +4.41 | screen ✓ |
| tokyo_fix_gotobi@v1 | base | 10Y | 1629 | +126.4 | +0.078 ±0.023 | +3.35 | screen ✓ |
| tokyo_fix_gotobi@v1 | +quiet | 3Y | 260 | +70.6 | +0.272 ±0.076 | +3.57 | screen ✓ |
| tokyo_fix_gotobi@v1 | +quiet | 5Y | 390 | +83.4 | +0.214 ±0.057 | +3.89 | screen ✓ |
| tokyo_fix_gotobi@v1 | +quiet | 10Y | 835 | +72.8 | +0.087 ±0.033 | +2.91 | screen ✓ |
| tokyo_fix_gotobi@v1 | -quiet | 3Y | 232 | +17.3 | +0.075 ±0.066 | +1.31 | screen ✓ |
| tokyo_fix_gotobi@v1 | -quiet | 5Y | 423 | +51.5 | +0.122 ±0.045 | +3.04 | screen ✓ |
| tokyo_fix_gotobi@v1 | -quiet | 10Y | 635 | +52.8 | +0.083 ±0.036 | +2.68 | screen ✓ |
| tokyo_fix_gotobi@v1 | +with05 | 3Y | 4 | +1.4 | +0.350 ±0.773 | +0.79 | n<100 |
| tokyo_fix_gotobi@v1 | +with05 | 5Y | 4 | +1.4 | +0.350 ±0.773 | +0.79 | n<100 |
| tokyo_fix_gotobi@v1 | +with05 | 10Y | 96 | -0.7 | -0.007 ±0.088 | -0.10 | n<100 |
| tokyo_fix_gotobi@v1 | -with05 | 3Y | 488 | +86.5 | +0.177 ±0.051 | +3.31 | screen ✓ |
| tokyo_fix_gotobi@v1 | -with05 | 5Y | 809 | +133.5 | +0.165 ±0.036 | +4.40 | screen ✓ |
| tokyo_fix_gotobi@v1 | -with05 | 10Y | 1374 | +126.3 | +0.092 ±0.025 | +3.67 | screen ✓ |
| tokyo_fix_gotobi@v1 | +against05 | 3Y | 228 | +15.9 | +0.070 ±0.066 | +1.21 | screen ✓ |
| tokyo_fix_gotobi@v1 | +against05 | 5Y | 419 | +50.1 | +0.120 ±0.045 | +2.98 | screen ✓ |
| tokyo_fix_gotobi@v1 | +against05 | 10Y | 539 | +53.5 | +0.099 ±0.039 | +2.91 | screen ✓ |
| tokyo_fix_gotobi@v1 | -against05 | 3Y | 264 | +72.0 | +0.273 ±0.076 | +3.58 | screen ✓ |
| tokyo_fix_gotobi@v1 | -against05 | 5Y | 394 | +84.8 | +0.215 ±0.057 | +3.90 | screen ✓ |
| tokyo_fix_gotobi@v1 | -against05 | 10Y | 931 | +72.1 | +0.077 ±0.031 | +2.69 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 3Y | 283 | +88.4 | +0.312 ±0.147 | +3.57 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 5Y | 477 | +91.7 | +0.192 ±0.108 | +3.03 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 10Y | 950 | +119.5 | +0.126 ±0.071 | +3.01 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +quiet | 3Y | 20 | +17.3 | +0.865 ±0.571 | +2.44 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +quiet | 5Y | 115 | +8.0 | +0.069 ±0.220 | +0.54 |  |
| ger40_h1_dual_ma_long_trend@v6 | +quiet | 10Y | 342 | +21.2 | +0.062 ±0.118 | +0.89 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -quiet | 3Y | 263 | +71.1 | +0.270 ±0.152 | +2.99 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -quiet | 5Y | 362 | +83.8 | +0.231 ±0.123 | +3.16 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -quiet | 10Y | 515 | +86.7 | +0.168 ±0.097 | +2.93 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +with05 | 3Y | 263 | +71.1 | +0.270 ±0.152 | +2.99 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +with05 | 5Y | 349 | +80.0 | +0.229 ±0.125 | +3.08 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +with05 | 10Y | 487 | +81.5 | +0.167 ±0.098 | +2.85 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -with05 | 3Y | 20 | +17.3 | +0.865 ±0.571 | +2.44 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -with05 | 5Y | 128 | +11.8 | +0.092 ±0.213 | +0.75 |  |
| ger40_h1_dual_ma_long_trend@v6 | -with05 | 10Y | 370 | +26.4 | +0.071 ±0.115 | +1.06 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +against05 | 3Y | 0 | +0.0 | - | - | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +against05 | 5Y | 13 | +3.8 | +0.292 ±0.809 | +0.68 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +against05 | 10Y | 28 | +5.3 | +0.188 ±0.489 | +0.68 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -against05 | 3Y | 283 | +88.4 | +0.312 ±0.147 | +3.57 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -against05 | 5Y | 464 | +88.0 | +0.190 ±0.108 | +2.95 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -against05 | 10Y | 829 | +102.7 | +0.124 ±0.076 | +2.76 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 | base | USDJPY | M5 | 3Y | 164 | +35.2 | +0.214 ±0.091 | 2.209 | 3.7 |  |
| tokyo_fix_gotobi@v1 | base | USDJPY | M5 | 5Y | 271 | +53.0 | +0.196 ±0.064 | 2.268 | 3.7 |  |
| tokyo_fix_gotobi@v1 | base | USDJPY | M5 | 10Y | 543 | +55.8 | +0.103 ±0.038 | 1.688 | 6.4 |  |
| tokyo_fix_gotobi@v1 | base | EURJPY | M5 | 3Y | 164 | +30.5 | +0.186 ±0.081 | 2.239 | 3.5 |  |
| tokyo_fix_gotobi@v1 | base | EURJPY | M5 | 5Y | 271 | +45.6 | +0.168 ±0.057 | 2.24 | 3.5 |  |
| tokyo_fix_gotobi@v1 | base | EURJPY | M5 | 10Y | 543 | +41.7 | +0.077 ±0.037 | 1.491 | 8.2 |  |
| tokyo_fix_gotobi@v1 | base | GBPJPY | M5 | 3Y | 164 | +22.3 | +0.136 ±0.095 | 1.637 | 8.1 |  |
| tokyo_fix_gotobi@v1 | base | GBPJPY | M5 | 5Y | 271 | +36.3 | +0.134 ±0.067 | 1.707 | 8.1 |  |
| tokyo_fix_gotobi@v1 | base | GBPJPY | M5 | 10Y | 543 | +28.9 | +0.053 ±0.045 | 1.254 | 13.6 |  |
| tokyo_fix_gotobi@v1 | +quiet | USDJPY | M5 | 3Y | 118 | +31.3 | +0.266 ±0.110 | 2.597 | 3.7 |  |
| tokyo_fix_gotobi@v1 | +quiet | USDJPY | M5 | 5Y | 140 | +35.4 | +0.253 ±0.095 | 2.713 | 3.7 |  |
| tokyo_fix_gotobi@v1 | +quiet | USDJPY | M5 | 10Y | 313 | +34.6 | +0.110 ±0.052 | 1.749 | 6.8 |  |
| tokyo_fix_gotobi@v1 | +quiet | EURJPY | M5 | 3Y | 65 | +18.2 | +0.280 ±0.141 | 2.987 | 3.1 | n<100 |
| tokyo_fix_gotobi@v1 | +quiet | EURJPY | M5 | 5Y | 125 | +23.3 | +0.187 ±0.090 | 2.318 | 3.1 |  |
| tokyo_fix_gotobi@v1 | +quiet | EURJPY | M5 | 10Y | 240 | +19.0 | +0.079 ±0.056 | 1.52 | 6.8 |  |
| tokyo_fix_gotobi@v1 | +quiet | GBPJPY | M5 | 3Y | 77 | +21.1 | +0.274 ±0.154 | 2.439 | 3.2 | n<100 |
| tokyo_fix_gotobi@v1 | +quiet | GBPJPY | M5 | 5Y | 125 | +24.6 | +0.197 ±0.112 | 1.986 | 4.3 |  |
| tokyo_fix_gotobi@v1 | +quiet | GBPJPY | M5 | 10Y | 282 | +19.2 | +0.068 ±0.062 | 1.338 | 14.4 |  |
| tokyo_fix_gotobi@v1 | -quiet | USDJPY | M5 | 3Y | 46 | +3.8 | +0.083 ±0.156 | 1.404 | 2.6 | n<100 |
| tokyo_fix_gotobi@v1 | -quiet | USDJPY | M5 | 5Y | 131 | +17.6 | +0.134 ±0.083 | 1.832 | 2.6 |  |
| tokyo_fix_gotobi@v1 | -quiet | USDJPY | M5 | 10Y | 177 | +20.5 | +0.116 ±0.065 | 1.801 | 2.6 |  |
| tokyo_fix_gotobi@v1 | -quiet | EURJPY | M5 | 3Y | 99 | +12.3 | +0.124 ±0.095 | 1.795 | 2.1 | n<100 |
| tokyo_fix_gotobi@v1 | -quiet | EURJPY | M5 | 5Y | 146 | +22.2 | +0.152 ±0.073 | 2.167 | 3.1 |  |
| tokyo_fix_gotobi@v1 | -quiet | EURJPY | M5 | 10Y | 250 | +23.5 | +0.094 ±0.054 | 1.638 | 4.4 |  |
| tokyo_fix_gotobi@v1 | -quiet | GBPJPY | M5 | 3Y | 87 | +1.2 | +0.014 ±0.112 | 1.058 | 6.4 | n<100 |
| tokyo_fix_gotobi@v1 | -quiet | GBPJPY | M5 | 5Y | 146 | +11.7 | +0.080 ±0.080 | 1.444 | 6.4 |  |
| tokyo_fix_gotobi@v1 | -quiet | GBPJPY | M5 | 10Y | 208 | +8.8 | +0.042 ±0.069 | 1.205 | 6.4 |  |
| tokyo_fix_gotobi@v1 | +with05 | USDJPY | M5 | 3Y | 4 | +1.4 | +0.350 ±0.773 | 2.663 | 0.8 | n<100 |
| tokyo_fix_gotobi@v1 | +with05 | USDJPY | M5 | 5Y | 4 | +1.4 | +0.350 ±0.773 | 2.663 | 0.8 | n<100 |
| tokyo_fix_gotobi@v1 | +with05 | USDJPY | M5 | 10Y | 27 | +2.2 | +0.083 ±0.151 | 1.615 | 2.5 | n<100 |
| tokyo_fix_gotobi@v1 | +with05 | EURJPY | M5 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| tokyo_fix_gotobi@v1 | +with05 | EURJPY | M5 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| tokyo_fix_gotobi@v1 | +with05 | EURJPY | M5 | 10Y | 40 | -0.4 | -0.011 ±0.119 | 0.935 | 2.1 | n<100 |
| tokyo_fix_gotobi@v1 | +with05 | GBPJPY | M5 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| tokyo_fix_gotobi@v1 | +with05 | GBPJPY | M5 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| tokyo_fix_gotobi@v1 | +with05 | GBPJPY | M5 | 10Y | 29 | -2.5 | -0.086 ±0.198 | 0.693 | 4.3 | n<100 |
| tokyo_fix_gotobi@v1 | -with05 | USDJPY | M5 | 3Y | 160 | +33.8 | +0.211 ±0.092 | 2.195 | 3.7 |  |
| tokyo_fix_gotobi@v1 | -with05 | USDJPY | M5 | 5Y | 267 | +51.6 | +0.193 ±0.064 | 2.26 | 3.7 |  |
| tokyo_fix_gotobi@v1 | -with05 | USDJPY | M5 | 10Y | 463 | +52.8 | +0.114 ±0.042 | 1.776 | 7.0 |  |
| tokyo_fix_gotobi@v1 | -with05 | EURJPY | M5 | 3Y | 164 | +30.5 | +0.186 ±0.081 | 2.239 | 3.5 |  |
| tokyo_fix_gotobi@v1 | -with05 | EURJPY | M5 | 5Y | 271 | +45.6 | +0.168 ±0.057 | 2.24 | 3.5 |  |
| tokyo_fix_gotobi@v1 | -with05 | EURJPY | M5 | 10Y | 450 | +43.0 | +0.096 ±0.041 | 1.644 | 7.8 |  |
| tokyo_fix_gotobi@v1 | -with05 | GBPJPY | M5 | 3Y | 164 | +22.3 | +0.136 ±0.095 | 1.637 | 8.1 |  |
| tokyo_fix_gotobi@v1 | -with05 | GBPJPY | M5 | 5Y | 271 | +36.3 | +0.134 ±0.067 | 1.707 | 8.1 |  |
| tokyo_fix_gotobi@v1 | -with05 | GBPJPY | M5 | 10Y | 461 | +30.5 | +0.066 ±0.047 | 1.333 | 12.2 |  |
| tokyo_fix_gotobi@v1 | +against05 | USDJPY | M5 | 3Y | 42 | +2.4 | +0.058 ±0.157 | 1.281 | 2.6 | n<100 |
| tokyo_fix_gotobi@v1 | +against05 | USDJPY | M5 | 5Y | 127 | +16.2 | +0.127 ±0.083 | 1.798 | 2.6 |  |
| tokyo_fix_gotobi@v1 | +against05 | USDJPY | M5 | 10Y | 150 | +18.2 | +0.121 ±0.072 | 1.832 | 2.6 |  |
| tokyo_fix_gotobi@v1 | +against05 | EURJPY | M5 | 3Y | 99 | +12.3 | +0.124 ±0.095 | 1.795 | 2.1 | n<100 |
| tokyo_fix_gotobi@v1 | +against05 | EURJPY | M5 | 5Y | 146 | +22.2 | +0.152 ±0.073 | 2.167 | 3.1 |  |
| tokyo_fix_gotobi@v1 | +against05 | EURJPY | M5 | 10Y | 210 | +24.0 | +0.114 ±0.060 | 1.795 | 4.0 |  |
| tokyo_fix_gotobi@v1 | +against05 | GBPJPY | M5 | 3Y | 87 | +1.2 | +0.014 ±0.112 | 1.058 | 6.4 | n<100 |
| tokyo_fix_gotobi@v1 | +against05 | GBPJPY | M5 | 5Y | 146 | +11.7 | +0.080 ±0.080 | 1.444 | 6.4 |  |
| tokyo_fix_gotobi@v1 | +against05 | GBPJPY | M5 | 10Y | 179 | +11.3 | +0.063 ±0.073 | 1.325 | 6.4 |  |
| tokyo_fix_gotobi@v1 | -against05 | USDJPY | M5 | 3Y | 122 | +32.7 | +0.268 ±0.109 | 2.6 | 3.7 |  |
| tokyo_fix_gotobi@v1 | -against05 | USDJPY | M5 | 5Y | 144 | +36.8 | +0.256 ±0.094 | 2.711 | 3.7 |  |
| tokyo_fix_gotobi@v1 | -against05 | USDJPY | M5 | 10Y | 340 | +36.8 | +0.108 ±0.049 | 1.739 | 6.2 |  |
| tokyo_fix_gotobi@v1 | -against05 | EURJPY | M5 | 3Y | 65 | +18.2 | +0.280 ±0.141 | 2.987 | 3.1 | n<100 |
| tokyo_fix_gotobi@v1 | -against05 | EURJPY | M5 | 5Y | 125 | +23.3 | +0.187 ±0.090 | 2.318 | 3.1 |  |
| tokyo_fix_gotobi@v1 | -against05 | EURJPY | M5 | 10Y | 280 | +18.6 | +0.066 ±0.051 | 1.429 | 7.2 |  |
| tokyo_fix_gotobi@v1 | -against05 | GBPJPY | M5 | 3Y | 77 | +21.1 | +0.274 ±0.154 | 2.439 | 3.2 | n<100 |
| tokyo_fix_gotobi@v1 | -against05 | GBPJPY | M5 | 5Y | 125 | +24.6 | +0.197 ±0.112 | 1.986 | 4.3 |  |
| tokyo_fix_gotobi@v1 | -against05 | GBPJPY | M5 | 10Y | 311 | +16.7 | +0.054 ±0.059 | 1.257 | 15.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 3Y | 283 | +88.4 | +0.312 ±0.147 | 1.694 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 5Y | 477 | +91.7 | +0.192 ±0.108 | 1.404 | 16.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 10Y | 950 | +119.5 | +0.126 ±0.071 | 1.275 | 19.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | +quiet | GER40 | H1 | 3Y | 20 | +17.3 | +0.865 ±0.571 | 4.393 | 3.0 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +quiet | GER40 | H1 | 5Y | 115 | +8.0 | +0.069 ±0.220 | 1.126 | 19.6 |  |
| ger40_h1_dual_ma_long_trend@v6 | +quiet | GER40 | H1 | 10Y | 342 | +21.2 | +0.062 ±0.118 | 1.123 | 20.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | -quiet | GER40 | H1 | 3Y | 263 | +71.1 | +0.270 ±0.152 | 1.582 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | -quiet | GER40 | H1 | 5Y | 362 | +83.8 | +0.231 ±0.123 | 1.512 | 10.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | -quiet | GER40 | H1 | 10Y | 515 | +86.7 | +0.168 ±0.097 | 1.385 | 10.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | +with05 | GER40 | H1 | 3Y | 263 | +71.1 | +0.270 ±0.152 | 1.582 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | +with05 | GER40 | H1 | 5Y | 349 | +80.0 | +0.229 ±0.125 | 1.511 | 10.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | +with05 | GER40 | H1 | 10Y | 487 | +81.5 | +0.167 ±0.098 | 1.386 | 10.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | -with05 | GER40 | H1 | 3Y | 20 | +17.3 | +0.865 ±0.571 | 4.393 | 3.0 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -with05 | GER40 | H1 | 5Y | 128 | +11.8 | +0.092 ±0.213 | 1.167 | 15.8 |  |
| ger40_h1_dual_ma_long_trend@v6 | -with05 | GER40 | H1 | 10Y | 370 | +26.4 | +0.071 ±0.115 | 1.141 | 16.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | +against05 | GER40 | H1 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +against05 | GER40 | H1 | 5Y | 13 | +3.8 | +0.292 ±0.809 | 1.53 | 4.3 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +against05 | GER40 | H1 | 10Y | 28 | +5.3 | +0.188 ±0.489 | 1.373 | 6.9 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -against05 | GER40 | H1 | 3Y | 283 | +88.4 | +0.312 ±0.147 | 1.694 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | -against05 | GER40 | H1 | 5Y | 464 | +88.0 | +0.190 ±0.108 | 1.4 | 20.0 |  |
| ger40_h1_dual_ma_long_trend@v6 | -against05 | GER40 | H1 | 10Y | 829 | +102.7 | +0.124 ±0.076 | 1.268 | 21.1 |  |
