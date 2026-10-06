# repo-zipline-qflib-cost-models
Searched: GitHub REST API — quantopian/zipline, stefan-jansen/zipline-reloaded, quarkfin/qf-lib (source files). Result: 5 items. Blocked or empty sites: none.

## 1 · RULE · zipline slippage models (quantopian/zipline = zipline-reloaded, identical)
**Rules:** All in `zipline/finance/slippage.py`. Fill price = bar **close** ± impact. Five models:
- `FixedBasisPointsSlippage` (default equities): `close * (1 ± bps/10000)`, default **5 bps**, volume cap 10% of bar volume.
- `VolumeShareSlippage`: `close * (1 ± price_impact * volume_share²)`, default volume_limit=**0.025** (2.5%), price_impact=**0.1**. Quadratic in % of bar volume.
- `FixedSlippage`: `close ± spread/2`, default **spread=0.0** (red flag — free trades if defaulted).
- `VolatilityVolumeShare` (default futures): `MI = eta * sigma * sqrt(psi)` where psi = txn_volume / 20-day ADV, sigma = 20-day annualized close volatility, eta per root symbol (e.g. GC=0.0489, NQ=0.0448, CL=0.0485). Impact in bps = MI, fill = `close * (1 ± MI/10000)`. Volume cap 5% of bar volume. No-data fallback: 7.5 bps (equity base class: 10 bps).
- `NoSlippage`: fill at close (testing only).
**Source:** quantopian/zipline `zipline/finance/slippage.py` (Apache-2.0, unmaintained since 2024-02); stefan-jansen/zipline-reloaded `src/zipline/finance/slippage.py` (Apache-2.0, maintained, pushed 2026-01-06, 1,954 stars) — models are byte-identical.
**Evidence:** No backtest results in repo; these are library defaults. `tests/finance/test_slippage.py` exists.
**Critique:** Fills at bar **close**, not next-bar open — signal-on-close + fill-on-close is lookahead. `FixedSlippage` default spread=0.0 is a trap. VolumeShareSlippage's quadratic impact is gentle (2.5% volume cap → max 0.1*0.025² = 0.006% impact). VolatilityVolumeShare is the only model using volatility + ADV — closest to a real impact model.
**Survives costs?** The *formulas* are directly portable to M1 CFDs: FixedBasisPointsSlippage maps to a fixed spread in bps; VolatilityVolumeShare maps to a vol-scaled impact. Must re-base fill to next-bar open.
**Next step:** Port `VolatilityVolumeShare` (eta, sigma, sqrt(psi)) and `FixedBasisPointsSlippage` (5 bps default) as TradeLab cost models; test on M1 with next-bar-open fills.

## 2 · RULE · zipline commission models
**Rules:** All in `zipline/finance/commission.py`. Charged on **every fill, both sides**:
- `PerShare` (default equities): $0.001/share, min_trade_cost=$0.
- `PerContract` (default futures): $0.85/contract + per-root-symbol exchange fee (e.g. GC=$1.50, NQ=$1.18, CL=$1.50, ES=$1.18). Min $0.
- `PerTrade`: flat $ per trade (first fill only).
- `PerFutureTrade`: flat $ per futures trade.
- `PerDollar`: $0.0015 per dollar transacted (0.15 bps of notional).
**Source:** same repos as item 1, `zipline/finance/commission.py`.
**Evidence:** No results; library defaults. `tests/finance/test_commissions.py` exists.
**Critique:** PerShare $0.001/share is US-equity-specific; PerContract $0.85 is US-futures-specific. Neither maps directly to CFDs (which charge spread + sometimes commission). The *structure* (per-unit + exchange fee + min-per-trade) is the reusable part.
**Survives costs?** The per-unit + min-per-trade logic is portable; the constants are not. For CFDs, spread is the primary cost, commission is often zero.
**Next step:** Adopt the `calculate_per_unit_commission` pattern (per-unit cost + one-time exchange fee on first fill + min-per-trade threshold) as the template for a CFD commission model.

## 3 · RULE · zipline fill mechanics + lookahead guard
**Rules:** Market orders fill at bar **close** (`SlippageModel.simulate` uses `data.current(asset, 'close')`). Stop orders: `Order.check_triggers(price, dt)` compares bar close to stop; if touched, order fills at close (not at stop price). Limit orders: fill only if impacted price ≤ limit (buy) or ≥ limit (sell). `MarketImpactBase._get_window_data` calls `data.history(asset, 'volume', window_length+1, '1d')` — **excludes current day** — and caches per `data.current_session` via `ExpiringCache`. This is the lookahead guard: volatility/ADV never see the current bar.
**Source:** `zipline/finance/slippage.py` (`simulate`, `_get_window_data`), `zipline/finance/order.py` (`check_triggers`), `zipline/finance/blotter/simulation_blotter.py` (`get_transactions`).
**Evidence:** Code inspection; no published backtest.
**Critique:** Fill-at-close is the single largest lookahead risk (matches the NQ audit finding: −15.7% of net PnL). Stop fills at close, not stop price — no gap-aware fill. No partial-fill slippage scaling beyond volume cap.
**Survives costs?** The lookahead guard (history excludes current bar, cached per session) is the portable engineering. The fill-at-close convention is not.
**Next step:** Adopt the `ExpiringCache` + `current_session` pattern for any trailing-window indicator; re-base all fills to next-bar open.

## 4 · RULE · qf-lib slippage models
**Rules:** All in `qf_lib/backtesting/execution_handler/slippage/`. Base class `Slippage` takes `data_provider` + optional `max_volume_share_limit`. Three models:
- `FixedSlippage`: `fill_price = no_slippage_price ± slippage_per_share` (absolute $ per share).
- `PriceBasedSlippage`: `fill_price = no_slippage_price * (1 ± slippage_rate)` (e.g. 0.01% → rate=0.0001).
- `SquareRootMarketImpactSlippage`: `MI = price_impact * volatility * sqrt(|fill_volume| / ADV)`, volatility = 20-day annualized close vol, ADV = 20-day mean volume. Fill = `no_slippage_price * (1 ± MI)`. Direction always against trader.
**Source:** quarkfin/qf-lib (Apache-2.0, maintained, pushed 2026-08-31, 971 stars), `qf_lib/backtesting/execution_handler/slippage/`.
**Evidence:** Unit tests in `qf_lib/tests/unit_tests/backtesting/simulated_execution_handler/test_slippage.py`. No published backtest results.
**Critique:** `SquareRootMarketImpactSlippage` is the most sophisticated — vol-scaled, volume-scaled, sqrt impact. But `price_impact` is a free parameter (no default given in source). `FixedSlippage` and `PriceBasedSlippage` are trivial. Volume cap uses **daily** volume (not bar volume) via `_volumes_traded_today` with `look_ahead_bias=True` — intentional, since it needs the full day's volume to cap intraday fills.
**Survives costs?** `SquareRootMarketImpactSlippage` is directly portable to M1 CFDs: compute 20-day vol + ADV from M1 bars, apply sqrt impact. `PriceBasedSlippage` maps to a fixed bps spread.
**Next step:** Port `SquareRootMarketImpactSlippage` with a calibrated `price_impact` (start 0.1, sweep 0.05–0.5); test on M1 XAUUSD and NAS100.

## 5 · RULE · qf-lib commission models + fill mechanics + lookahead guard
**Rules:** Commissions in `qf_lib/backtesting/execution_handler/commission_models/`:
- `FixedCommissionModel`: flat $ per fill.
- `BpsTradeValueCommissionModel`: `commission = fill_price * |fill_quantity| * bps / 10000`.
- `IBCommissionModel`: `max(1.0, min(0.005*qty, 0.01*price*qty))` — IB US fixed pricing.
Fill mechanics: `MarketOrdersExecutor` fills at bar **open** (intraday) or **close** (daily) via `get_price(..., look_ahead_bias=True)` — intentionally peeks at current bar. `StopOrdersExecutor` fills at stop price if touched, using `_get_latest_available_bars`. Commission charged on every fill via `SimulatedExecutor._execute_order`.
Lookahead guard: `AbstractPriceDataProvider.get_price(..., look_ahead_bias=False)` calls `get_end_date_without_look_ahead` which clips the end date to the last `MarketCloseEvent` (daily) or last available bar (intraday). Strategy code must pass `look_ahead_bias=False`; only the execution handler passes `True`.
**Source:** quarkfin/qf-lib, `qf_lib/backtesting/execution_handler/`, `qf_lib/data_providers/abstract_price_data_provider.py`, `qf_lib/data_providers/data_provider.py`.
**Evidence:** Unit tests exist. No published backtest results.
**Critique:** `look_ahead_bias=True` in the executor is correct (you need current price to fill) but means the guard is opt-in per call site — easy to misuse. `IBCommissionModel` is IB-specific. `BpsTradeValueCommissionModel` is the cleanest: bps of notional, charged every fill.
**Survives costs?** `BpsTradeValueCommissionModel` (bps of notional) is the right template for CFD commission. The `look_ahead_bias` flag pattern (default False, opt-in True only in executor) is a clean guard to adopt.
**Next step:** Adopt `BpsTradeValueCommissionModel` structure for CFDs (bps of trade value, every fill); adopt the `look_ahead_bias` default-False pattern for all indicator calculations.

## Good places for future searches
- `https://github.com/stefan-jansen/zipline-reloaded` — maintained zipline fork; cost models identical to quantopian/zipline but actively developed. First stop for any zipline-based backtest engineering.
- `https://github.com/quarkfin/qf-lib` — CERN's quant library; `SquareRootMarketImpactSlippage` is the best open-source sqrt-impact model found. Clean `look_ahead_bias` guard pattern.
- `https://github.com/quantopian/zipline` — original zipline (Apache-2.0, unmaintained). Same cost models as zipline-reloaded; use zipline-reloaded instead.
