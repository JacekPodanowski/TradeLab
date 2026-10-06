# JOB placebo-others | placebo | us_open_orb@v1, xtiusd_pit_orb@v1, london_breakout_au@v1, xauusd_asia_drift@v1 | 2026-10-06 15:20 UTC | 14 runs in 3316s
Q: Does each family's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| us_open_orb@v1 | base | 5Y | 1773 | -250.1 | -0.141 ±0.084 |  |
| us_open_orb@v1 | flip | 5Y | 1774 | -165.2 | -0.093 ±0.085 |  |
| xtiusd_pit_orb@v1 | base | 5Y | 721 | -167.2 | -0.232 ±0.119 |  |
| xtiusd_pit_orb@v1 | flip | 5Y | 721 | -221.0 | -0.307 ±0.111 |  |
| london_breakout_au@v1 | base | 5Y | 1057 | -99.3 | -0.094 ±0.060 |  |
| london_breakout_au@v1 | flip | 5Y | 1058 | -28.9 | -0.027 ±0.061 |  |
| xauusd_asia_drift@v1 | base | 5Y | 1286 | -10.1 | -0.008 ±0.053 |  |
| xauusd_asia_drift@v1 | flip | 5Y | 1286 | -191.9 | -0.149 ±0.050 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| us_open_orb@v1 | 5Y | 1773 (0 + 1 unpaired) | -0.141 | -0.093 | -0.118 | -0.051 | 0.734 | no better than a random direction |
| xtiusd_pit_orb@v1 | 5Y | 721 | -0.232 | -0.307 | -0.267 | -0.176 | 0.255 | no better than a random direction |
| london_breakout_au@v1 | 5Y | 1057 (0 + 1 unpaired) | -0.094 | -0.026 | -0.062 | -0.009 | 0.841 | no better than a random direction |
| xauusd_asia_drift@v1 | 5Y | 1286 | -0.008 | -0.149 | -0.080 | -0.034 | 0.006 | beats the placebo |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| us_open_orb@v1 | base | XAUUSD | M5 | 5Y | 641 | -47.2 | -0.074 ±0.144 | 0.909 | 99.4 |  |
| us_open_orb@v1 | base | XTIUSD | M5 | 5Y | 631 | -175.0 | -0.277 ±0.121 | 0.674 | 175.0 |  |
| us_open_orb@v1 | base | BTCUSD | M5 | 5Y | 501 | -27.9 | -0.056 ±0.178 | 0.934 | 70.9 |  |
| us_open_orb@v1 | flip | XAUUSD | M5 | 5Y | 642 | -72.7 | -0.113 ±0.131 | 0.858 | 118.3 |  |
| us_open_orb@v1 | flip | XTIUSD | M5 | 5Y | 631 | -99.8 | -0.158 ±0.139 | 0.813 | 146.0 |  |
| us_open_orb@v1 | flip | BTCUSD | M5 | 5Y | 501 | +7.2 | +0.014 ±0.179 | 1.018 | 42.5 |  |
| xtiusd_pit_orb@v1 | base | XTIUSD | M5 | 5Y | 721 | -167.2 | -0.232 ±0.119 | 0.726 | 201.2 |  |
| xtiusd_pit_orb@v1 | flip | XTIUSD | M5 | 5Y | 721 | -221.0 | -0.307 ±0.111 | 0.641 | 235.4 |  |
| london_breakout_au@v1 | base | XAUUSD | M5 | 5Y | 416 | -52.6 | -0.126 ±0.097 | 0.787 | 61.4 |  |
| london_breakout_au@v1 | base | XAUUSD | M15 | 5Y | 641 | -46.7 | -0.073 ±0.076 | 0.867 | 59.5 |  |
| london_breakout_au@v1 | flip | XAUUSD | M5 | 5Y | 417 | +4.5 | +0.011 ±0.101 | 1.02 | 35.4 |  |
| london_breakout_au@v1 | flip | XAUUSD | M15 | 5Y | 641 | -33.4 | -0.052 ±0.076 | 0.903 | 71.1 |  |
| xauusd_asia_drift@v1 | base | XAUUSD | M15 | 5Y | 1286 | -10.1 | -0.008 ±0.053 | 0.984 | 72.4 |  |
| xauusd_asia_drift@v1 | flip | XAUUSD | M15 | 5Y | 1286 | -191.9 | -0.149 ±0.050 | 0.723 | 196.1 |  |
