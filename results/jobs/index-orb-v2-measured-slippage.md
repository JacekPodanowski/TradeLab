# JOB index-orb-v2-measured-slippage | backtest | index_orb@v2, keltner_breakout@v3 | 2026-10-16 11:24 UTC | 9 runs in 36s
Q: At the 4.5 points of NAS100 slippage a fill the demo measured, what do index_orb@v2 and keltner_breakout@v3's NAS100 tracks earn?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 4.5

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v2 | base | 3Y | 508 | -23.8 | -0.047 ±0.143 |  |
| index_orb@v2 | base | 5Y | 860 | -24.2 | -0.028 ±0.112 |  |
| index_orb@v2 | base | 10Y | 1676 | -247.8 | -0.148 ±0.079 |  |
| keltner_breakout@v3 | base | 3Y | 378 | -10.3 | -0.027 ±0.127 |  |
| keltner_breakout@v3 | base | 5Y | 614 | +2.1 | +0.003 ±0.097 |  |
| keltner_breakout@v3 | base | 10Y | 1245 | -202.4 | -0.163 ±0.061 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v2 | base | NAS100 | M5 | 3Y | 508 | -23.8 | -0.047 ±0.143 | 0.939 | 42.8 |  |
| index_orb@v2 | base | NAS100 | M5 | 5Y | 860 | -24.2 | -0.028 ±0.112 | 0.964 | 73.4 |  |
| index_orb@v2 | base | NAS100 | M5 | 10Y | 1676 | -247.8 | -0.148 ±0.079 | 0.823 | 270.0 |  |
| keltner_breakout@v3 | base | NAS100 | H1 | 3Y | 277 | -19.3 | -0.070 ±0.156 | 0.882 | 45.0 |  |
| keltner_breakout@v3 | base | NAS100 | H1 | 5Y | 446 | -8.4 | -0.019 ±0.121 | 0.968 | 45.0 |  |
| keltner_breakout@v3 | base | NAS100 | H1 | 10Y | 905 | -167.1 | -0.185 ±0.075 | 0.704 | 168.8 |  |
| keltner_breakout@v3 | base | NAS100 | H4 | 3Y | 101 | +9.0 | +0.089 ±0.205 | 1.203 | 16.5 |  |
| keltner_breakout@v3 | base | NAS100 | H4 | 5Y | 168 | +10.5 | +0.062 ±0.149 | 1.146 | 16.5 |  |
| keltner_breakout@v3 | base | NAS100 | H4 | 10Y | 340 | -35.3 | -0.104 ±0.099 | 0.793 | 50.8 |  |
