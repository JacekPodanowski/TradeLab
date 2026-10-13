# JOB golden-master-new-markets | backtest | golden_master@v4 | 2026-10-13 00:27 UTC | 30 runs in 87s
Q: Does golden_master@v4 earn on XAGUSD, NAS100, US500, GER40 H1, and on XAUUSD H4?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v4 | base | 3Y | 917 | -13.1 | -0.014 ±0.078 |  |
| golden_master@v4 | base | 5Y | 1443 | -5.8 | -0.004 ±0.062 |  |
| golden_master@v4 | base | 10Y | 2918 | -303.9 | -0.104 ±0.041 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v4 | base | XAGUSD | H1 | 3Y | 148 | -4.5 | -0.030 ±0.200 | 0.954 | 40.5 |  |
| golden_master@v4 | base | XAGUSD | H1 | 5Y | 239 | -10.2 | -0.043 ±0.154 | 0.935 | 40.5 |  |
| golden_master@v4 | base | XAGUSD | H1 | 10Y | 431 | -76.7 | -0.178 ±0.108 | 0.748 | 105.3 |  |
| golden_master@v4 | base | XAGUSD | H4 | 3Y | 33 | -2.5 | -0.077 ±0.378 | 0.87 | 7.8 | n<100 |
| golden_master@v4 | base | XAGUSD | H4 | 5Y | 52 | -5.5 | -0.106 ±0.269 | 0.806 | 12.8 | n<100 |
| golden_master@v4 | base | XAGUSD | H4 | 10Y | 103 | -17.3 | -0.168 ±0.179 | 0.699 | 22.6 |  |
| golden_master@v4 | base | NAS100 | H1 | 3Y | 141 | -23.4 | -0.166 ±0.193 | 0.758 | 23.4 |  |
| golden_master@v4 | base | NAS100 | H1 | 5Y | 216 | -22.8 | -0.106 ±0.158 | 0.839 | 24.2 |  |
| golden_master@v4 | base | NAS100 | H1 | 10Y | 450 | -30.5 | -0.068 ±0.108 | 0.894 | 35.1 |  |
| golden_master@v4 | base | NAS100 | H4 | 3Y | 48 | +3.5 | +0.074 ±0.289 | 1.169 | 7.1 | n<100 |
| golden_master@v4 | base | NAS100 | H4 | 5Y | 67 | +0.2 | +0.003 ±0.233 | 1.006 | 9.5 | n<100 |
| golden_master@v4 | base | NAS100 | H4 | 10Y | 143 | +5.4 | +0.038 ±0.163 | 1.081 | 10.9 |  |
| golden_master@v4 | base | US500 | H1 | 3Y | 151 | -46.4 | -0.307 ±0.169 | 0.576 | 46.4 |  |
| golden_master@v4 | base | US500 | H1 | 5Y | 230 | -36.8 | -0.160 ±0.145 | 0.759 | 47.0 |  |
| golden_master@v4 | base | US500 | H1 | 10Y | 499 | -121.2 | -0.243 ±0.094 | 0.651 | 121.4 |  |
| golden_master@v4 | base | US500 | H4 | 3Y | 45 | +0.4 | +0.009 ±0.289 | 1.019 | 8.9 | n<100 |
| golden_master@v4 | base | US500 | H4 | 5Y | 66 | -4.9 | -0.075 ±0.217 | 0.841 | 11.1 | n<100 |
| golden_master@v4 | base | US500 | H4 | 10Y | 152 | -31.8 | -0.209 ±0.142 | 0.63 | 33.7 |  |
| golden_master@v4 | base | GER40 | H1 | 3Y | 109 | +23.9 | +0.219 ±0.272 | 1.346 | 24.1 |  |
| golden_master@v4 | base | GER40 | H1 | 5Y | 199 | +42.3 | +0.213 ±0.193 | 1.353 | 24.1 |  |
| golden_master@v4 | base | GER40 | H1 | 10Y | 424 | -17.4 | -0.041 ±0.120 | 0.938 | 69.4 |  |
| golden_master@v4 | base | GER40 | H4 | 3Y | 49 | -7.7 | -0.156 ±0.205 | 0.661 | 10.5 | n<100 |
| golden_master@v4 | base | GER40 | H4 | 5Y | 77 | -13.8 | -0.180 ±0.170 | 0.631 | 15.0 | n<100 |
| golden_master@v4 | base | GER40 | H4 | 10Y | 157 | -37.1 | -0.236 ±0.124 | 0.559 | 37.9 |  |
| golden_master@v4 | base | XAUUSD | H1 | 3Y | 142 | +49.3 | +0.347 ±0.231 | 1.635 | 10.4 |  |
| golden_master@v4 | base | XAUUSD | H1 | 5Y | 231 | +50.8 | +0.220 ±0.177 | 1.371 | 12.1 |  |
| golden_master@v4 | base | XAUUSD | H1 | 10Y | 436 | +26.7 | +0.061 ±0.124 | 1.095 | 48.5 |  |
| golden_master@v4 | base | XAUUSD | H4 | 3Y | 51 | -5.7 | -0.112 ±0.295 | 0.814 | 11.8 | n<100 |
| golden_master@v4 | base | XAUUSD | H4 | 5Y | 66 | -4.9 | -0.074 ±0.259 | 0.87 | 14.5 | n<100 |
| golden_master@v4 | base | XAUUSD | H4 | 10Y | 123 | -4.0 | -0.032 ±0.180 | 0.936 | 14.9 |  |
