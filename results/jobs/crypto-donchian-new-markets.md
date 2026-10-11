# JOB crypto-donchian-new-markets | backtest | crypto_donchian_trend@v1 | 2026-10-11 17:14 UTC | 18 runs in 42s
Q: Does crypto_donchian_trend@v1's 20-day breakout earn on XRPUSD, SOLUSD, XMRUSD, XAUUSD, XAGUSD, NAS100 H4?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| crypto_donchian_trend@v1 | base | 3Y | 125 | +60.2 | +0.481 ±0.528 | screen ✓ |
| crypto_donchian_trend@v1 | base | 5Y | 185 | +65.0 | +0.351 ±0.387 | screen ✓ |
| crypto_donchian_trend@v1 | base | 10Y | 317 | +62.8 | +0.198 ±0.256 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| crypto_donchian_trend@v1 | base | XRPUSD | H4 | 3Y | 17 | +24.1 | +1.417 ±3.212 | 2.533 | 6.4 | n<100 |
| crypto_donchian_trend@v1 | base | XRPUSD | H4 | 5Y | 31 | +28.0 | +0.905 ±1.881 | 1.999 | 17.6 | n<100 |
| crypto_donchian_trend@v1 | base | XRPUSD | H4 | 10Y | 51 | +36.1 | +0.708 ±1.222 | 1.85 | 17.6 | n<100 ! |
| crypto_donchian_trend@v1 | base | SOLUSD | H4 | 3Y | 25 | +5.1 | +0.206 ±0.709 | 1.302 | 5.9 | n<100 |
| crypto_donchian_trend@v1 | base | SOLUSD | H4 | 5Y | 31 | +1.5 | +0.048 ±0.599 | 1.065 | 6.2 | n<100 ! |
| crypto_donchian_trend@v1 | base | SOLUSD | H4 | 10Y | 31 | +1.5 | +0.048 ±0.599 | 1.065 | 6.2 | n<100 ! |
| crypto_donchian_trend@v1 | base | XMRUSD | H4 | 3Y | 8 | +11.7 | +1.468 ±2.495 | 3.573 | 3.4 | n<100 ! |
| crypto_donchian_trend@v1 | base | XMRUSD | H4 | 5Y | 8 | +11.7 | +1.468 ±2.495 | 3.573 | 3.4 | n<100 ! |
| crypto_donchian_trend@v1 | base | XMRUSD | H4 | 10Y | 8 | +11.7 | +1.468 ±2.495 | 3.573 | 3.4 | n<100 ! |
| crypto_donchian_trend@v1 | base | XAUUSD | H4 | 3Y | 25 | +7.4 | +0.295 ±0.717 | 1.433 | 5.1 | n<100 |
| crypto_donchian_trend@v1 | base | XAUUSD | H4 | 5Y | 41 | +8.0 | +0.195 ±0.507 | 1.284 | 6.8 | n<100 |
| crypto_donchian_trend@v1 | base | XAUUSD | H4 | 10Y | 73 | +5.3 | +0.073 ±0.363 | 1.1 | 11.4 | n<100 |
| crypto_donchian_trend@v1 | base | XAGUSD | H4 | 3Y | 22 | +4.1 | +0.187 ±0.744 | 1.291 | 7.7 | n<100 |
| crypto_donchian_trend@v1 | base | XAGUSD | H4 | 5Y | 31 | +6.9 | +0.221 ±0.575 | 1.37 | 7.7 | n<100 |
| crypto_donchian_trend@v1 | base | XAGUSD | H4 | 10Y | 61 | +11.4 | +0.187 ±0.419 | 1.302 | 9.0 | n<100 |
| crypto_donchian_trend@v1 | base | NAS100 | H4 | 3Y | 28 | +7.7 | +0.275 ±0.542 | 1.448 | 3.7 | n<100 |
| crypto_donchian_trend@v1 | base | NAS100 | H4 | 5Y | 43 | +8.8 | +0.206 ±0.425 | 1.331 | 4.5 | n<100 |
| crypto_donchian_trend@v1 | base | NAS100 | H4 | 10Y | 93 | -3.3 | -0.035 ±0.271 | 0.952 | 18.8 | n<100 |

Data warnings:
- crypto_donchian_trend@v1|base|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- crypto_donchian_trend@v1|base|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- crypto_donchian_trend@v1|base|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- crypto_donchian_trend@v1|base|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- crypto_donchian_trend@v1|base|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- crypto_donchian_trend@v1|base|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
