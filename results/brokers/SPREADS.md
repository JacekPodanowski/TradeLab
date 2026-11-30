# SPREADS · IC Markets and Pepperstone EU, measured · 2026-11-30 00:21 UTC
read: the last 14 days of the spread logger (T-136, src/tradelab/broker/spreads.py), one sample a minute from each broker's live prices, a quote older than 5 min (a closed market) left out. Spreads in price units, like config/costs.yaml; `good` = the median outside 17:00-18:59 New York (the rollover, what costs.yaml's `spread` means), `p90` its 90th percentile, `all` = every hour, `days` = UTC days with samples, `×costs` = good ÷ costs.yaml. Commission is not in a quote: compare it on the deals. Every hour: results/brokers/spreads.csv.

## Brokers
- icmarkets: connected
- pepperstone: connected

## By symbol
| symbol | costs.yaml | icmarkets good | p90 | all | days | ×costs | pepperstone good | p90 | all | days | ×costs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AUDUSD | 2e-05 | 1e-05 | 1e-05 | 1e-05 | 2 | 0.50 | 1e-05 | 2e-05 | 2e-05 | 2 | 0.50 |
| BTCUSD | 20 | 5 | 5 | 6 | 2 | 0.25 | 15 | 15 | 15 | 2 | 0.75 |
| ETHUSD | 1.5 | 2.96 | 2.96 | 2.96 | 2 | 1.97 | 2 | 2 | 2 | 2 | 1.33 |
| EURJPY | 0.006 | 0.009 | 0.012 | 0.009 | 2 | 1.50 | 0.008 | 0.009 | 0.008 | 2 | 1.33 |
| EURUSD | 2e-05 | 1e-05 | 1e-05 | 1e-05 | 2 | 0.50 | 1e-05 | 2e-05 | 1e-05 | 2 | 0.50 |
| GBPJPY | 0.012 | 0.007 | 0.009 | 0.009 | 2 | 0.58 | 0.007 | 0.009 | 0.011 | 2 | 0.58 |
| GBPUSD | 4e-05 | 2e-05 | 3e-05 | 2e-05 | 2 | 0.50 | 2e-05 | 4e-05 | 4e-05 | 2 | 0.50 |
| GER40 | 1.2 | 10 | 10 | 4 | 2 | 8.33 | 6 | 6 | 6 | 2 | 5.00 |
| JP225 | 8 | 2 | 2 | 5 | 2 | 0.25 | - | - | - | - | - |
| NAS100 | 1 | 1 | 1 | 1 | 2 | 1.00 | 1.1 | 1.1 | 1.1 | 2 | 1.10 |
| NZDUSD | 3e-05 | 1e-05 | 6e-05 | 4e-05 | 2 | 0.33 | 2e-05 | 2e-05 | 2e-05 | 2 | 0.67 |
| SOLUSD | 0.5 | 0.112 | 0.112 | 0.102 | 2 | 0.22 | 0.4 | 0.41 | 0.4 | 2 | 0.80 |
| UK100 | 1 | 5 | 5 | 5 | 2 | 5.00 | 6.1 | 6.1 | 6.1 | 2 | 6.10 |
| US500 | 0.5 | 0.5 | 0.5 | 0.5 | 2 | 1.00 | 0.4 | 0.4 | 0.4 | 2 | 0.80 |
| USDCAD | 3e-05 | 1e-05 | 3e-05 | 2e-05 | 2 | 0.33 | 3e-05 | 3e-05 | 3e-05 | 2 | 1.00 |
| USDCHF | 3e-05 | 5e-06 | 1e-05 | 1e-05 | 2 | 0.17 | 2e-05 | 3e-05 | 3e-05 | 2 | 0.67 |
| USDJPY | 0.003 | 0.001 | 0.002 | 0.001 | 2 | 0.33 | 0.002 | 0.003 | 0.003 | 2 | 0.67 |
| XAGUSD | 0.025 | 0.01 | 0.011 | 0.008 | 2 | 0.40 | 0.03 | 0.034 | 0.03 | 2 | 1.20 |
| XAUUSD | 0.15 | 0.14 | 0.14 | 0.08 | 2 | 0.93 | 0.14 | 0.14 | 0.14 | 2 | 0.93 |
| XNGUSD | 0.015 | 0.004 | 0.005 | 0.005 | 2 | 0.27 | - | - | - | - | - |
| XRPUSD | 0.005 | 0.0024 | 0.0025 | 0.0023 | 2 | 0.48 | 0.005 | 0.005 | 0.005 | 2 | 1.00 |
| XTIUSD | 0.03 | 0.02 | 0.02 | 0.02 | 2 | 0.67 | 0.024 | 0.024 | 0.024 | 2 | 0.80 |
