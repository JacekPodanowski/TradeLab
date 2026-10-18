# JOB execution-index-orb-v2 | execution | index_orb@v2 | 2026-10-18 07:07 UTC | 27 runs in 202s
Q: Does index_orb@v2 (NAS100 M5, cost-fragile: A-25) pay less with a limit at the signal price than with its market entry?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
execution: each variant is the version with every entry a limit at the signal price (`limit <k>t <n>b <then>`: k points better than the market order would pay, waiting n bars, then a market order or no trade); a touch is no fill. Its trades pair with the version's by signal: `saved` = the R a trade saved on the signals both traded, `missed` = the version's R on the signals the variant never traded. Every variant is counted for the evolver's FDR (8 here); a winner becomes a version only by the better-version switch (results/EXECUTION.md).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| index_orb@v2 | base | 3Y | 508 | +65.9 | +0.130 ±0.157 | +1.36 | screen ✓ |
| index_orb@v2 | base | 5Y | 860 | +132.2 | +0.154 ±0.123 | +2.06 | screen ✓ |
| index_orb@v2 | base | 10Y | 1676 | +259.9 | +0.155 ±0.091 | +2.81 | screen ✓ |
| index_orb@v2 | limit 0t 1b market | 3Y | 508 | +62.9 | +0.124 ±0.159 | +1.28 | screen ✓ |
| index_orb@v2 | limit 0t 1b market | 5Y | 860 | +120.2 | +0.140 ±0.124 | +1.86 | screen ✓ |
| index_orb@v2 | limit 0t 1b market | 10Y | 1676 | +210.6 | +0.126 ±0.091 | +2.28 | screen ✓ |
| index_orb@v2 | limit 0t 1b skip | 3Y | 487 | +62.9 | +0.129 ±0.165 | +1.29 | screen ✓ |
| index_orb@v2 | limit 0t 1b skip | 5Y | 816 | +118.2 | +0.145 ±0.129 | +1.84 | screen ✓ |
| index_orb@v2 | limit 0t 1b skip | 10Y | 1556 | +203.5 | +0.131 ±0.096 | +2.23 | screen ✓ |
| index_orb@v2 | limit 0t 3b market | 3Y | 508 | +65.2 | +0.128 ±0.160 | +1.32 | screen ✓ |
| index_orb@v2 | limit 0t 3b market | 5Y | 860 | +122.2 | +0.142 ±0.124 | +1.88 | screen ✓ |
| index_orb@v2 | limit 0t 3b market | 10Y | 1676 | +197.1 | +0.118 ±0.091 | +2.14 | screen ✓ |
| index_orb@v2 | limit 0t 3b skip | 3Y | 494 | +69.8 | +0.141 ±0.164 | +1.42 | screen ✓ |
| index_orb@v2 | limit 0t 3b skip | 5Y | 829 | +130.4 | +0.157 ±0.128 | +2.01 | screen ✓ |
| index_orb@v2 | limit 0t 3b skip | 10Y | 1596 | +197.1 | +0.123 ±0.095 | +2.15 | screen ✓ |
| index_orb@v2 | limit 2t 1b market | 3Y | 508 | +65.5 | +0.129 ±0.160 | +1.33 | screen ✓ |
| index_orb@v2 | limit 2t 1b market | 5Y | 860 | +123.4 | +0.143 ±0.124 | +1.90 | screen ✓ |
| index_orb@v2 | limit 2t 1b market | 10Y | 1676 | +207.0 | +0.123 ±0.091 | +2.23 | screen ✓ |
| index_orb@v2 | limit 2t 1b skip | 3Y | 487 | +65.5 | +0.135 ±0.165 | +1.34 | screen ✓ |
| index_orb@v2 | limit 2t 1b skip | 5Y | 812 | +123.6 | +0.152 ±0.130 | +1.92 | screen ✓ |
| index_orb@v2 | limit 2t 1b skip | 10Y | 1526 | +205.4 | +0.135 ±0.098 | +2.25 | screen ✓ |
| index_orb@v2 | limit 2t 3b market | 3Y | 508 | +67.9 | +0.134 ±0.161 | +1.37 | screen ✓ |
| index_orb@v2 | limit 2t 3b market | 5Y | 860 | +125.6 | +0.146 ±0.125 | +1.92 | screen ✓ |
| index_orb@v2 | limit 2t 3b market | 10Y | 1676 | +193.9 | +0.116 ±0.091 | +2.09 | screen ✓ |
| index_orb@v2 | limit 2t 3b skip | 3Y | 494 | +72.5 | +0.147 ±0.165 | +1.46 | screen ✓ |
| index_orb@v2 | limit 2t 3b skip | 5Y | 826 | +135.0 | +0.163 ±0.130 | +2.07 | screen ✓ |
| index_orb@v2 | limit 2t 3b skip | 10Y | 1578 | +193.0 | +0.122 ±0.096 | +2.10 | screen ✓ |

## Execution: each limit entry against the version's own (tracks pooled)
| strategy | variant | period | paired | saved R/tr ±90% | missed | missed mean R ±90% | extra | limits filled / to market / missed | score vs base |
|---|---|---|---|---|---|---|---|---|---|
| index_orb@v2 | limit 0t 1b market | 3Y | 508 | -0.006 ±0.017 | 0 | - | 0 | 487 / 21 / 0 | -0.08 |
| index_orb@v2 | limit 0t 1b market | 5Y | 860 | -0.014 ±0.015 | 0 | - | 0 | 816 / 44 / 0 | -0.20 |
| index_orb@v2 | limit 0t 1b market | 10Y | 1676 | -0.029 ±0.016 | 0 | - | 0 | 1555 / 121 / 0 | -0.53 |
| index_orb@v2 | limit 0t 1b skip | 3Y | 487 | +0.021 ±0.007 | 21 | +0.619 ±0.759 | 0 | 487 / 0 / 21 | -0.07 |
| index_orb@v2 | limit 0t 1b skip | 5Y | 816 | +0.020 ±0.006 | 44 | +0.690 ±0.506 | 0 | 816 / 0 / 44 | -0.22 |
| index_orb@v2 | limit 0t 1b skip | 10Y | 1555 | +0.029 ±0.005 | 121 | +0.831 ±0.355 | 1 | 1556 / 0 / 121 | -0.58 |
| index_orb@v2 | limit 0t 3b market | 3Y | 508 | -0.001 ±0.017 | 0 | - | 0 | 494 / 14 / 0 | -0.04 |
| index_orb@v2 | limit 0t 3b market | 5Y | 860 | -0.012 ±0.016 | 0 | - | 0 | 829 / 31 / 0 | -0.18 |
| index_orb@v2 | limit 0t 3b market | 10Y | 1676 | -0.037 ±0.019 | 0 | - | 0 | 1595 / 81 / 0 | -0.67 |
| index_orb@v2 | limit 0t 3b skip | 3Y | 494 | +0.021 ±0.007 | 14 | +0.474 ±0.805 | 0 | 494 / 0 / 14 | +0.06 |
| index_orb@v2 | limit 0t 3b skip | 5Y | 829 | +0.021 ±0.006 | 31 | +0.613 ±0.567 | 0 | 829 / 0 / 31 | -0.05 |
| index_orb@v2 | limit 0t 3b skip | 10Y | 1595 | +0.029 ±0.005 | 81 | +1.337 ±0.460 | 1 | 1596 / 0 / 81 | -0.66 |
| index_orb@v2 | limit 2t 1b market | 3Y | 508 | -0.001 ±0.017 | 0 | - | 0 | 487 / 21 / 0 | -0.03 |
| index_orb@v2 | limit 2t 1b market | 5Y | 860 | -0.010 ±0.015 | 0 | - | 0 | 812 / 48 / 0 | -0.16 |
| index_orb@v2 | limit 2t 1b market | 10Y | 1676 | -0.032 ±0.018 | 0 | - | 0 | 1525 / 151 / 0 | -0.58 |
| index_orb@v2 | limit 2t 1b skip | 3Y | 487 | +0.026 ±0.007 | 21 | +0.619 ±0.759 | 0 | 487 / 0 / 21 | -0.02 |
| index_orb@v2 | limit 2t 1b skip | 5Y | 812 | +0.026 ±0.007 | 48 | +0.614 ±0.477 | 0 | 812 / 0 / 48 | -0.14 |
| index_orb@v2 | limit 2t 1b skip | 10Y | 1525 | +0.039 ±0.007 | 151 | +0.746 ±0.314 | 1 | 1526 / 0 / 151 | -0.56 |
| index_orb@v2 | limit 2t 3b market | 3Y | 508 | +0.004 ±0.017 | 0 | - | 0 | 494 / 14 / 0 | +0.01 |
| index_orb@v2 | limit 2t 3b market | 5Y | 860 | -0.008 ±0.017 | 0 | - | 0 | 826 / 34 / 0 | -0.14 |
| index_orb@v2 | limit 2t 3b market | 10Y | 1676 | -0.039 ±0.020 | 0 | - | 0 | 1577 / 99 / 0 | -0.72 |
| index_orb@v2 | limit 2t 3b skip | 3Y | 494 | +0.027 ±0.007 | 14 | +0.474 ±0.805 | 0 | 494 / 0 / 14 | +0.10 |
| index_orb@v2 | limit 2t 3b skip | 5Y | 826 | +0.026 ±0.007 | 34 | +0.564 ±0.533 | 0 | 826 / 0 / 34 | +0.01 |
| index_orb@v2 | limit 2t 3b skip | 10Y | 1577 | +0.039 ±0.006 | 99 | +1.282 ±0.416 | 1 | 1578 / 0 / 99 | -0.71 |

best for index_orb@v2: none: no limit entry beats the version's own in every period

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v2 | base | NAS100 | M5 | 3Y | 508 | +65.9 | +0.130 ±0.157 | 1.183 | 23.5 |  |
| index_orb@v2 | base | NAS100 | M5 | 5Y | 860 | +132.2 | +0.154 ±0.123 | 1.214 | 26.1 |  |
| index_orb@v2 | base | NAS100 | M5 | 10Y | 1676 | +259.9 | +0.155 ±0.091 | 1.213 | 47.2 |  |
| index_orb@v2 | limit 0t 1b market | NAS100 | M5 | 3Y | 508 | +62.9 | +0.124 ±0.159 | 1.174 | 22.9 |  |
| index_orb@v2 | limit 0t 1b market | NAS100 | M5 | 5Y | 860 | +120.2 | +0.140 ±0.124 | 1.195 | 26.6 |  |
| index_orb@v2 | limit 0t 1b market | NAS100 | M5 | 10Y | 1676 | +210.6 | +0.126 ±0.091 | 1.173 | 52.8 |  |
| index_orb@v2 | limit 0t 1b skip | NAS100 | M5 | 3Y | 487 | +62.9 | +0.129 ±0.165 | 1.18 | 19.9 |  |
| index_orb@v2 | limit 0t 1b skip | NAS100 | M5 | 5Y | 816 | +118.2 | +0.145 ±0.129 | 1.199 | 26.3 |  |
| index_orb@v2 | limit 0t 1b skip | NAS100 | M5 | 10Y | 1556 | +203.5 | +0.131 ±0.096 | 1.176 | 54.1 |  |
| index_orb@v2 | limit 0t 3b market | NAS100 | M5 | 3Y | 508 | +65.2 | +0.128 ±0.160 | 1.181 | 22.9 |  |
| index_orb@v2 | limit 0t 3b market | NAS100 | M5 | 5Y | 860 | +122.2 | +0.142 ±0.124 | 1.198 | 26.1 |  |
| index_orb@v2 | limit 0t 3b market | NAS100 | M5 | 10Y | 1676 | +197.1 | +0.118 ±0.091 | 1.161 | 55.9 |  |
| index_orb@v2 | limit 0t 3b skip | NAS100 | M5 | 3Y | 494 | +69.8 | +0.141 ±0.164 | 1.198 | 20.9 |  |
| index_orb@v2 | limit 0t 3b skip | NAS100 | M5 | 5Y | 829 | +130.4 | +0.157 ±0.128 | 1.217 | 26.1 |  |
| index_orb@v2 | limit 0t 3b skip | NAS100 | M5 | 10Y | 1596 | +197.1 | +0.123 ±0.095 | 1.166 | 54.1 |  |
| index_orb@v2 | limit 2t 1b market | NAS100 | M5 | 3Y | 508 | +65.5 | +0.129 ±0.160 | 1.182 | 22.8 |  |
| index_orb@v2 | limit 2t 1b market | NAS100 | M5 | 5Y | 860 | +123.4 | +0.143 ±0.124 | 1.2 | 26.0 |  |
| index_orb@v2 | limit 2t 1b market | NAS100 | M5 | 10Y | 1676 | +207.0 | +0.123 ±0.091 | 1.17 | 54.6 |  |
| index_orb@v2 | limit 2t 1b skip | NAS100 | M5 | 3Y | 487 | +65.5 | +0.135 ±0.165 | 1.188 | 19.8 |  |
| index_orb@v2 | limit 2t 1b skip | NAS100 | M5 | 5Y | 812 | +123.6 | +0.152 ±0.130 | 1.209 | 25.8 |  |
| index_orb@v2 | limit 2t 1b skip | NAS100 | M5 | 10Y | 1526 | +205.4 | +0.135 ±0.098 | 1.18 | 56.9 |  |
| index_orb@v2 | limit 2t 3b market | NAS100 | M5 | 3Y | 508 | +67.9 | +0.134 ±0.161 | 1.188 | 22.8 |  |
| index_orb@v2 | limit 2t 3b market | NAS100 | M5 | 5Y | 860 | +125.6 | +0.146 ±0.125 | 1.204 | 25.5 |  |
| index_orb@v2 | limit 2t 3b market | NAS100 | M5 | 10Y | 1676 | +193.9 | +0.116 ±0.091 | 1.159 | 57.1 |  |
| index_orb@v2 | limit 2t 3b skip | NAS100 | M5 | 3Y | 494 | +72.5 | +0.147 ±0.165 | 1.205 | 20.8 |  |
| index_orb@v2 | limit 2t 3b skip | NAS100 | M5 | 5Y | 826 | +135.0 | +0.163 ±0.130 | 1.225 | 25.6 |  |
| index_orb@v2 | limit 2t 3b skip | NAS100 | M5 | 10Y | 1578 | +193.0 | +0.122 ±0.096 | 1.164 | 56.9 |  |
