# SPREADS · IC Markets and Pepperstone EU, measured · 2026-11-01 22:59 UTC
read: the last 14 days of the spread logger (T-136, src/tradelab/broker/spreads.py), one sample a minute from each broker's live prices, a quote older than 5 min (a closed market) left out. Spreads in price units, like config/costs.yaml; `good` = the median outside 17:00-18:59 New York (the rollover, what costs.yaml's `spread` means), `p90` its 90th percentile, `all` = every hour, `days` = UTC days with samples, `×costs` = good ÷ costs.yaml. Commission is not in a quote: compare it on the deals. Every hour: results/brokers/spreads.csv.

## Brokers
- icmarkets: connected
- pepperstone: connected; not watched: JP225 (SYMBOL_NOT_FOUND: pepperstone has no symbol 'JP225' (for JP225); fix config/brokers/pepperstone.yaml); XNGUSD (SYMBOL_NOT_FOUND: pepperstone has no symbol 'XNGUSD' (for XNGUSD); fix config/brokers/pepperstone.yaml)

## By symbol
| symbol | costs.yaml | icmarkets good | p90 | all | days | ×costs | pepperstone good | p90 | all | days | ×costs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AUDUSD | 2e-05 | 1e-05 | 1e-05 | 1e-05 | 10 | 0.50 | 1e-05 | 2e-05 | 1e-05 | 9 | 0.50 |
| BTCUSD | 20 | 5 | 5 | 5 | 11 | 0.25 | 15 | 15 | 15 | 11 | 0.75 |
| ETHUSD | 1.5 | 2.96 | 2.96 | 2.96 | 11 | 1.97 | 2 | 2 | 2 | 11 | 1.33 |
| EURJPY | 0.006 | 0.011 | 0.012 | 0.011 | 10 | 1.83 | 0.007 | 0.009 | 0.007 | 9 | 1.17 |
| EURUSD | 2e-05 | 1e-05 | 1e-05 | 1e-05 | 10 | 0.50 | 0 | 1e-05 | 0 | 9 | 0.00 |
| GBPJPY | 0.012 | 0.006 | 0.009 | 0.007 | 10 | 0.50 | 0.009 | 0.012 | 0.01 | 9 | 0.75 |
| GBPUSD | 4e-05 | 2e-05 | 3e-05 | 2e-05 | 10 | 0.50 | 2e-05 | 3e-05 | 2e-05 | 9 | 0.50 |
| GER40 | 1.2 | 0.8 | 2.2 | 0.8 | 10 | 0.67 | 0.9 | 2 | 0.9 | 7 | 0.75 |
| JP225 | 8 | 4 | 4 | 4 | 8 | 0.50 | - | - | - | - | - |
| NAS100 | 1 | 1 | 1 | 1 | 10 | 1.00 | 1.1 | 1.1 | 1.1 | 8 | 1.10 |
| NZDUSD | 3e-05 | 1e-05 | 5e-05 | 1e-05 | 10 | 0.33 | 2e-05 | 2e-05 | 2e-05 | 9 | 0.67 |
| SOLUSD | 0.5 | 0.122 | 0.132 | 0.122 | 11 | 0.24 | 0.4 | 0.4 | 0.4 | 11 | 0.80 |
| UK100 | 1 | 1 | 2.5 | 1 | 8 | 1.00 | 1.9 | 2.1 | 1.9 | 11 | 1.90 |
| US500 | 0.5 | 0.5 | 0.5 | 0.5 | 9 | 1.00 | 0.4 | 0.4 | 0.4 | 8 | 0.80 |
| USDCAD | 3e-05 | 2e-05 | 3e-05 | 2e-05 | 10 | 0.67 | 2e-05 | 3e-05 | 2e-05 | 9 | 0.67 |
| USDCHF | 3e-05 | 1e-05 | 1e-05 | 1e-05 | 10 | 0.33 | 2e-05 | 3e-05 | 2e-05 | 9 | 0.67 |
| USDJPY | 0.003 | 0.001 | 0.002 | 0.001 | 10 | 0.33 | 0.002 | 0.004 | 0.002 | 9 | 0.67 |
| XAGUSD | 0.025 | 0.01 | 0.015 | 0.01 | 9 | 0.40 | 0.03 | 0.03 | 0.03 | 9 | 1.20 |
| XAUUSD | 0.15 | 0.09 | 0.12 | 0.09 | 9 | 0.60 | 0.12 | 0.15 | 0.12 | 8 | 0.80 |
| XNGUSD | 0.015 | 0.005 | 0.005 | 0.005 | 8 | 0.33 | - | - | - | - | - |
| XRPUSD | 0.005 | 0.0003 | 0.0005 | 0.0003 | 11 | 0.06 | 0.005 | 0.005 | 0.005 | 11 | 1.00 |
| XTIUSD | 0.03 | 0.02 | 0.02 | 0.02 | 8 | 0.67 | 0.024 | 0.024 | 0.024 | 10 | 0.80 |
