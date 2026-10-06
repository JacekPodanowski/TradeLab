# FX: EURUSD, GBPUSD, USDJPY

Sessions: sessions_and_time.md (the fixing rules failed: failed.md). Round numbers: K-liquidity-001.

### K-fx-002 · Risk-off unwinds carry trades: the yen jumps
**Rule:** The yen is a funding currency; when risk appetite breaks (equity sell-off, volatility spike), carry trades unwind quickly and USDJPY and the yen crosses fall sharply against their trend, overshooting normal ATR stops.
**Applies to:** USDJPY most of all; spills into EUR and GBP volatility.
**Source:** Brunnermeier, M.K., Nagel, S. & Pedersen, L.H. (2008), Carry Trades and Currency Crashes, NBER Macroeconomics Annual 23.
**Evidence:** paper.
**Tested by:** nothing yet: test being built (PLAN.md, Build tests for the knowledge rules)
**Use:** on NAS100 sell-off days, don't trust USDJPY trend signals; a cross-market filter needs cross-symbol data in strategies (not built). Until then: expect USDJPY stop gaps in risk-off weeks.
