# JOB auto-regime-xauusd_forecast_to_fill-v1 | filter | xauusd_forecast_to_fill@v1 | 2026-10-23 00:33 UTC | 18 runs in 155s
Q: Does xauusd_forecast_to_fill@v1 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xauusd_forecast_to_fill@v1 | base | 5Y | 454 | +39.3 | +0.087 ±0.088 | +1.65 | screen ✓ |
| xauusd_forecast_to_fill@v1 | base | 10Y | 835 | +32.0 | +0.038 ±0.066 | +0.97 | screen ✓ |
| xauusd_forecast_to_fill@v1 | +vol_calm | 5Y | 158 | +11.7 | +0.074 ±0.169 | +0.72 |  |
| xauusd_forecast_to_fill@v1 | +vol_calm | 10Y | 276 | +32.7 | +0.119 ±0.142 | +1.38 | screen ✓ |
| xauusd_forecast_to_fill@v1 | -vol_calm | 5Y | 393 | +41.7 | +0.106 ±0.093 | +1.90 | screen ✓ |
| xauusd_forecast_to_fill@v1 | -vol_calm | 10Y | 671 | +14.2 | +0.021 ±0.071 | +0.50 |  |
| xauusd_forecast_to_fill@v1 | +vol_expanding | 5Y | 172 | +23.3 | +0.136 ±0.140 | +1.64 | screen ✓ |
| xauusd_forecast_to_fill@v1 | +vol_expanding | 10Y | 299 | +13.7 | +0.046 ±0.103 | +0.76 |  |
| xauusd_forecast_to_fill@v1 | -vol_expanding | 5Y | 362 | +20.8 | +0.057 ±0.100 | +0.95 | screen ✓ |
| xauusd_forecast_to_fill@v1 | -vol_expanding | 10Y | 618 | +22.7 | +0.037 ±0.080 | +0.76 |  |
| xauusd_forecast_to_fill@v1 | +d1_uptrend | 5Y | 430 | +30.6 | +0.071 ±0.090 | +1.32 | screen ✓ |
| xauusd_forecast_to_fill@v1 | +d1_uptrend | 10Y | 704 | +27.5 | +0.039 ±0.074 | +0.89 | screen ✓ |
| xauusd_forecast_to_fill@v1 | -d1_uptrend | 5Y | 40 | +6.3 | +0.158 ±0.271 | +0.97 | n<100 screen ✓ |
| xauusd_forecast_to_fill@v1 | -d1_uptrend | 10Y | 93 | +3.5 | +0.038 ±0.164 | +0.38 | n<100 |
| xauusd_forecast_to_fill@v1 | +d1_mom12_with | 5Y | 403 | +36.8 | +0.091 ±0.096 | +1.59 | screen ✓ |
| xauusd_forecast_to_fill@v1 | +d1_mom12_with | 10Y | 622 | +39.7 | +0.064 ±0.081 | +1.33 | screen ✓ |
| xauusd_forecast_to_fill@v1 | -d1_mom12_with | 5Y | 58 | -2.5 | -0.042 ±0.182 | -0.41 | n<100 |
| xauusd_forecast_to_fill@v1 | -d1_mom12_with | 10Y | 153 | -16.3 | -0.106 ±0.120 | -1.45 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_forecast_to_fill@v1 | base | XAUUSD | H4 | 5Y | 454 | +39.3 | +0.087 ±0.088 | 1.243 | 18.7 |  |
| xauusd_forecast_to_fill@v1 | base | XAUUSD | H4 | 10Y | 835 | +32.0 | +0.038 ±0.066 | 1.101 | 35.6 |  |
| xauusd_forecast_to_fill@v1 | +vol_calm | XAUUSD | H4 | 5Y | 158 | +11.7 | +0.074 ±0.169 | 1.202 | 17.5 |  |
| xauusd_forecast_to_fill@v1 | +vol_calm | XAUUSD | H4 | 10Y | 276 | +32.7 | +0.119 ±0.142 | 1.32 | 18.7 |  |
| xauusd_forecast_to_fill@v1 | -vol_calm | XAUUSD | H4 | 5Y | 393 | +41.7 | +0.106 ±0.093 | 1.305 | 12.9 |  |
| xauusd_forecast_to_fill@v1 | -vol_calm | XAUUSD | H4 | 10Y | 671 | +14.2 | +0.021 ±0.071 | 1.055 | 37.8 |  |
| xauusd_forecast_to_fill@v1 | +vol_expanding | XAUUSD | H4 | 5Y | 172 | +23.3 | +0.136 ±0.140 | 1.398 | 6.5 |  |
| xauusd_forecast_to_fill@v1 | +vol_expanding | XAUUSD | H4 | 10Y | 299 | +13.7 | +0.046 ±0.103 | 1.119 | 11.2 |  |
| xauusd_forecast_to_fill@v1 | -vol_expanding | XAUUSD | H4 | 5Y | 362 | +20.8 | +0.057 ±0.100 | 1.156 | 23.4 |  |
| xauusd_forecast_to_fill@v1 | -vol_expanding | XAUUSD | H4 | 10Y | 618 | +22.7 | +0.037 ±0.080 | 1.096 | 25.9 |  |
| xauusd_forecast_to_fill@v1 | +d1_uptrend | XAUUSD | H4 | 5Y | 430 | +30.6 | +0.071 ±0.090 | 1.197 | 24.6 |  |
| xauusd_forecast_to_fill@v1 | +d1_uptrend | XAUUSD | H4 | 10Y | 704 | +27.5 | +0.039 ±0.074 | 1.102 | 33.1 |  |
| xauusd_forecast_to_fill@v1 | -d1_uptrend | XAUUSD | H4 | 5Y | 40 | +6.3 | +0.158 ±0.271 | 1.504 | 4.2 | n<100 |
| xauusd_forecast_to_fill@v1 | -d1_uptrend | XAUUSD | H4 | 10Y | 93 | +3.5 | +0.038 ±0.164 | 1.105 | 6.0 | n<100 |
| xauusd_forecast_to_fill@v1 | +d1_mom12_with | XAUUSD | H4 | 5Y | 403 | +36.8 | +0.091 ±0.096 | 1.252 | 21.1 |  |
| xauusd_forecast_to_fill@v1 | +d1_mom12_with | XAUUSD | H4 | 10Y | 622 | +39.7 | +0.064 ±0.081 | 1.168 | 26.9 |  |
| xauusd_forecast_to_fill@v1 | -d1_mom12_with | XAUUSD | H4 | 5Y | 58 | -2.5 | -0.042 ±0.182 | 0.877 | 7.7 | n<100 |
| xauusd_forecast_to_fill@v1 | -d1_mom12_with | XAUUSD | H4 | 10Y | 153 | -16.3 | -0.106 ±0.120 | 0.734 | 22.7 |  |
