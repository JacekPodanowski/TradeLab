# Costs and execution: what kills which edge

### K-costs-001 · The fill is the next price, not the signal bar's close
**Rule:** A signal computed on a closed bar can only be filled after that bar: at the next bar's open plus the spread and slippage. Filling at the signal bar's own close is a small lookahead that flatters every short-horizon strategy.
**Applies to:** every strategy and backtest.
**Source:** standard practice in backtesting engines, e.g. backtrader executes market orders at the next bar's open by default (backtrader documentation, Order execution logic, backtrader.com/docu/order-creation-execution/order-creation-execution/).
**Evidence:** practitioner (industry standard).
**Tested by:** nothing yet: test being built (PLAN.md, Build tests for the knowledge rules)
**Use:** the backtester must fill at the next open plus costs (TOOLS_AUDIT A-01, high risk).

### K-costs-002 · Published raw spreads are a floor, not an average
**Rule:** Raw-spread accounts advertise spreads near 0.0-0.1 pip on EURUSD, GBPUSD and USDJPY, a few tenths on gold, plus a commission of about 3.5 USD per lot per side on FX and gold; indices and BTC are spread-only. These are minimums or averages over liquid hours: spreads are wider outside them.
**Applies to:** all our symbols, IC Markets Raw and Pepperstone Razor (our brokers).
**Source:** IC Markets, Raw Spread account page; Pepperstone, Trading spreads, swap rates and commissions page (both read 2026-09-29).
**Evidence:** practitioner (broker-published).
**Tested by:** nothing yet: test being built (PLAN.md, Build tests for the knowledge rules)
**Use:** a lower bound only. The cost model uses the spreads the Trader records, per hour (TOOLS_AUDIT A-02); until then assume 1.5-2x the published figure.

### K-costs-003 · Spreads and slippage jump exactly when breakouts fire
**Rule:** Spreads widen and stop or market orders slip at the daily rollover (17:00 New York), at session opens (above all the Sunday open) and at scheduled releases (K-sessions-004): the moments breakout and sweep strategies are built to trade.
**Applies to:** stop and market entries on all our symbols in those windows.
**Source:** broker documentation of rollover and weekend-open spreads; practitioner reports on NFP and FOMC spreads (magnitudes not verified). The Trader's own spread records will measure it for us.
**Evidence:** practitioner (the direction is undisputed, the size is not verified).
**Tested by:** nothing yet: test being built (PLAN.md, Build tests for the knowledge rules)
**Use:** costs by hour and a slippage premium on breakout bars in the cost model (TOOLS_AUDIT A-02); affects london_breakout, index_orb, pdh_pdl_sweep, squeeze_breakout, donchian_trend, supertrend_adx.

### K-costs-004 · Short targets need a big edge: cost over 20-25% of the target is a warning
**Rule:** When the round-trip cost (spread, commission and expected slippage) exceeds roughly 20-25% of the average target distance, the edge rarely survives live trading; targets under about 1 ATR on M5 are the most exposed.
**Applies to:** M5-M15 strategies with small ATR targets.
**Source:** practitioner cost-modelling articles (e.g. arrowalgo.com, Transaction Cost Modelling: Realistic Backtests); a heuristic, not derived. The same gate in code: n30dyn4m1c/gold-pro-scalper (GitHub, XAUUSD M1 mean reversion, checked 2026-10-05) trades only when the dispersion is ≥ 3× and the target ≥ 4× the round-trip cost (no published results).
**Evidence:** practitioner (weak: the threshold is a rule of thumb).
**Tested by:** nothing yet: test being built (PLAN.md, Build tests for the knowledge rules)
**Use:** the analyzer should report cost / target per track and flag anything above 20% (index_orb, london_breakout, pdh_pdl_sweep, squeeze_breakout first).

### K-costs-005 · Holding overnight costs swap, three times on Wednesdays
**Rule:** Positions open at 17:00 New York pay (rarely earn) a financing charge: the rate differential plus the broker's markup for FX and gold, a financing rate for index and crypto CFDs (usually a cost on both sides for crypto). Wednesday's charge is tripled to cover the weekend.
**Applies to:** donchian_trend, ema_pullback, supertrend_adx (hold up to 48 h); not the flat-by-evening strategies.
**Source:** Pepperstone, FX Swap Trading: How Do Forex Swaps Work?; EBC Financial Group, Triple swap Wednesday (ebc.com). Per-symbol rates: the broker's symbol data.
**Evidence:** practitioner (broker mechanics).
**Tested by:** nothing yet: test being built (PLAN.md, Build tests for the knowledge rules)
**Use:** the cost model needs a swap term per symbol and side, tripled on Wednesdays, for every trade held over 17:00 New York.
