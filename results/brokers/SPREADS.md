# SPREADS · IC Markets and Pepperstone EU, measured · 2026-10-22 18:22 UTC
read: the last 14 days of the spread logger (T-136, src/tradelab/broker/spreads.py), one sample a minute from each broker's live prices, a quote older than 5 min (a closed market) left out. Spreads in price units, like config/costs.yaml; `good` = the median outside 17:00-18:59 New York (the rollover, what costs.yaml's `spread` means), `p90` its 90th percentile, `all` = every hour, `days` = UTC days with samples, `×costs` = good ÷ costs.yaml. Commission is not in a quote: compare it on the deals. Every hour: results/brokers/spreads.csv.

## Brokers
- icmarkets: connected
- pepperstone: connected; not watched: JP225 (SYMBOL_NOT_FOUND: pepperstone has no symbol 'JP225' (for JP225); fix config/brokers/pepperstone.yaml); XNGUSD (SYMBOL_NOT_FOUND: pepperstone has no symbol 'XNGUSD' (for XNGUSD); fix config/brokers/pepperstone.yaml)

## By symbol
| symbol | costs.yaml | icmarkets good | p90 | all | days | ×costs | pepperstone good | p90 | all | days | ×costs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AUDUSD | 2e-05 | 1e-05 | 1e-05 | 1e-05 | 1 | 0.50 | 1e-05 | 1e-05 | 1e-05 | 1 | 0.50 |
| BTCUSD | 20 | 5 | 5 | 5 | 1 | 0.25 | 15 | 15 | 15 | 1 | 0.75 |
| ETHUSD | 1.5 | 2.96 | 2.96 | 2.96 | 1 | 1.97 | 2 | 2 | 2 | 1 | 1.33 |
| EURJPY | 0.006 | 0.009 | 0.011 | 0.009 | 1 | 1.50 | 0.007 | 0.009 | 0.007 | 1 | 1.17 |
| EURUSD | 2e-05 | 1e-05 | 1e-05 | 1e-05 | 1 | 0.50 | 0 | 1e-05 | 0 | 1 | 0.00 |
| GBPJPY | 0.012 | 0.006 | 0.008 | 0.006 | 1 | 0.50 | 0.009 | 0.011 | 0.009 | 1 | 0.75 |
| GBPUSD | 4e-05 | 2e-05 | 3e-05 | 2e-05 | 1 | 0.50 | 2e-05 | 3e-05 | 2e-05 | 1 | 0.50 |
| GER40 | 1.2 | 0.5 | 0.8 | 0.5 | 1 | 0.42 | 0.9 | 0.9 | 0.9 | 1 | 0.75 |
| JP225 | 8 | 4 | 4 | 4 | 1 | 0.50 | - | - | - | - | - |
| NAS100 | 1 | 0.9 | 1 | 0.9 | 1 | 0.90 | 1.1 | 1.1 | 1.1 | 1 | 1.10 |
| NZDUSD | 3e-05 | 1e-05 | 5e-05 | 1e-05 | 1 | 0.33 | 2e-05 | 2e-05 | 2e-05 | 1 | 0.67 |
| SOLUSD | 0.5 | 0.132 | 0.142 | 0.132 | 1 | 0.26 | 0.4 | 0.42 | 0.4 | 1 | 0.80 |
| UK100 | 1 | 0.9 | 1 | 0.9 | 1 | 0.90 | 1.3 | 1.9 | 1.3 | 1 | 1.30 |
| US500 | 0.5 | 0.3 | 0.5 | 0.3 | 1 | 0.60 | 0.4 | 0.4 | 0.4 | 1 | 0.80 |
| USDCAD | 3e-05 | 2e-05 | 2e-05 | 2e-05 | 1 | 0.67 | 1e-05 | 2e-05 | 1e-05 | 1 | 0.33 |
| USDCHF | 3e-05 | 1e-05 | 1e-05 | 1e-05 | 1 | 0.33 | 1e-05 | 2e-05 | 1e-05 | 1 | 0.33 |
| USDJPY | 0.003 | 0.001 | 0.002 | 0.001 | 1 | 0.33 | 0.002 | 0.003 | 0.002 | 1 | 0.67 |
| XAGUSD | 0.025 | 0.009 | 0.015 | 0.009 | 1 | 0.36 | 0.03 | 0.03 | 0.03 | 1 | 1.20 |
| XAUUSD | 0.15 | 0.08 | 0.11 | 0.08 | 1 | 0.53 | 0.11 | 0.12 | 0.11 | 1 | 0.73 |
| XNGUSD | 0.015 | 0.005 | 0.005 | 0.005 | 1 | 0.33 | - | - | - | - | - |
| XRPUSD | 0.005 | 0.0003 | 0.0004 | 0.0003 | 1 | 0.06 | 0.005 | 0.005 | 0.005 | 1 | 1.00 |
| XTIUSD | 0.03 | 0.02 | 0.02 | 0.02 | 1 | 0.67 | 0.024 | 0.024 | 0.024 | 1 | 0.80 |
