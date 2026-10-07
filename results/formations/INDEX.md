# Formations: the Formationer's verdicts

needs_more_data 11

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [trend_crash_rebound](trend_crash_rebound.md) | needs_more_data | 71 | +0.089 R | [-0.091, +0.268] | - | - | 71 events < 100 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 84 | +0.083 R | [-0.090, +0.255] | - | - | 84 events < 100 |
| [d1_level_break_h4](d1_level_break_h4.md) | needs_more_data | 665 | +0.082 R | [-0.009, +0.173] | 0.4045 | -0.007R | inconclusive: excess +0.08 R, q 0.405; as a trade -0.01R after costs on 1368 |
| [btc_20d_momentum](btc_20d_momentum.md) | needs_more_data | 260 | +0.080 R | [-0.017, +0.177] | 0.4499 | -0.076R | inconclusive: excess +0.08 R, q 0.450; as a trade -0.08R after costs on 365 |
| [pwh_pwl_sweep_reversal_eurusd](pwh_pwl_sweep_reversal_eurusd.md) | needs_more_data | 619 | +0.071 R | [-0.009, +0.152] | 0.4031 | -0.036R | inconclusive: excess +0.07 R, q 0.403; as a trade -0.04R after costs on 1201 |
| [pwh_pwl_sweep_reversal_eurusd_wide](pwh_pwl_sweep_reversal_eurusd_wide.md) | needs_more_data | 1003 | +0.068 R | [+0.002, +0.133] | 0.3481 | -0.034R | inconclusive: excess +0.07 R, q 0.348; as a trade -0.03R after costs on 1773 |
| [nas100_turn_of_month](nas100_turn_of_month.md) | needs_more_data | 108 | +0.062 R | [-0.036, +0.161] | 0.6537 | +0.039R | inconclusive: excess +0.06 R, q 0.654; as a trade +0.04R after costs on 109 |
| [btc_20d_momentum_wide](btc_20d_momentum_wide.md) | needs_more_data | - | - | - | - | - | TraderError: HTTP 503: BLOCKED_PAYLOAD_TYPE: You are being rate limited |
| [d1_level_break_h4_wide](d1_level_break_h4_wide.md) | needs_more_data | - | - | - | - | - | TraderUnreachable: http://host.docker.internal:8787: Remote end closed connection without response |
| [nas100_turn_of_month_wide](nas100_turn_of_month_wide.md) | needs_more_data | - | - | - | - | - | TraderError: HTTP 503: BLOCKED_PAYLOAD_TYPE: You are being rate limited |
| [xauusd_us_to_asia_continuation](xauusd_us_to_asia_continuation.md) | needs_more_data | - | - | - | - | - | TraderError: HTTP 503: BLOCKED_PAYLOAD_TYPE: You are being rate limited |
