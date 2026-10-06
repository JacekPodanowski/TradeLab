# JOB orb-research-filters | filter | index_orb@v1, nas100_orb30_break@v1 | 2026-10-06 16:54 UTC | 44 runs in 947s
Q: Do index_orb and nas100_orb30_break do better on narrow-CPR days, beyond yesterday's high/low or first 5-minute bar, on an 'easier' open, or in the daily EMA trend?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v1 | base | 5Y | 868 | +125.2 | +0.144 ±0.122 | screen ✓ |
| index_orb@v1 | base | 10Y | 1687 | +252.5 | +0.150 ±0.090 | screen ✓ |
| index_orb@v1 | +cpr_narrow | 5Y | 378 | +26.3 | +0.069 ±0.175 |  |
| index_orb@v1 | +cpr_narrow | 10Y | 750 | +46.3 | +0.062 ±0.125 |  |
| index_orb@v1 | -cpr_narrow | 5Y | 483 | +88.1 | +0.182 ±0.168 | screen ✓ |
| index_orb@v1 | -cpr_narrow | 10Y | 932 | +201.6 | +0.216 ±0.128 | screen ✓ |
| index_orb@v1 | +pd_cleared | 5Y | 275 | +57.6 | +0.209 ±0.204 | screen ✓ |
| index_orb@v1 | +pd_cleared | 10Y | 530 | +103.1 | +0.194 ±0.152 | screen ✓ |
| index_orb@v1 | -pd_cleared | 5Y | 586 | +56.8 | +0.097 ±0.151 | screen ✓ |
| index_orb@v1 | -pd_cleared | 10Y | 1152 | +144.8 | +0.126 ±0.112 | screen ✓ |
| index_orb@v1 | +easier_day | 5Y | 446 | +78.4 | +0.176 ±0.180 | screen ✓ |
| index_orb@v1 | +easier_day | 10Y | 877 | +127.7 | +0.146 ±0.129 | screen ✓ |
| index_orb@v1 | -easier_day | 5Y | 415 | +36.0 | +0.087 ±0.163 | screen ✓ |
| index_orb@v1 | -easier_day | 10Y | 805 | +120.2 | +0.149 ±0.126 | screen ✓ |
| index_orb@v1 | +trend_d1_ema | 5Y | 366 | +32.4 | +0.088 ±0.183 |  |
| index_orb@v1 | +trend_d1_ema | 10Y | 818 | +113.1 | +0.138 ±0.124 | screen ✓ |
| index_orb@v1 | -trend_d1_ema | 5Y | 359 | +43.9 | +0.122 ±0.190 | screen ✓ |
| index_orb@v1 | -trend_d1_ema | 10Y | 743 | +132.0 | +0.178 ±0.144 | screen ✓ |
| index_orb@v1 | +prev_orb | 5Y | 435 | +38.5 | +0.088 ±0.161 | screen ✓ |
| index_orb@v1 | +prev_orb | 10Y | 855 | +117.7 | +0.138 ±0.122 | screen ✓ |
| index_orb@v1 | -prev_orb | 5Y | 426 | +75.9 | +0.178 ±0.183 | screen ✓ |
| index_orb@v1 | -prev_orb | 10Y | 827 | +130.2 | +0.157 ±0.134 | screen ✓ |
| nas100_orb30_break@v1 | base | 5Y | 1155 | +71.5 | +0.062 ±0.061 | screen ✓ |
| nas100_orb30_break@v1 | base | 10Y | 2276 | -62.0 | -0.027 ±0.043 |  |
| nas100_orb30_break@v1 | +cpr_narrow | 5Y | 499 | +8.3 | +0.017 ±0.091 |  |
| nas100_orb30_break@v1 | +cpr_narrow | 10Y | 997 | -7.0 | -0.007 ±0.064 |  |
| nas100_orb30_break@v1 | -cpr_narrow | 5Y | 645 | +58.6 | +0.091 ±0.083 | screen ✓ |
| nas100_orb30_break@v1 | -cpr_narrow | 10Y | 1264 | -48.1 | -0.038 ±0.058 |  |
| nas100_orb30_break@v1 | +pd_cleared | 5Y | 536 | +23.3 | +0.043 ±0.088 |  |
| nas100_orb30_break@v1 | +pd_cleared | 10Y | 1028 | -8.6 | -0.008 ±0.063 |  |
| nas100_orb30_break@v1 | -pd_cleared | 5Y | 709 | +30.1 | +0.042 ±0.078 | screen ✓ |
| nas100_orb30_break@v1 | -pd_cleared | 10Y | 1434 | -83.9 | -0.058 ±0.054 |  |
| nas100_orb30_break@v1 | +easier_day | 5Y | 646 | +23.1 | +0.036 ±0.081 |  |
| nas100_orb30_break@v1 | +easier_day | 10Y | 1280 | -71.1 | -0.056 ±0.056 |  |
| nas100_orb30_break@v1 | -easier_day | 5Y | 631 | +32.5 | +0.051 ±0.083 | screen ✓ |
| nas100_orb30_break@v1 | -easier_day | 10Y | 1250 | -13.6 | -0.011 ±0.058 |  |
| nas100_orb30_break@v1 | +trend_d1_ema | 5Y | 557 | +23.9 | +0.043 ±0.086 |  |
| nas100_orb30_break@v1 | +trend_d1_ema | 10Y | 1238 | -8.5 | -0.007 ±0.056 |  |
| nas100_orb30_break@v1 | -trend_d1_ema | 5Y | 542 | -0.0 | -0.000 ±0.090 |  |
| nas100_orb30_break@v1 | -trend_d1_ema | 10Y | 1113 | -33.6 | -0.030 ±0.063 |  |
| nas100_orb30_break@v1 | +prev_orb | 5Y | 750 | +59.1 | +0.079 ±0.075 | screen ✓ |
| nas100_orb30_break@v1 | +prev_orb | 10Y | 1497 | +14.8 | +0.010 ±0.052 |  |
| nas100_orb30_break@v1 | -prev_orb | 5Y | 526 | +5.1 | +0.010 ±0.091 |  |
| nas100_orb30_break@v1 | -prev_orb | 10Y | 1026 | -88.1 | -0.086 ±0.064 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v1 | base | NAS100 | M5 | 5Y | 868 | +125.2 | +0.144 ±0.122 | 1.201 | 26.1 |  |
| index_orb@v1 | base | NAS100 | M5 | 10Y | 1687 | +252.5 | +0.150 ±0.090 | 1.206 | 47.2 |  |
| index_orb@v1 | +cpr_narrow | NAS100 | M5 | 5Y | 378 | +26.3 | +0.069 ±0.175 | 1.096 | 38.6 |  |
| index_orb@v1 | +cpr_narrow | NAS100 | M5 | 10Y | 750 | +46.3 | +0.062 ±0.125 | 1.085 | 62.8 |  |
| index_orb@v1 | -cpr_narrow | NAS100 | M5 | 5Y | 483 | +88.1 | +0.182 ±0.168 | 1.255 | 21.0 |  |
| index_orb@v1 | -cpr_narrow | NAS100 | M5 | 10Y | 932 | +201.6 | +0.216 ±0.128 | 1.297 | 24.4 |  |
| index_orb@v1 | +pd_cleared | NAS100 | M5 | 5Y | 275 | +57.6 | +0.209 ±0.204 | 1.308 | 20.8 |  |
| index_orb@v1 | +pd_cleared | NAS100 | M5 | 10Y | 530 | +103.1 | +0.194 ±0.152 | 1.282 | 26.7 |  |
| index_orb@v1 | -pd_cleared | NAS100 | M5 | 5Y | 586 | +56.8 | +0.097 ±0.151 | 1.131 | 30.7 |  |
| index_orb@v1 | -pd_cleared | NAS100 | M5 | 10Y | 1152 | +144.8 | +0.126 ±0.112 | 1.169 | 39.3 |  |
| index_orb@v1 | +easier_day | NAS100 | M5 | 5Y | 446 | +78.4 | +0.176 ±0.180 | 1.246 | 38.8 |  |
| index_orb@v1 | +easier_day | NAS100 | M5 | 10Y | 877 | +127.7 | +0.146 ±0.129 | 1.199 | 38.8 |  |
| index_orb@v1 | -easier_day | NAS100 | M5 | 5Y | 415 | +36.0 | +0.087 ±0.163 | 1.12 | 28.1 |  |
| index_orb@v1 | -easier_day | NAS100 | M5 | 10Y | 805 | +120.2 | +0.149 ±0.126 | 1.207 | 39.8 |  |
| index_orb@v1 | +trend_d1_ema | NAS100 | M5 | 5Y | 366 | +32.4 | +0.088 ±0.183 | 1.122 | 18.2 |  |
| index_orb@v1 | +trend_d1_ema | NAS100 | M5 | 10Y | 818 | +113.1 | +0.138 ±0.124 | 1.193 | 26.9 |  |
| index_orb@v1 | -trend_d1_ema | NAS100 | M5 | 5Y | 359 | +43.9 | +0.122 ±0.190 | 1.169 | 35.8 |  |
| index_orb@v1 | -trend_d1_ema | NAS100 | M5 | 10Y | 743 | +132.0 | +0.178 ±0.144 | 1.241 | 35.8 |  |
| index_orb@v1 | +prev_orb | NAS100 | M5 | 5Y | 435 | +38.5 | +0.088 ±0.161 | 1.122 | 26.6 |  |
| index_orb@v1 | +prev_orb | NAS100 | M5 | 10Y | 855 | +117.7 | +0.138 ±0.122 | 1.191 | 26.6 |  |
| index_orb@v1 | -prev_orb | NAS100 | M5 | 5Y | 426 | +75.9 | +0.178 ±0.183 | 1.249 | 21.6 |  |
| index_orb@v1 | -prev_orb | NAS100 | M5 | 10Y | 827 | +130.2 | +0.157 ±0.134 | 1.215 | 53.9 |  |
| nas100_orb30_break@v1 | base | NAS100 | M5 | 5Y | 1155 | +71.5 | +0.062 ±0.061 | 1.113 | 17.0 |  |
| nas100_orb30_break@v1 | base | NAS100 | M5 | 10Y | 2276 | -62.0 | -0.027 ±0.043 | 0.953 | 136.3 |  |
| nas100_orb30_break@v1 | +cpr_narrow | NAS100 | M5 | 5Y | 499 | +8.3 | +0.017 ±0.091 | 1.03 | 20.9 |  |
| nas100_orb30_break@v1 | +cpr_narrow | NAS100 | M5 | 10Y | 997 | -7.0 | -0.007 ±0.064 | 0.988 | 34.1 |  |
| nas100_orb30_break@v1 | -cpr_narrow | NAS100 | M5 | 5Y | 645 | +58.6 | +0.091 ±0.083 | 1.166 | 23.4 |  |
| nas100_orb30_break@v1 | -cpr_narrow | NAS100 | M5 | 10Y | 1264 | -48.1 | -0.038 ±0.058 | 0.936 | 114.2 |  |
| nas100_orb30_break@v1 | +pd_cleared | NAS100 | M5 | 5Y | 536 | +23.3 | +0.043 ±0.088 | 1.08 | 15.0 |  |
| nas100_orb30_break@v1 | +pd_cleared | NAS100 | M5 | 10Y | 1028 | -8.6 | -0.008 ±0.063 | 0.985 | 41.5 |  |
| nas100_orb30_break@v1 | -pd_cleared | NAS100 | M5 | 5Y | 709 | +30.1 | +0.042 ±0.078 | 1.076 | 22.7 |  |
| nas100_orb30_break@v1 | -pd_cleared | NAS100 | M5 | 10Y | 1434 | -83.9 | -0.058 ±0.054 | 0.903 | 120.5 |  |
| nas100_orb30_break@v1 | +easier_day | NAS100 | M5 | 5Y | 646 | +23.1 | +0.036 ±0.081 | 1.064 | 25.7 |  |
| nas100_orb30_break@v1 | +easier_day | NAS100 | M5 | 10Y | 1280 | -71.1 | -0.056 ±0.056 | 0.906 | 99.6 |  |
| nas100_orb30_break@v1 | -easier_day | NAS100 | M5 | 5Y | 631 | +32.5 | +0.051 ±0.083 | 1.093 | 16.5 |  |
| nas100_orb30_break@v1 | -easier_day | NAS100 | M5 | 10Y | 1250 | -13.6 | -0.011 ±0.058 | 0.981 | 68.3 |  |
| nas100_orb30_break@v1 | +trend_d1_ema | NAS100 | M5 | 5Y | 557 | +23.9 | +0.043 ±0.086 | 1.079 | 14.5 |  |
| nas100_orb30_break@v1 | +trend_d1_ema | NAS100 | M5 | 10Y | 1238 | -8.5 | -0.007 ±0.056 | 0.988 | 57.1 |  |
| nas100_orb30_break@v1 | -trend_d1_ema | NAS100 | M5 | 5Y | 542 | -0.0 | -0.000 ±0.090 | 1.0 | 42.9 |  |
| nas100_orb30_break@v1 | -trend_d1_ema | NAS100 | M5 | 10Y | 1113 | -33.6 | -0.030 ±0.063 | 0.95 | 72.9 |  |
| nas100_orb30_break@v1 | +prev_orb | NAS100 | M5 | 5Y | 750 | +59.1 | +0.079 ±0.075 | 1.147 | 12.6 |  |
| nas100_orb30_break@v1 | +prev_orb | NAS100 | M5 | 10Y | 1497 | +14.8 | +0.010 ±0.052 | 1.018 | 68.1 |  |
| nas100_orb30_break@v1 | -prev_orb | NAS100 | M5 | 5Y | 526 | +5.1 | +0.010 ±0.091 | 1.017 | 32.1 |  |
| nas100_orb30_break@v1 | -prev_orb | NAS100 | M5 | 10Y | 1026 | -88.1 | -0.086 ±0.064 | 0.861 | 100.5 |  |
