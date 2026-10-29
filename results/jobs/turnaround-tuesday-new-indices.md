# JOB turnaround-tuesday-new-indices | backtest | h_turnaround_tuesday@v1 | 2026-10-29 10:17 UTC | 9 runs in 27s
Q: Does the down-Monday bounce hold on the European and Tokyo indices?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| h_turnaround_tuesday@v1 | base | 3Y | 191 | +2.1 | +0.011 ±0.061 |  |
| h_turnaround_tuesday@v1 | base | 5Y | 325 | +1.5 | +0.005 ±0.049 |  |
| h_turnaround_tuesday@v1 | base | 10Y | 642 | -9.2 | -0.014 ±0.036 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| h_turnaround_tuesday@v1 | base | GER40 | H4 | 3Y | 65 | -5.3 | -0.082 ±0.113 | 0.686 | 5.6 | n<100 |
| h_turnaround_tuesday@v1 | base | GER40 | H4 | 5Y | 115 | -3.5 | -0.031 ±0.084 | 0.87 | 5.6 |  |
| h_turnaround_tuesday@v1 | base | GER40 | H4 | 10Y | 223 | -11.1 | -0.050 ±0.064 | 0.809 | 12.5 |  |
| h_turnaround_tuesday@v1 | base | UK100 | H4 | 3Y | 67 | -0.7 | -0.011 ±0.100 | 0.944 | 3.8 | n<100 |
| h_turnaround_tuesday@v1 | base | UK100 | H4 | 5Y | 110 | -1.0 | -0.009 ±0.081 | 0.955 | 6.6 |  |
| h_turnaround_tuesday@v1 | base | UK100 | H4 | 10Y | 227 | -3.3 | -0.015 ±0.060 | 0.935 | 8.6 |  |
| h_turnaround_tuesday@v1 | base | JP225 | H4 | 3Y | 59 | +8.1 | +0.138 ±0.100 | 2.116 | 1.9 | n<100 |
| h_turnaround_tuesday@v1 | base | JP225 | H4 | 5Y | 100 | +6.0 | +0.060 ±0.087 | 1.334 | 4.5 |  |
| h_turnaround_tuesday@v1 | base | JP225 | H4 | 10Y | 192 | +5.2 | +0.027 ±0.064 | 1.138 | 5.2 |  |
