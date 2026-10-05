# Indices: NAS100

The open, the close and the last half hour: K-trends-002, K-trends-003, K-algo-003, K-algo-004. Volatility after falls: K-volatility-004.

### K-indices-001 · Trend profits come overnight, reversal profits intraday
**Rule:** Across well-known US equity strategies, momentum earns its return overnight (close to open), while reversal and most other anomalies earn theirs intraday (open to close), often with the opposite sign in the other window.
**Applies to:** US stocks in the source; NAS100 as an index is our extension (not confirmed).
**Source:** Lou, D., Polk, C. & Skouras, S. (2019), A Tug of War: Overnight versus Intraday Expected Returns, Journal of Financial Economics 134(1).
**Evidence:** paper (single stocks, large sample).
**Tested by:** nothing yet: test being built (PLAN.md, Build tests for the knowledge rules)
**Use:** a reason to test holding the trend family (ema_pullback, supertrend_adx) through the night on NAS100 and to keep reversal trades intraday; check whether index_orb's edge sits in one window.

### K-indices-002 · The pre-FOMC drift has faded since publication
**Rule:** US stocks earned about half of their 1980-2011 excess return in the 24 hours before scheduled FOMC announcements; later studies find the drift largely gone after about 2015.
**Applies to:** NAS100 on FOMC days (eight a year).
**Source:** Lucca, D.O. & Moench, E. (2015), The Pre-FOMC Announcement Drift, Journal of Finance 70(1); Kurov, A., Wolfe, M.H. & Gilbert, T., The Disappearing Pre-FOMC Announcement Drift, SSRN 3134546.
**Evidence:** paper (and a paper saying it decayed).
**Tested by:** nothing yet: test being built (PLAN.md, Build tests for the knowledge rules)
**Use:** don't build a pre-FOMC strategy. The announcement itself is a volatility event (K-sessions-004).

### K-indices-003 · The turn of the month is when stocks rise
**Rule:** Index returns concentrate in the window from the last trading day of a month to the first three trading days of the next (pension and payroll inflows, rebalancing).
**Applies to:** NAS100, daily bias.
**Source:** Lakonishok, J. & Smidt, S. (1988), Are Seasonal Anomalies Real? A Ninety-Year Perspective, Review of Financial Studies 1(4); McConnell, J.J. & Xu, W. (2008), Equity Returns at the Turn of the Month, Financial Analysts Journal 64(2).
**Evidence:** paper (replicated over decades and markets).
**Tested by:** formation nas100_turn_of_month (needs_more_data)
**Use:** a long-bias filter to test on NAS100 strategies; `trading_days_to_month_end() == 0` selects the last day; first test: formations/nas100_turn_of_month.yaml.
