# repo-backtrader-broker-model
Searched: GitHub (mementum/backtrader, cloudQuant/backtrader). Result: 3 items. Blocked or empty sites: none.

## 1 · RULE · mementum/backtrader broker fill model (bbroker.py)
**Rules:**  
- Market orders fill at **next bar's open** (or signal bar close if `coc=True`).  
- Limit orders: if `open <= limit` (buy) / `open >= limit` (sell) → fill at open (slipped); else if limit inside [low, high] → fill at limit price.  
- Stop orders: if `open` gaps through trigger → fill at open (slipped); else if high/low touches trigger during bar → fill at trigger price (slipped).  
- StopLimit: after stop triggers, behaves as Limit with `plimit`.  
- Close orders fill at session-end bar's close (annotated one bar early, executed next bar).  
- Slippage applied via `_slip_up/_slip_down`: percentage (`slip_perc`) or fixed (`slip_fixed`), capped at high/low if `slip_match=True`, allowed outside range if `slip_out=True`. Limit orders respect `slip_limit` independently.  
- Gap-aware: resting stop/limit orders filled at **bar open** if market gaps through level.

**Source:** mementum/backtrader, `backtrader/brokers/bbroker.py` (params + `_try_exec_*` methods), `backtrader/order.py` (Order execution types).  
**Evidence:** Source code only; no published backtest metrics. Licence: GPL-3.0.  
**Critique:** Fill logic is bar-based (not tick), so intra-bar price path is approximated by OHLC. `slip_match=True` prevents "phantom fills" outside the bar but may overstate fill quality in fast markets. `coc`/`coo` are explicit cheat flags — useful for debugging, not production. Commission charged per side via `CommInfoBase`; interest (financing) on shorts via `interest` param (annual rate, daily accrual).  
**Survives costs?** The model **includes** spread (via data feed bid/ask or manual slip), commission, slippage, and overnight interest — so yes, if configured with realistic values. Default `slip_perc=0`, `commission=0`, `interest=0` → zero-cost fantasy unless overridden.  
**Next step:** Adopt the six slippage params + `coc`/`coo` flags verbatim; map `interest` → daily swap; add spread as fixed slip or data-driven bid/ask. Reject `filler` (volume-based partial fills) unless modelling specific exchange lot matching.

---

## 2 · RULE · cloudQuant/backtrader broker enhancements (bbroker.py, comminfo.py)
**Rules (deltas vs upstream):**  
- **Parameter system**: Replaced `MetaParams` with `ParameterDescriptor`/`ParameterizedBase`; params validated at set-time (`Float(min_val=0)`, `BoolParam`).  
- **Dual-side position mode** (`position_mode="net"|"dual_side"`): tracks long/short legs separately; `getposition(data, side)` returns leg; `Position` objects have `price_orig`, `upopened`, `upclosed` for tax/lot accounting.  
- **Role-based commissions** (`comminfo.py:_resolve_commission_rate`): `maker`/`taker`, `open`/`close`/`close_today`/`close_yesterday` overrides — critical for crypto/futures where fees differ by role.  
- **Funding-rate commission class** (`ComminfoFundingRate`): reads `data.current_funding_rate` and `data.mark_price`; charges funding every bar (not just overnight).  
- **Futures commission variants**: `ComminfoFuturesPercent`, `ComminfoFuturesMixed` (pct + fixed per lot), `ComminfoFuturesInverse` (inverse-contract PnL = size × mult × (new/old - 1)), `ComminfoFuturesFixed`.  
- **Crypto inverse contracts** (`ComminfoDC`): commission = size × price × mult × rate; margin = price × mult × margin_pct.  
- **Interest/financing**: `_creditrate = interest/365`; `get_credit_interest` called daily in `broker.next()`; credited to `d_credit[data]` and added to `closedcomm` on position reduction if `int2pnl=True`.  
- **Performance caches**: `_mult`, `_creditrate`, `_margin`, `_leverage_param` cached in `__init__`/`_post_init_setup` (avoids 1.5M+ param lookups).  
- **Logging**: Structured `logger.info/warning` for submit/cancel/reject/margin/exec (opt-in via `_is_output_enabled_for`).  
- **Order trailadjust fix**: Corrected sign for buy/sell trailing stops (`price + adjsize*(2*isbuy-1)`).

**Source:** cloudQuant/backtrader (development branch), `backtrader/brokers/bbroker.py`, `backtrader/comminfo.py`, `backtrader/order.py`. Licence: GPL-3.0 (same as upstream).  
**Evidence:** Source code only; CHANGELOG.md claims "45%+ faster than upstream" but no independent benchmark.  
**Critique:** Dual-side mode and role-based commissions are **high-value engineering** for CFD/crypto where long/short swaps differ and maker/taker fees apply. Funding-rate class handles perpetual-swap financing correctly (per-bar, mark-price). Inverse-contract PnL formula matches Binance/Bybit specs. Parameter validation catches config errors early.  
**Survives costs?** Yes — the commission/interest model is **more granular** than upstream and matches real broker fee schedules (maker/taker, open/close, funding). Use these classes directly for XTIUSD, BTCUSD, NAS100 CFDs.  
**Next step:** Port `ComminfoFuturesMixed` + `ComminfoFundingRate` into TradeLab cost model; adopt dual-side position tracking for hedge-account CFD brokers; use parameter descriptors for config validation.

---

## 3 · RULE · Simulation-convention audit checklist (from researcher.md, applied to backtrader)
**Rules:**  
- **Fill on next bar open** (backtrader default) → correct; `coc`/`coo` are opt-in cheats.  
- **Gap-aware fills**: backtrader stops/limits fill at **open** on gap → correct.  
- **No session pre-filter**: broker scans every bar; overnight stops fire on next session open → correct.  
- **Window boundaries**: `valid`/`dteos` handled per-bar; `eosbar` param controls whether final auction bar counts as session end.  
- **Trading-day mapping**: `data.p.sessionend` used for `dteos`; rollover handled by `feeds/rollover.py` (not broker).  
- **Equity curve**: `get_value()` called per bar; `_get_value` includes unrealized PnL → mark-to-market daily.  
- **Roll gaps**: not handled in broker; delegated to data feed.  
- **Data diagnostics**: not in broker; `cerebro`/`feeds` responsibility.  
- **Benchmark alignment**: not in broker; analyzer responsibility.

**Source:** researcher.md (simulation-convention audit) + backtrader source verification.  
**Evidence:** Code audit confirms compliance on fill convention, gap handling, session scanning, MTM equity.  
**Critique:** backtrader passes the critical audit items **by default** — a rare quality. The main risk is user misconfiguration (`coc=True`, `slip_perc=0`, `commission=0`).  
**Survives costs?** Yes, **if** user sets realistic `slip_perc`/`slip_fixed`, `commission`, `interest`, and disables `coc`/`coo`.  
**Next step:** Enforce a "production config" gate in TradeLab: `coc=False`, `coo=False`, `slip_perc>0`, `commission>0`, `interest>0` for applicable symbols; run audit checklist as CI test.

---

## Good places for future searches
- https://github.com/mementum/backtrader — upstream reference implementation (GPL-3.0, describe only)
- https://github.com/cloudQuant/backtrader — active fork with dual-side, role-based commissions, funding-rate, inverse futures (GPL-3.0, describe only)
- https://github.com/quantrocket-codeload/calspread — intraday backtest on 1-min bid/ask bars (IB); best live cost model available
- https://github.com/nieledran/backtesting-engine — NautilusTrader-based, claims microstructure calibration