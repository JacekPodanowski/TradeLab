# Liquidity and stops: where the orders sit

Why stops trigger where they do, and when liquidity is thin. The cascade that follows a triggered stop cluster is K-algo-005; spreads and slippage are in costs_and_execution.md.

### K-liquidity-001 · Round numbers hold until broken, then accelerate
**Rule:** Take-profit orders cluster just before round numbers and stop-loss orders just beyond them. So a round level first acts as support or resistance, and once broken the move speeds up.
**Applies to:** FX majors (.00 and .50 levels); probably gold and index round handles (not in the source).
**Source:** Osler, C.L. (2003), Currency Orders and Exchange Rate Dynamics: An Explanation for the Predictive Success of Technical Analysis, Journal of Finance 58(5); Osler, C.L. (2000), Support for Resistance, FRBNY Economic Policy Review 6(2). Order data from a large dealing bank.
**Evidence:** paper → formations/round_number_stop_run_fx.yaml, formations/round_number_reaction_gold.yaml (untested)
**Use:** never put our own stop exactly on a round number: put it a few pips beyond the stop cluster. Test a round-number variant of pdh_pdl_sweep and a break filter for the breakout families.

### K-liquidity-002 · The previous day's high and low attract stops like round numbers
**Rule:** Traders commonly place stops just beyond the previous day's (and week's) high and low, so these levels behave like the round-number clusters: swept, then either reversed or cascaded.
**Applies to:** FX majors, XAUUSD, NAS100; M5-M15.
**Source:** our extension of Osler (2003/2005) to prior highs and lows (the papers study round numbers and technical levels generally); practitioner convention.
**Evidence:** practitioner (extrapolated) → formations/pdh_sweep_reversal.yaml, formations/pwh_pwl_sweep_reversal.yaml (untested)
**Use:** the basis of pdh_pdl_sweep. A sweep of a previous-day high/low that is also a round number should be the stronger case: an optional filter to test.

### K-liquidity-003 · EUR and GBP are thin in Asian hours; that is where flash crashes happen
**Rule:** EURUSD and GBPUSD trade most in the London and New York sessions; in Asian hours liquidity is thin, and sharp moves there are more often liquidity events than information, like GBP's 9% fall and recovery within minutes on 7 October 2016.
**Applies to:** EURUSD, GBPUSD during the Tokyo session (roughly 23:00-07:00 London).
**Source:** BIS Markets Committee (2017), The sterling "flash event" of 7 October 2016; session volumes: BIS Triennial Central Bank Survey.
**Evidence:** paper (central-bank reports).
**Use:** don't read a big Asian-hours move in EUR or GBP as a breakout; our London-session strategies already wait for London. Size stops for rare gaps if a strategy holds GBP overnight.
