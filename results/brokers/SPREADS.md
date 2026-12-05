# SPREADS · IC Markets and Pepperstone EU, measured · 2026-12-05 01:23 UTC
read: the last 14 days of the spread logger (T-136, src/tradelab/broker/spreads.py), one sample a minute from each broker's live prices, a quote older than 5 min (a closed market) left out. Spreads in price units, like config/costs.yaml; `good` = the median outside 17:00-18:59 New York (the rollover, what costs.yaml's `spread` means), `p90` its 90th percentile, `all` = every hour, `days` = UTC days with samples, `×costs` = good ÷ costs.yaml. Commission is not in a quote: compare it on the deals. Every hour: results/brokers/spreads.csv.

## Brokers
- icmarkets: connected
- pepperstone: connected

## By symbol
| symbol | costs.yaml | icmarkets good | p90 | all | days | ×costs | pepperstone good | p90 | all | days | ×costs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AUDUSD | 2e-05 | 1e-05 | 1e-05 | 1e-05 | 6 | 0.50 | 1e-05 | 2e-05 | 1e-05 | 6 | 0.50 |
| BTCUSD | 20 | 5 | 5 | 5 | 7 | 0.25 | 8 | 15.3 | 8 | 7 | 0.40 |
| ETHUSD | 1.5 | 2.96 | 2.96 | 2.96 | 7 | 1.97 | 2 | 2 | 2 | 7 | 1.33 |
| EURJPY | 0.006 | 0.005 | 0.011 | 0.005 | 6 | 0.83 | 0.007 | 0.009 | 0.007 | 7 | 1.17 |
| EURUSD | 2e-05 | 1e-05 | 1e-05 | 1e-05 | 6 | 0.50 | 0 | 1e-05 | 0 | 6 | 0.00 |
| GBPJPY | 0.012 | 0.007 | 0.009 | 0.007 | 6 | 0.58 | 0.009 | 0.011 | 0.009 | 7 | 0.75 |
| GBPUSD | 4e-05 | 2e-05 | 3e-05 | 2e-05 | 6 | 0.50 | 2e-05 | 4e-05 | 2e-05 | 6 | 0.50 |
| GER40 | 1.2 | 0.8 | 2.2 | 0.8 | 6 | 0.67 | 0.9 | 2 | 0.9 | 6 | 0.75 |
| JP225 | 8 | 4 | 4 | 4 | 6 | 0.50 | - | - | - | - | - |
| NAS100 | 1 | 1 | 1 | 1 | 6 | 1.00 | 1.1 | 1.1 | 1.1 | 6 | 1.10 |
| NZDUSD | 3e-05 | 1e-05 | 5e-05 | 1e-05 | 6 | 0.33 | 2e-05 | 2e-05 | 2e-05 | 7 | 0.67 |
| SOLUSD | 0.5 | 0.112 | 0.122 | 0.112 | 7 | 0.22 | 0.4 | 0.42 | 0.4 | 7 | 0.80 |
| UK100 | 1 | 1 | 2.5 | 1 | 6 | 1.00 | 1.9 | 2.1 | 1.9 | 6 | 1.90 |
| US500 | 0.5 | 0.5 | 0.5 | 0.5 | 6 | 1.00 | 0.4 | 0.4 | 0.4 | 6 | 0.80 |
| USDCAD | 3e-05 | 2e-05 | 3e-05 | 2e-05 | 6 | 0.67 | 2e-05 | 3e-05 | 2e-05 | 6 | 0.67 |
| USDCHF | 3e-05 | 1e-05 | 1e-05 | 1e-05 | 6 | 0.33 | 2e-05 | 3e-05 | 2e-05 | 6 | 0.67 |
| USDJPY | 0.003 | 0.001 | 0.002 | 0.001 | 6 | 0.33 | 0.002 | 0.003 | 0.002 | 6 | 0.67 |
| XAGUSD | 0.025 | 0.009 | 0.015 | 0.009 | 7 | 0.36 | 0.03 | 0.03 | 0.03 | 7 | 1.20 |
| XAUUSD | 0.15 | 0.11 | 0.12 | 0.11 | 6 | 0.73 | 0.11 | 0.14 | 0.12 | 6 | 0.73 |
| XNGUSD | 0.015 | 0.005 | 0.005 | 0.004 | 6 | 0.33 | - | - | - | - | - |
| XRPUSD | 0.005 | 0.0023 | 0.0025 | 0.0023 | 7 | 0.46 | 0.005 | 0.0051 | 0.005 | 7 | 1.00 |
| XTIUSD | 0.03 | 0.02 | 0.02 | 0.02 | 6 | 0.67 | 0.024 | 0.024 | 0.024 | 6 | 0.80 |
