# JOB crypto-breaks-year-strength | filter | xrp_d1_bb_breakout_wide@v1, crypto_donchian_trend@v2 | 2026-10-20 01:44 UTC | 105 runs in 757s
Q: Does a strong crypto year (12-month move > 0.5 or 1.0 of the yearly vol) make the coins' daily breaks pay?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v1 | base | 3Y | 111 | +32.4 | +0.292 ±0.343 | +1.39 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | base | 5Y | 154 | +39.2 | +0.254 ±0.257 | +1.62 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | base | 10Y | 235 | +57.7 | +0.245 ±0.200 | +1.97 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | +strong05 | 3Y | 61 | +9.0 | +0.148 ±0.172 | +1.41 | n<100 screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | +strong05 | 5Y | 67 | +9.4 | +0.140 ±0.162 | +1.41 | n<100 screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | +strong05 | 10Y | 110 | +31.2 | +0.283 ±0.213 | +2.12 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | -strong05 | 3Y | 51 | +27.0 | +0.530 ±0.726 | +1.19 | n<100 screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | -strong05 | 5Y | 78 | +27.8 | +0.356 ±0.484 | +1.21 | n<100 screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | -strong05 | 10Y | 114 | +24.7 | +0.217 ±0.346 | +1.03 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | +strong10 | 3Y | 37 | +3.2 | +0.087 ±0.179 | +0.81 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +strong10 | 5Y | 41 | +4.4 | +0.107 ±0.175 | +1.01 | n<100 screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | +strong10 | 10Y | 75 | +28.5 | +0.379 ±0.286 | +2.09 | n<100 screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | -strong10 | 3Y | 74 | +27.9 | +0.377 ±0.506 | +1.22 | n<100 screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | -strong10 | 5Y | 101 | +28.7 | +0.284 ±0.378 | +1.23 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | -strong10 | 10Y | 148 | +28.6 | +0.193 ±0.272 | +1.15 | screen ✓ |
| crypto_donchian_trend@v2 | base | 3Y | 50 | +26.7 | +0.534 ±0.624 | +1.39 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | base | 5Y | 75 | +40.4 | +0.539 ±0.482 | +1.79 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | base | 10Y | 126 | +67.8 | +0.538 ±0.388 | +2.20 | screen ✓ |
| crypto_donchian_trend@v2 | +strong05 | 3Y | 37 | +18.8 | +0.509 ±0.776 | +1.08 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | +strong05 | 5Y | 42 | +20.0 | +0.476 ±0.697 | +1.12 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | +strong05 | 10Y | 69 | +43.2 | +0.626 ±0.535 | +1.89 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | -strong05 | 3Y | 17 | +4.6 | +0.269 ±0.789 | +0.57 | n<100 |
| crypto_donchian_trend@v2 | -strong05 | 5Y | 33 | +12.5 | +0.378 ±0.644 | +0.95 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | -strong05 | 10Y | 54 | +4.3 | +0.080 ±0.488 | +0.27 | n<100 |
| crypto_donchian_trend@v2 | +strong10 | 3Y | 25 | +10.8 | +0.430 ±0.759 | +0.96 | n<100 |
| crypto_donchian_trend@v2 | +strong10 | 5Y | 30 | +11.9 | +0.398 ±0.661 | +1.01 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | +strong10 | 10Y | 55 | +32.8 | +0.596 ±0.567 | +1.71 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | -strong10 | 3Y | 35 | +30.4 | +0.868 ±0.852 | +1.63 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | -strong10 | 5Y | 50 | +37.7 | +0.755 ±0.681 | +1.77 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | -strong10 | 10Y | 77 | +37.4 | +0.486 ±0.514 | +1.50 | n<100 screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v1 | base | BTCUSD | H4 | 3Y | 29 | +1.2 | +0.042 ±0.192 | 1.208 | 1.6 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base | BTCUSD | H4 | 5Y | 41 | +4.1 | +0.100 ±0.212 | 1.466 | 2.2 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base | BTCUSD | H4 | 10Y | 68 | +10.0 | +0.147 ±0.183 | 1.65 | 3.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | ETHUSD | H4 | 3Y | 28 | +1.4 | +0.051 ±0.290 | 1.211 | 2.7 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base | ETHUSD | H4 | 5Y | 40 | +2.4 | +0.059 ±0.223 | 1.262 | 3.0 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base | ETHUSD | H4 | 10Y | 70 | +2.0 | +0.028 ±0.162 | 1.105 | 4.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | XRPUSD | H4 | 3Y | 22 | +21.4 | +0.975 ±1.623 | 6.103 | 2.3 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base | XRPUSD | H4 | 5Y | 36 | +26.6 | +0.738 ±1.007 | 4.971 | 3.2 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base | XRPUSD | H4 | 10Y | 60 | +39.5 | +0.659 ±0.712 | 3.229 | 6.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | SOLUSD | H4 | 3Y | 22 | +8.1 | +0.369 ±0.394 | 4.6 | 0.8 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base | SOLUSD | H4 | 5Y | 27 | +5.9 | +0.219 ±0.337 | 2.334 | 2.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | SOLUSD | H4 | 10Y | 27 | +5.9 | +0.219 ±0.337 | 2.334 | 2.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | XMRUSD | H4 | 3Y | 10 | +0.2 | +0.023 ±0.395 | 1.088 | 1.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | XMRUSD | H4 | 5Y | 10 | +0.2 | +0.023 ±0.395 | 1.088 | 1.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | XMRUSD | H4 | 10Y | 10 | +0.2 | +0.023 ±0.395 | 1.088 | 1.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +strong05 | BTCUSD | H4 | 3Y | 24 | +2.3 | +0.094 ±0.227 | 1.469 | 1.2 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +strong05 | BTCUSD | H4 | 5Y | 28 | +3.4 | +0.121 ±0.218 | 1.582 | 1.5 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +strong05 | BTCUSD | H4 | 10Y | 40 | +9.2 | +0.230 ±0.217 | 2.299 | 1.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +strong05 | ETHUSD | H4 | 3Y | 13 | +1.9 | +0.144 ±0.513 | 1.608 | 1.7 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +strong05 | ETHUSD | H4 | 5Y | 13 | +1.9 | +0.144 ±0.513 | 1.608 | 1.7 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +strong05 | ETHUSD | H4 | 10Y | 30 | +3.3 | +0.109 ±0.290 | 1.424 | 2.2 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +strong05 | XRPUSD | H4 | 3Y | 10 | +0.5 | +0.047 ±0.370 | 1.225 | 1.9 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +strong05 | XRPUSD | H4 | 5Y | 12 | -0.3 | -0.023 ±0.317 | 0.903 | 2.6 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +strong05 | XRPUSD | H4 | 10Y | 26 | +14.3 | +0.551 ±0.751 | 3.188 | 2.7 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +strong05 | SOLUSD | H4 | 3Y | 10 | +4.7 | +0.473 ±0.447 | 5.715 | 0.4 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +strong05 | SOLUSD | H4 | 5Y | 10 | +4.7 | +0.473 ±0.447 | 5.715 | 0.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +strong05 | SOLUSD | H4 | 10Y | 10 | +4.7 | +0.473 ±0.447 | 5.715 | 0.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +strong05 | XMRUSD | H4 | 3Y | 4 | -0.3 | -0.080 ±0.580 | 0.754 | 1.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +strong05 | XMRUSD | H4 | 5Y | 4 | -0.3 | -0.080 ±0.580 | 0.754 | 1.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +strong05 | XMRUSD | H4 | 10Y | 4 | -0.3 | -0.080 ±0.580 | 0.754 | 1.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -strong05 | BTCUSD | H4 | 3Y | 5 | -1.0 | -0.208 ±0.148 | 0.03 | 1.0 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -strong05 | BTCUSD | H4 | 5Y | 13 | +0.7 | +0.053 ±0.490 | 1.237 | 1.9 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -strong05 | BTCUSD | H4 | 10Y | 23 | -1.0 | -0.043 ±0.315 | 0.853 | 3.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -strong05 | ETHUSD | H4 | 3Y | 16 | +3.1 | +0.192 ±0.474 | 1.834 | 1.1 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -strong05 | ETHUSD | H4 | 5Y | 23 | +2.9 | +0.124 ±0.356 | 1.508 | 1.9 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -strong05 | ETHUSD | H4 | 10Y | 35 | +0.0 | +0.000 ±0.255 | 1.0 | 4.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -strong05 | XRPUSD | H4 | 3Y | 15 | +20.1 | +1.341 ±2.380 | 7.672 | 1.5 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -strong05 | XRPUSD | H4 | 5Y | 26 | +19.5 | +0.750 ±1.375 | 4.621 | 2.0 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -strong05 | XRPUSD | H4 | 10Y | 40 | +20.9 | +0.523 ±0.925 | 2.979 | 5.2 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -strong05 | SOLUSD | H4 | 3Y | 13 | +5.2 | +0.400 ±0.615 | 5.154 | 0.5 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -strong05 | SOLUSD | H4 | 5Y | 14 | +5.1 | +0.362 ±0.573 | 4.698 | 0.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -strong05 | SOLUSD | H4 | 10Y | 14 | +5.1 | +0.362 ±0.573 | 4.698 | 0.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -strong05 | XMRUSD | H4 | 3Y | 2 | -0.3 | -0.159 ±0.371 | 0.173 | 0.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -strong05 | XMRUSD | H4 | 5Y | 2 | -0.3 | -0.159 ±0.371 | 0.173 | 0.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -strong05 | XMRUSD | H4 | 10Y | 2 | -0.3 | -0.159 ±0.371 | 0.173 | 0.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +strong10 | BTCUSD | H4 | 3Y | 17 | +0.8 | +0.049 ±0.240 | 1.272 | 0.8 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +strong10 | BTCUSD | H4 | 5Y | 21 | +2.0 | +0.093 ±0.234 | 1.484 | 1.0 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +strong10 | BTCUSD | H4 | 10Y | 28 | +8.5 | +0.304 ±0.294 | 2.906 | 1.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +strong10 | ETHUSD | H4 | 3Y | 4 | -0.9 | -0.234 ±0.193 | 0.094 | 0.9 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +strong10 | ETHUSD | H4 | 5Y | 4 | -0.9 | -0.234 ±0.193 | 0.094 | 0.9 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +strong10 | ETHUSD | H4 | 10Y | 19 | +1.0 | +0.051 ±0.241 | 1.246 | 2.2 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +strong10 | XRPUSD | H4 | 3Y | 7 | +1.2 | +0.175 ±0.509 | 1.918 | 1.1 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +strong10 | XRPUSD | H4 | 5Y | 7 | +1.2 | +0.175 ±0.509 | 1.918 | 1.1 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +strong10 | XRPUSD | H4 | 10Y | 19 | +16.9 | +0.887 ±0.992 | 6.003 | 1.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +strong10 | SOLUSD | H4 | 3Y | 7 | +3.0 | +0.425 ±0.512 | 6.097 | 0.4 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +strong10 | SOLUSD | H4 | 5Y | 7 | +3.0 | +0.425 ±0.512 | 6.097 | 0.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +strong10 | SOLUSD | H4 | 10Y | 7 | +3.0 | +0.425 ±0.512 | 6.097 | 0.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +strong10 | XMRUSD | H4 | 3Y | 2 | -0.9 | -0.429 ±0.079 | 0.0 | 0.9 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +strong10 | XMRUSD | H4 | 5Y | 2 | -0.9 | -0.429 ±0.079 | 0.0 | 0.9 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +strong10 | XMRUSD | H4 | 10Y | 2 | -0.9 | -0.429 ±0.079 | 0.0 | 0.9 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -strong10 | BTCUSD | H4 | 3Y | 13 | +0.7 | +0.054 ±0.306 | 1.245 | 1.2 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -strong10 | BTCUSD | H4 | 5Y | 21 | +2.4 | +0.116 ±0.347 | 1.516 | 1.9 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -strong10 | BTCUSD | H4 | 10Y | 36 | +3.2 | +0.088 ±0.250 | 1.35 | 3.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -strong10 | ETHUSD | H4 | 3Y | 24 | +2.4 | +0.098 ±0.335 | 1.412 | 2.5 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -strong10 | ETHUSD | H4 | 5Y | 31 | +2.1 | +0.069 ±0.278 | 1.279 | 2.7 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -strong10 | ETHUSD | H4 | 10Y | 46 | -0.4 | -0.010 ±0.219 | 0.968 | 5.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -strong10 | XRPUSD | H4 | 3Y | 17 | +19.6 | +1.154 ±2.102 | 6.546 | 2.1 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -strong10 | XRPUSD | H4 | 5Y | 28 | +19.0 | +0.679 ±1.277 | 4.217 | 2.8 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -strong10 | XRPUSD | H4 | 10Y | 45 | +20.7 | +0.461 ±0.827 | 2.627 | 6.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -strong10 | SOLUSD | H4 | 3Y | 16 | +5.0 | +0.312 ±0.505 | 3.769 | 0.8 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -strong10 | SOLUSD | H4 | 5Y | 17 | +4.9 | +0.287 ±0.476 | 3.532 | 0.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -strong10 | SOLUSD | H4 | 10Y | 17 | +4.9 | +0.287 ±0.476 | 3.532 | 0.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -strong10 | XMRUSD | H4 | 3Y | 4 | +0.2 | +0.056 ±0.539 | 1.27 | 0.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -strong10 | XMRUSD | H4 | 5Y | 4 | +0.2 | +0.056 ±0.539 | 1.27 | 0.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -strong10 | XMRUSD | H4 | 10Y | 4 | +0.2 | +0.056 ±0.539 | 1.27 | 0.4 | n<100 ! |
| crypto_donchian_trend@v2 | base | BTCUSD | H4 | 3Y | 27 | +13.2 | +0.488 ±0.879 | 1.911 | 5.4 | n<100 |
| crypto_donchian_trend@v2 | base | BTCUSD | H4 | 5Y | 41 | +14.9 | +0.364 ±0.677 | 1.585 | 7.3 | n<100 |
| crypto_donchian_trend@v2 | base | BTCUSD | H4 | 10Y | 68 | +40.0 | +0.589 ±0.591 | 1.894 | 9.6 | n<100 ! |
| crypto_donchian_trend@v2 | base | ETHUSD | H4 | 3Y | 23 | +13.5 | +0.587 ±0.900 | 2.131 | 5.2 | n<100 |
| crypto_donchian_trend@v2 | base | ETHUSD | H4 | 5Y | 34 | +25.5 | +0.749 ±0.688 | 2.643 | 5.2 | n<100 |
| crypto_donchian_trend@v2 | base | ETHUSD | H4 | 10Y | 58 | +27.8 | +0.479 ±0.484 | 1.887 | 10.5 | n<100 ! |
| crypto_donchian_trend@v2 | +strong05 | BTCUSD | H4 | 3Y | 23 | +15.5 | +0.673 ±1.021 | 2.273 | 3.1 | n<100 |
| crypto_donchian_trend@v2 | +strong05 | BTCUSD | H4 | 5Y | 28 | +16.7 | +0.595 ±0.863 | 2.087 | 3.1 | n<100 |
| crypto_donchian_trend@v2 | +strong05 | BTCUSD | H4 | 10Y | 41 | +27.4 | +0.669 ±0.737 | 2.192 | 4.0 | n<100 ! |
| crypto_donchian_trend@v2 | +strong05 | ETHUSD | H4 | 3Y | 14 | +3.3 | +0.238 ±1.219 | 1.412 | 4.5 | n<100 |
| crypto_donchian_trend@v2 | +strong05 | ETHUSD | H4 | 5Y | 14 | +3.3 | +0.238 ±1.219 | 1.412 | 4.5 | n<100 |
| crypto_donchian_trend@v2 | +strong05 | ETHUSD | H4 | 10Y | 28 | +15.8 | +0.563 ±0.775 | 2.123 | 4.5 | n<100 ! |
| crypto_donchian_trend@v2 | -strong05 | BTCUSD | H4 | 3Y | 6 | -4.4 | -0.730 ±0.232 | 0.0 | 4.4 | n<100 |
| crypto_donchian_trend@v2 | -strong05 | BTCUSD | H4 | 5Y | 15 | -3.4 | -0.227 ±0.919 | 0.713 | 6.3 | n<100 |
| crypto_donchian_trend@v2 | -strong05 | BTCUSD | H4 | 10Y | 24 | -2.1 | -0.086 ±0.801 | 0.9 | 6.4 | n<100 ! |
| crypto_donchian_trend@v2 | -strong05 | ETHUSD | H4 | 3Y | 11 | +9.0 | +0.814 ±1.139 | 2.766 | 2.4 | n<100 |
| crypto_donchian_trend@v2 | -strong05 | ETHUSD | H4 | 5Y | 18 | +15.9 | +0.881 ±0.873 | 3.099 | 2.5 | n<100 |
| crypto_donchian_trend@v2 | -strong05 | ETHUSD | H4 | 10Y | 30 | +6.4 | +0.212 ±0.611 | 1.324 | 9.8 | n<100 ! |
| crypto_donchian_trend@v2 | +strong10 | BTCUSD | H4 | 3Y | 17 | +12.8 | +0.754 ±1.051 | 2.492 | 2.3 | n<100 |
| crypto_donchian_trend@v2 | +strong10 | BTCUSD | H4 | 5Y | 22 | +14.0 | +0.637 ±0.854 | 2.191 | 2.9 | n<100 |
| crypto_donchian_trend@v2 | +strong10 | BTCUSD | H4 | 10Y | 34 | +25.1 | +0.738 ±0.827 | 2.245 | 4.4 | n<100 ! |
| crypto_donchian_trend@v2 | +strong10 | ETHUSD | H4 | 3Y | 8 | -2.1 | -0.258 ±0.730 | 0.597 | 2.4 | n<100 |
| crypto_donchian_trend@v2 | +strong10 | ETHUSD | H4 | 5Y | 8 | -2.1 | -0.258 ±0.730 | 0.597 | 2.4 | n<100 |
| crypto_donchian_trend@v2 | +strong10 | ETHUSD | H4 | 10Y | 21 | +7.7 | +0.367 ±0.663 | 1.762 | 2.9 | n<100 ! |
| crypto_donchian_trend@v2 | -strong10 | BTCUSD | H4 | 3Y | 15 | +13.9 | +0.929 ±1.505 | 2.842 | 5.4 | n<100 |
| crypto_donchian_trend@v2 | -strong10 | BTCUSD | H4 | 5Y | 24 | +14.5 | +0.604 ±1.092 | 1.938 | 6.3 | n<100 |
| crypto_donchian_trend@v2 | -strong10 | BTCUSD | H4 | 10Y | 37 | +20.7 | +0.559 ±0.834 | 1.791 | 7.9 | n<100 ! |
| crypto_donchian_trend@v2 | -strong10 | ETHUSD | H4 | 3Y | 20 | +16.4 | +0.822 ±1.010 | 2.828 | 4.1 | n<100 |
| crypto_donchian_trend@v2 | -strong10 | ETHUSD | H4 | 5Y | 26 | +23.2 | +0.894 ±0.856 | 3.024 | 4.1 | n<100 |
| crypto_donchian_trend@v2 | -strong10 | ETHUSD | H4 | 10Y | 40 | +16.7 | +0.417 ±0.629 | 1.68 | 10.5 | n<100 ! |

Data warnings:
- xrp_d1_bb_breakout_wide@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|base|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|base|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|base|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|base|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|base|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|base|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|+strong05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|+strong05|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|+strong05|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|+strong05|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|+strong05|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|+strong05|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|+strong05|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|+strong05|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|-strong05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|-strong05|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|-strong05|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|-strong05|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|-strong05|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|-strong05|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|-strong05|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|-strong05|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|+strong10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|+strong10|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|+strong10|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|+strong10|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|+strong10|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|+strong10|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|+strong10|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|+strong10|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|-strong10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|-strong10|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|-strong10|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|-strong10|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|-strong10|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|-strong10|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|-strong10|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|-strong10|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- crypto_donchian_trend@v2|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|+strong05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|+strong05|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|-strong05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|-strong05|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|+strong10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|+strong10|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|-strong10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|-strong10|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
