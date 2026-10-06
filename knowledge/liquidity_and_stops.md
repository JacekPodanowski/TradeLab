# Liquidity and stops: where the orders sit

Why stops trigger where they do, and when liquidity is thin. The cascade that follows a triggered stop cluster is K-algo-005; spreads and slippage are in costs_and_execution.md.

### K-liquidity-002 · The previous day's high and low attract stops like round numbers
**Rule:** Traders commonly place stops just beyond the previous day's (and week's) high and low, so these levels behave like the round-number clusters: swept, then either reversed or cascaded.
**Applies to:** FX majors, XAUUSD, NAS100; M5-M15.
**Source:** our extension of Osler (2003/2005) to prior highs and lows (the papers study round numbers and technical levels generally); practitioner convention.
**Evidence:** practitioner (extrapolated) → formations/pdh_sweep_reversal.yaml, formations/pwh_pwl_sweep_reversal.yaml (untested)
**Tested by:** formation pwh_pwl_sweep_reversal (needs_more_data)
**Use:** the basis of pdh_pdl_sweep. A sweep of a previous-day high/low that is also a round number should be the stronger case: an optional filter to test.

### K-liquidity-003 · EUR and GBP are thin in Asian hours; that is where flash crashes happen
**Rule:** EURUSD and GBPUSD trade most in the London and New York sessions; in Asian hours liquidity is thin, and sharp moves there are more often liquidity events than information, like GBP's 9% fall and recovery within minutes on 7 October 2016.
**Applies to:** EURUSD, GBPUSD during the Tokyo session (roughly 23:00-07:00 London).
**Source:** BIS Markets Committee (2017), The sterling "flash event" of 7 October 2016; session volumes: BIS Triennial Central Bank Survey.
**Evidence:** paper (central-bank reports).
**Tested by:** nothing yet: test being built (PLAN.md, Build tests for the knowledge rules)
**Use:** don't read a big Asian-hours move in EUR or GBP as a breakout; our London-session strategies already wait for London. Size stops for rare gaps if a strategy holds GBP overnight.

### K-liquidity-004 · A level touched more often holds more often; an old one less
**Rule:** Price turns at a support or resistance level more often than at a random price, and the more times the level was touched before, the likelier the next touch holds; the effect fades with the level's age.
**Applies to:** all our symbols, M15-H1 (levels from swing pivots of the last ~300 bars).
**Source:** Chung, D. & Bellotti, A. (2021), Evidence and Behaviour of Support and Resistance Levels in Financial Time Series, arXiv 2101.07410 (stocks); Osler, C. (2000), FRBNY Economic Policy Review 6(2) (FX).
**Evidence:** paper.
**Tested by:** formation sr_multi_touch_bounce (untested), strategy sr_trend_bounce (backfill)
**Use:** the sr_levels detector (touches, age) and sr_trend_bounce; levels as filters for the other families (control/jobs/levels-trend-filters-*.yaml).
