# FX: EURUSD, GBPUSD, USDJPY

Sessions and the London fix: sessions_and_time.md, K-algo-002. Round numbers: K-liquidity-001.

### K-fx-001 · USDJPY rises into the 9:55 Tokyo fix and falls back after it
**Rule:** At the 9:55 JST Tokyo fixing, dollar buying by Japanese importers pushes USDJPY up into the fix, most on "gotobi" days (the 5th, 10th, 15th, 20th, 25th and month end); the price tends to fall back after the fix.
**Applies to:** USDJPY, M1-M15, 09:00-10:30 Tokyo time (00:00-01:30 UTC; Japan has no daylight saving).
**Source:** Ito, T. & Yamada, M. (2017), Puzzles in the Tokyo fixing in the forex market: Order imbalances and biased pricing by banks, Journal of International Money and Finance 77 (NBER WP 22820).
**Evidence:** paper → formations/usdjpy_tokyo_fix_reversal.yaml (untested)
**Tested by:** formation usdjpy_tokyo_fix_reversal (needs_more_data)
**Use:** a candidate fade after the fix; the gotobi-day rise into the fix: formations/usdjpy_gotobi_prefix_rise.yaml. No strategy trades this window today.

### K-fx-002 · Risk-off unwinds carry trades: the yen jumps
**Rule:** The yen is a funding currency; when risk appetite breaks (equity sell-off, volatility spike), carry trades unwind quickly and USDJPY and the yen crosses fall sharply against their trend, overshooting normal ATR stops.
**Applies to:** USDJPY most of all; spills into EUR and GBP volatility.
**Source:** Brunnermeier, M.K., Nagel, S. & Pedersen, L.H. (2008), Carry Trades and Currency Crashes, NBER Macroeconomics Annual 23.
**Evidence:** paper.
**Tested by:** nothing yet: test being built (PLAN.md, Build tests for the knowledge rules)
**Use:** on NAS100 sell-off days, don't trust USDJPY trend signals; a cross-market filter needs cross-symbol data in strategies (not built). Until then: expect USDJPY stop gaps in risk-off weeks.
