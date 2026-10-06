# The compendium: what we know works

TradeLab's final form of knowledge. **Proven** holds only what our own tests proved after costs (the rule:
knowledge/README.md); everything still being tested is listed under **Under test**, and what failed is in
[failed.md](failed.md). Every entry names the formation or strategy that tests it.

## Proven

### K-trends-003 · The 5-minute opening-range breakout is real on US index ETFs, but thin after costs
**Rule:** Trading in the direction of the first 5-minute bar at the New York open, stop at its other end, target 10R, earned large returns on QQQ; an independent replication found it falls to about break-even at 2 cents per share of slippage, and one filter's gain came mostly from a single year (2022).
**Applies to:** NAS100 at the New York open, M5.
**Source:** Zarattini, C. & Aziz, A. (2023), Can Day Trading Really Be Profitable?, SSRN 4416622; replication with a cost test: github.com/giovannibrusco/zarattini-2023-orb-qqq (practitioner, not reviewed by us).
**Evidence:** paper plus practitioner replication; proven by us (below)
**Use:** index_orb trades it. Distrust any filter whose gain sits in one year.
**Tested by:** strategy index_orb (NAS100 M15 opening-range breakout): 5Y +0.14R a trade ±0.12 on 868 trades, 10Y +0.15R ±0.09 on 1,687, after costs v2 (results/BACKFILL.md, 2026-10-02). The event study of nas100_orb_breakout (1-ATR stop, M5) was rejected: the edge needs index_orb's exits. Holdout exam not run yet. **Cost risk (audit A-25, 2026-10-06):** at 7 points of NAS100 slippage a fill (the model's 0.5) it loses: 5Y −0.13R ±0.105 on 868, 10Y −0.29R ±0.07 on 1,687 (results/jobs/index-orb-slippage-7.md); jobs at 2, 3 and 5 points find its break-even.

## Under test (loose topics: not proven yet)

Rules (full text in the topic files):
- **K-algo-002 · The London 4 pm WM/R fix: pressure before, reversal after, strongest at month end** · formation month_end_fix_reversal (needs_more_data) · [algo_footprints.md](algo_footprints.md)
- **K-algo-004 · Dealer gamma hedging drives the last half hour of index futures** · formation nas100_opex_pin_inverse (needs_more_data; the original nas100_opex_pin was rejected: the move went the other way) · [algo_footprints.md](algo_footprints.md)
- **K-energy-001 · The Wednesday EIA report is a scheduled oil shock** · formation xtiusd_eia_reaction_continuation (needs_more_data) · [energy.md](energy.md)
- **K-fx-001 · USDJPY rises into the 9:55 Tokyo fix and falls back after it** · formation usdjpy_tokyo_fix_reversal (needs_more_data) · [fx.md](fx.md)
- **K-gold-001 · The London PM fixing moves gold in its first minutes** · formation gold_pm_auction_move (needs_more_data) · [gold.md](gold.md)
- **K-indices-003 · The turn of the month is when stocks rise** · formation nas100_turn_of_month (needs_more_data) · [indices.md](indices.md)
- **K-liquidity-002 · The previous day's high and low attract stops like round numbers** · formation pwh_pwl_sweep_reversal (needs_more_data) · [liquidity_and_stops.md](liquidity_and_stops.md)

Rules whose test is still to be built (PLAN.md):
- **K-algo-001 · Execution algorithms trade the open and the close hardest** · strategy us_open_orb, strategy xtiusd_pit_orb (backfill pending) · [algo_footprints.md](algo_footprints.md)
- **K-algo-003 · Closing auctions and leveraged ETFs push in the direction of the day into the close** · test being built (PLAN.md) · [algo_footprints.md](algo_footprints.md)
- **K-algo-005 · Triggered stops cascade: breaks through stop clusters run further than normal moves** · test being built (PLAN.md) · [algo_footprints.md](algo_footprints.md)
- **K-algo-006 · Managed-futures (CTA) returns are mostly 1-12-month trend following** · test being built (PLAN.md) · [algo_footprints.md](algo_footprints.md)
- **K-costs-001 · The fill is the next price, not the signal bar's close** · test being built (PLAN.md) · [costs_and_execution.md](costs_and_execution.md)
- **K-costs-002 · Published raw spreads are a floor, not an average** · test being built (PLAN.md) · [costs_and_execution.md](costs_and_execution.md)
- **K-costs-003 · Spreads and slippage jump exactly when breakouts fire** · test being built (PLAN.md) · [costs_and_execution.md](costs_and_execution.md)
- **K-costs-004 · Short targets need a big edge: cost over 20-25% of the target is a warning** · test being built (PLAN.md) · [costs_and_execution.md](costs_and_execution.md)
- **K-costs-005 · Holding overnight costs swap, three times on Wednesdays** · test being built (PLAN.md) · [costs_and_execution.md](costs_and_execution.md)
- **K-crypto-002 · Bitcoin trends over 1-4 weeks** · test being built (PLAN.md) · [crypto.md](crypto.md)
- **K-fx-002 · Risk-off unwinds carry trades: the yen jumps** · test being built (PLAN.md) · [fx.md](fx.md)
- **K-indices-001 · Trend profits come overnight, reversal profits intraday** · test being built (PLAN.md) · [indices.md](indices.md)
- **K-indices-002 · The pre-FOMC drift has faded since publication** · test being built (PLAN.md) · [indices.md](indices.md)
- **K-liquidity-003 · EUR and GBP are thin in Asian hours; that is where flash crashes happen** · test being built (PLAN.md) · [liquidity_and_stops.md](liquidity_and_stops.md)
- **K-liquidity-004 · A level touched more often holds more often; an old one less** · formation sr_multi_touch_bounce (untested), strategy sr_trend_bounce · [liquidity_and_stops.md](liquidity_and_stops.md)
- **K-sessions-002 · The FX day ends at 17:00 New York** · test being built (PLAN.md) · [sessions_and_time.md](sessions_and_time.md)
- **K-sessions-003 · For two to three weeks a year, London and New York are one hour closer** · test being built (PLAN.md) · [sessions_and_time.md](sessions_and_time.md)
- **K-sessions-004 · Scheduled US releases spike volatility and spreads at a fixed minute** · nothing yet: test being built (direction rejected 2026-10-05) · [sessions_and_time.md](sessions_and_time.md)
- **K-trends-001 · 1-12-month moves tend to continue (time-series momentum)** · test being built (PLAN.md) · [trends.md](trends.md)
- **K-trends-004 · Short horizons reverse, medium horizons continue** · test being built (PLAN.md) · [trends.md](trends.md)
- **K-trends-005 · Trend following crashes after a fall plus a volatility spike** · test being built (PLAN.md) · [trends.md](trends.md)
- **K-trends-007 · A break of structure in the higher timeframe's trend continues** · formation structure_bos_with_daily_trend (untested) · [trends.md](trends.md)
- **K-volatility-001 · Volatility clusters and changes slowly** · test being built (PLAN.md) · [volatility.md](volatility.md)
- **K-volatility-002 · Intraday volatility is U-shaped** · test being built (PLAN.md) · [volatility.md](volatility.md)
- **K-volatility-004 · Index volatility rises after falls; gold's after rises** · test being built (PLAN.md) · [volatility.md](volatility.md)

Strategies under test without a compendium rule yet:
- **btc_night_drift** · strategy (BTC long 22:00-23:45 UTC, SSRN 4081000)
- **xauusd_asia_drift** · strategy (gold long in Asian hours)
- **fx_post_fix_drift** · strategy (EUR and GBP drift up after the London fix, Krohn et al. 2024)
- **london_breakout_au** · strategy (London breakout adjusted for gold)

## Failed

31 entries in [failed.md](failed.md): one short line each.
