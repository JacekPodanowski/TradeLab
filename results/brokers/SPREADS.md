# SPREADS · IC Markets and Pepperstone EU, measured · 2026-11-29 23:17 UTC
read: the last 14 days of the spread logger (T-136, src/tradelab/broker/spreads.py), one sample a minute from each broker's live prices, a quote older than 5 min (a closed market) left out. Spreads in price units, like config/costs.yaml; `good` = the median outside 17:00-18:59 New York (the rollover, what costs.yaml's `spread` means), `p90` its 90th percentile, `all` = every hour, `days` = UTC days with samples, `×costs` = good ÷ costs.yaml. Commission is not in a quote: compare it on the deals. Every hour: results/brokers/spreads.csv.

## Brokers
- icmarkets: connected
- pepperstone: connected

## By symbol
| symbol | costs.yaml | icmarkets good | p90 | all | days | ×costs | pepperstone good | p90 | all | days | ×costs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AUDUSD | 2e-05 | - | - | 0.000455 | 1 | - | - | - | 0.00019 | 1 | - |
| BTCUSD | 20 | - | - | 6 | 1 | - | - | - | 15 | 1 | - |
| ETHUSD | 1.5 | - | - | 2.96 | 1 | - | - | - | 2 | 1 | - |
| EURJPY | 0.006 | - | - | 0.128 | 1 | - | - | - | 0.116 | 1 | - |
| EURUSD | 2e-05 | - | - | 0.00045 | 1 | - | - | - | 0.00036 | 1 | - |
| GBPJPY | 0.012 | - | - | 0.261 | 1 | - | - | - | 0.161 | 1 | - |
| GBPUSD | 4e-05 | - | - | 0.001015 | 1 | - | - | - | 0.00097 | 1 | - |
| GER40 | 1.2 | - | - | 4 | 1 | - | - | - | 6 | 1 | - |
| JP225 | 8 | - | - | 5 | 1 | - | - | - | - | - | - |
| NAS100 | 1 | - | - | 1 | 1 | - | - | - | 1.1 | 1 | - |
| NZDUSD | 3e-05 | - | - | 0.00045 | 1 | - | - | - | 0.00019 | 1 | - |
| SOLUSD | 0.5 | - | - | 0.102 | 1 | - | - | - | 0.4 | 1 | - |
| UK100 | 1 | - | - | 5 | 1 | - | - | - | 6.1 | 1 | - |
| US500 | 0.5 | - | - | 0.5 | 1 | - | - | - | 0.4 | 1 | - |
| USDCAD | 3e-05 | - | - | 0.00078 | 1 | - | - | - | 0.00058 | 1 | - |
| USDCHF | 3e-05 | - | - | 0.00134 | 1 | - | - | - | 0.00108 | 1 | - |
| USDJPY | 0.003 | - | - | 0.062 | 1 | - | - | - | 0.026 | 1 | - |
| XAGUSD | 0.025 | - | - | 0.006 | 1 | - | - | - | 0.03 | 1 | - |
| XAUUSD | 0.15 | - | - | 0.08 | 1 | - | - | - | 0.14 | 1 | - |
| XNGUSD | 0.015 | - | - | 0.005 | 1 | - | - | - | - | - | - |
| XRPUSD | 0.005 | - | - | 0.0023 | 1 | - | - | - | 0.005 | 1 | - |
| XTIUSD | 0.03 | - | - | 0.02 | 1 | - | - | - | 0.024 | 1 | - |
