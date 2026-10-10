# JOB donchian-new-markets | backtest | xauusd_h4_donchian@v1 | 2026-10-10 11:00 UTC | 18 runs in 287s
Q: Does xauusd_h4_donchian@v1's rule earn on XAGUSD, NAS100, US500, GER40, BTCUSD, USDJPY H4?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v1 | base | 3Y | 564 | +38.4 | +0.068 ±0.097 | screen ✓ |
| xauusd_h4_donchian@v1 | base | 5Y | 866 | +55.7 | +0.064 ±0.078 | screen ✓ |
| xauusd_h4_donchian@v1 | base | 10Y | 1664 | +26.1 | +0.016 ±0.055 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v1 | base | XAGUSD | H4 | 3Y | 100 | +11.9 | +0.119 ±0.230 | 1.195 | 12.9 |  |
| xauusd_h4_donchian@v1 | base | XAGUSD | H4 | 5Y | 139 | +7.7 | +0.055 ±0.191 | 1.088 | 12.9 |  |
| xauusd_h4_donchian@v1 | base | XAGUSD | H4 | 10Y | 263 | +11.8 | +0.045 ±0.135 | 1.072 | 19.5 |  |
| xauusd_h4_donchian@v1 | base | NAS100 | H4 | 3Y | 93 | +14.8 | +0.159 ±0.248 | 1.258 | 6.6 | n<100 |
| xauusd_h4_donchian@v1 | base | NAS100 | H4 | 5Y | 144 | +26.2 | +0.182 ±0.197 | 1.303 | 6.6 |  |
| xauusd_h4_donchian@v1 | base | NAS100 | H4 | 10Y | 311 | +12.6 | +0.040 ±0.129 | 1.063 | 27.1 |  |
| xauusd_h4_donchian@v1 | base | US500 | H4 | 3Y | 102 | -18.8 | -0.184 ±0.212 | 0.745 | 18.8 |  |
| xauusd_h4_donchian@v1 | base | US500 | H4 | 5Y | 153 | -16.8 | -0.110 ±0.176 | 0.84 | 23.7 |  |
| xauusd_h4_donchian@v1 | base | US500 | H4 | 10Y | 306 | -30.4 | -0.099 ±0.122 | 0.852 | 33.3 |  |
| xauusd_h4_donchian@v1 | base | GER40 | H4 | 3Y | 94 | +3.7 | +0.039 ±0.240 | 1.06 | 8.1 | n<100 |
| xauusd_h4_donchian@v1 | base | GER40 | H4 | 5Y | 143 | -6.2 | -0.044 ±0.188 | 0.935 | 19.0 |  |
| xauusd_h4_donchian@v1 | base | GER40 | H4 | 10Y | 269 | -5.5 | -0.020 ±0.136 | 0.969 | 26.0 |  |
| xauusd_h4_donchian@v1 | base | BTCUSD | H4 | 3Y | 89 | +9.0 | +0.101 ±0.249 | 1.161 | 10.0 | n<100 |
| xauusd_h4_donchian@v1 | base | BTCUSD | H4 | 5Y | 128 | +13.7 | +0.107 ±0.206 | 1.173 | 11.0 |  |
| xauusd_h4_donchian@v1 | base | BTCUSD | H4 | 10Y | 244 | +11.8 | +0.048 ±0.150 | 1.074 | 21.4 | ! |
| xauusd_h4_donchian@v1 | base | USDJPY | H4 | 3Y | 86 | +17.8 | +0.207 ±0.255 | 1.358 | 6.1 | n<100 |
| xauusd_h4_donchian@v1 | base | USDJPY | H4 | 5Y | 159 | +31.3 | +0.197 ±0.189 | 1.334 | 9.4 |  |
| xauusd_h4_donchian@v1 | base | USDJPY | H4 | 10Y | 271 | +25.7 | +0.095 ±0.140 | 1.155 | 24.0 |  |

Data warnings:
- xauusd_h4_donchian@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
