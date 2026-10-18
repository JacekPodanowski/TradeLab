# JOB execution-ger40-dual-ma-v6 | execution | ger40_h1_dual_ma_long_trend@v6 | 2026-10-18 06:43 UTC | 27 runs in 75s
Q: Does ger40_h1_dual_ma_long_trend@v6 (on the demo, the 17:00 Berlin close) pay less with a limit at the signal price?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
execution: each variant is the version with every entry a limit at the signal price (`limit <k>t <n>b <then>`: k points better than the market order would pay, waiting n bars, then a market order or no trade); a touch is no fill. Its trades pair with the version's by signal: `saved` = the R a trade saved on the signals both traded, `missed` = the version's R on the signals the variant never traded. Every variant is counted for the evolver's FDR (8 here); a winner becomes a version only by the better-version switch (results/EXECUTION.md).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | base | 3Y | 283 | +88.4 | +0.312 ±0.147 | +3.57 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 5Y | 477 | +91.7 | +0.192 ±0.108 | +3.03 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 10Y | 950 | +119.5 | +0.126 ±0.071 | +3.01 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 1b market | 3Y | 283 | +83.2 | +0.294 ±0.146 | +3.40 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 1b market | 5Y | 477 | +85.4 | +0.179 ±0.107 | +2.85 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 1b market | 10Y | 950 | +118.0 | +0.124 ±0.071 | +2.98 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 1b skip | 3Y | 261 | +81.5 | +0.312 ±0.155 | +3.40 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 1b skip | 5Y | 447 | +83.7 | +0.187 ±0.112 | +2.85 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 1b skip | 10Y | 905 | +118.2 | +0.131 ±0.073 | +3.02 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 3b market | 3Y | 283 | +83.3 | +0.294 ±0.146 | +3.40 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 3b market | 5Y | 477 | +85.7 | +0.180 ±0.107 | +2.86 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 3b market | 10Y | 950 | +118.4 | +0.125 ±0.071 | +2.99 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 3b skip | 3Y | 266 | +81.8 | +0.307 ±0.153 | +3.40 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 3b skip | 5Y | 455 | +82.3 | +0.181 ±0.110 | +2.78 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 3b skip | 10Y | 919 | +113.2 | +0.123 ±0.072 | +2.89 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 1b market | 3Y | 283 | +84.2 | +0.297 ±0.147 | +3.43 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 1b market | 5Y | 477 | +86.9 | +0.182 ±0.107 | +2.90 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 1b market | 10Y | 950 | +120.6 | +0.127 ±0.071 | +3.04 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 1b skip | 3Y | 261 | +82.5 | +0.316 ±0.155 | +3.43 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 1b skip | 5Y | 447 | +85.2 | +0.191 ±0.112 | +2.89 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 1b skip | 10Y | 904 | +120.6 | +0.133 ±0.073 | +3.08 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 3b market | 3Y | 283 | +84.3 | +0.298 ±0.147 | +3.44 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 3b market | 5Y | 477 | +87.3 | +0.183 ±0.107 | +2.91 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 3b market | 10Y | 950 | +120.8 | +0.127 ±0.071 | +3.04 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 3b skip | 3Y | 266 | +82.8 | +0.311 ±0.153 | +3.43 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 3b skip | 5Y | 455 | +83.9 | +0.184 ±0.111 | +2.83 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 3b skip | 10Y | 918 | +115.7 | +0.126 ±0.073 | +2.94 | screen ✓ |

## Execution: each limit entry against the version's own (tracks pooled)
| strategy | variant | period | paired | saved R/tr ±90% | missed | missed mean R ±90% | extra | limits filled / to market / missed | score vs base |
|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 1b market | 3Y | 283 | -0.018 ±0.026 | 0 | - | 0 | 261 / 22 / 0 | -0.17 |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 1b market | 5Y | 477 | -0.013 ±0.018 | 0 | - | 0 | 447 / 30 / 0 | -0.18 |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 1b market | 10Y | 950 | -0.002 ±0.009 | 0 | - | 0 | 905 / 45 / 0 | -0.03 |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 1b skip | 3Y | 261 | +0.027 ±0.005 | 22 | +0.635 ±0.613 | 0 | 261 / 0 / 22 | -0.17 |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 1b skip | 5Y | 447 | +0.023 ±0.003 | 30 | +0.609 ±0.508 | 0 | 447 / 0 / 30 | -0.18 |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 1b skip | 10Y | 905 | +0.021 ±0.002 | 45 | +0.442 ±0.374 | 0 | 905 / 0 / 45 | +0.01 |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 3b market | 3Y | 283 | -0.018 ±0.027 | 0 | - | 0 | 266 / 17 / 0 | -0.17 |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 3b market | 5Y | 477 | -0.013 ±0.018 | 0 | - | 0 | 455 / 22 / 0 | -0.17 |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 3b market | 10Y | 950 | -0.001 ±0.009 | 0 | - | 0 | 919 / 31 / 0 | -0.02 |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 3b skip | 3Y | 266 | +0.027 ±0.004 | 17 | +0.812 ±0.721 | 0 | 266 / 0 / 17 | -0.17 |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 3b skip | 5Y | 455 | +0.023 ±0.003 | 22 | +0.899 ±0.615 | 0 | 455 / 0 / 22 | -0.25 |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 3b skip | 10Y | 919 | +0.020 ±0.002 | 31 | +0.807 ±0.465 | 0 | 919 / 0 / 31 | -0.12 |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 1b market | 3Y | 283 | -0.015 ±0.026 | 0 | - | 0 | 261 / 22 / 0 | -0.14 |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 1b market | 5Y | 477 | -0.010 ±0.018 | 0 | - | 0 | 447 / 30 / 0 | -0.13 |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 1b market | 10Y | 950 | +0.001 ±0.009 | 0 | - | 0 | 904 / 46 / 0 | +0.03 |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 1b skip | 3Y | 261 | +0.031 ±0.005 | 22 | +0.635 ±0.613 | 0 | 261 / 0 / 22 | -0.14 |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 1b skip | 5Y | 447 | +0.026 ±0.003 | 30 | +0.609 ±0.508 | 0 | 447 / 0 / 30 | -0.14 |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 1b skip | 10Y | 904 | +0.024 ±0.002 | 46 | +0.444 ±0.366 | 0 | 904 / 0 / 46 | +0.07 |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 3b market | 3Y | 283 | -0.014 ±0.027 | 0 | - | 0 | 266 / 17 / 0 | -0.13 |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 3b market | 5Y | 477 | -0.009 ±0.018 | 0 | - | 0 | 455 / 22 / 0 | -0.12 |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 3b market | 10Y | 950 | +0.001 ±0.009 | 0 | - | 0 | 918 / 32 / 0 | +0.03 |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 3b skip | 3Y | 266 | +0.031 ±0.005 | 17 | +0.812 ±0.721 | 0 | 266 / 0 / 17 | -0.14 |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 3b skip | 5Y | 455 | +0.026 ±0.003 | 22 | +0.899 ±0.615 | 0 | 455 / 0 / 22 | -0.20 |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 3b skip | 10Y | 918 | +0.024 ±0.002 | 32 | +0.798 ±0.450 | 0 | 918 / 0 / 32 | -0.07 |

best for ger40_h1_dual_ma_long_trend@v6: none: no limit entry beats the version's own in every period

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 3Y | 283 | +88.4 | +0.312 ±0.147 | 1.694 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 5Y | 477 | +91.7 | +0.192 ±0.108 | 1.404 | 16.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 10Y | 950 | +119.5 | +0.126 ±0.071 | 1.275 | 19.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 1b market | GER40 | H1 | 3Y | 283 | +83.2 | +0.294 ±0.146 | 1.654 | 10.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 1b market | GER40 | H1 | 5Y | 477 | +85.4 | +0.179 ±0.107 | 1.377 | 17.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 1b market | GER40 | H1 | 10Y | 950 | +118.0 | +0.124 ±0.071 | 1.271 | 18.5 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 1b skip | GER40 | H1 | 3Y | 261 | +81.5 | +0.312 ±0.155 | 1.694 | 13.4 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 1b skip | GER40 | H1 | 5Y | 447 | +83.7 | +0.187 ±0.112 | 1.391 | 15.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 1b skip | GER40 | H1 | 10Y | 905 | +118.2 | +0.131 ±0.073 | 1.284 | 18.1 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 3b market | GER40 | H1 | 3Y | 283 | +83.3 | +0.294 ±0.146 | 1.654 | 10.8 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 3b market | GER40 | H1 | 5Y | 477 | +85.7 | +0.180 ±0.107 | 1.378 | 17.4 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 3b market | GER40 | H1 | 10Y | 950 | +118.4 | +0.125 ±0.071 | 1.272 | 18.6 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 3b skip | GER40 | H1 | 3Y | 266 | +81.8 | +0.307 ±0.153 | 1.679 | 13.4 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 3b skip | GER40 | H1 | 5Y | 455 | +82.3 | +0.181 ±0.110 | 1.376 | 17.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 0t 3b skip | GER40 | H1 | 10Y | 919 | +113.2 | +0.123 ±0.072 | 1.267 | 20.4 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 1b market | GER40 | H1 | 3Y | 283 | +84.2 | +0.297 ±0.147 | 1.662 | 10.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 1b market | GER40 | H1 | 5Y | 477 | +86.9 | +0.182 ±0.107 | 1.384 | 17.0 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 1b market | GER40 | H1 | 10Y | 950 | +120.6 | +0.127 ±0.071 | 1.278 | 18.1 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 1b skip | GER40 | H1 | 3Y | 261 | +82.5 | +0.316 ±0.155 | 1.703 | 13.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 1b skip | GER40 | H1 | 5Y | 447 | +85.2 | +0.191 ±0.112 | 1.398 | 15.5 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 1b skip | GER40 | H1 | 10Y | 904 | +120.6 | +0.133 ±0.073 | 1.291 | 17.6 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 3b market | GER40 | H1 | 3Y | 283 | +84.3 | +0.298 ±0.147 | 1.663 | 10.8 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 3b market | GER40 | H1 | 5Y | 477 | +87.3 | +0.183 ±0.107 | 1.385 | 17.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 3b market | GER40 | H1 | 10Y | 950 | +120.8 | +0.127 ±0.071 | 1.278 | 18.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 3b skip | GER40 | H1 | 3Y | 266 | +82.8 | +0.311 ±0.153 | 1.688 | 13.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 3b skip | GER40 | H1 | 5Y | 455 | +83.9 | +0.184 ±0.111 | 1.383 | 17.6 |  |
| ger40_h1_dual_ma_long_trend@v6 | limit 2t 3b skip | GER40 | H1 | 10Y | 918 | +115.7 | +0.126 ±0.073 | 1.273 | 19.9 |  |
