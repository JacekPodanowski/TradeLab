# repo-backtestingpy-fills-optimize
Searched: GitHub API (kernc/backtesting.py repo: tree, source, issues, changelog, examples). Result: 1 primary repo + 4 key issues. Blocked: none.

## 1 · RULE · kernc/backtesting.py fill conventions and same-bar SL/TP
**Rules:**  
- **Market orders** fill at **next bar's open** (or prior close if `trade_on_close=True` and order is not contingent).  
- **Stop orders** become market orders once the stop price is touched (high ≥ stop for longs, low ≤ stop for shorts).  
- **Limit orders** fill when price crosses the limit (low ≤ limit for longs, high ≥ limit for shorts).  
- **Same-bar SL & TP both hit**: the engine **pessimistically assumes the limit (TP) was hit before the stop (SL)** — i.e. the TP fills first, then the SL is evaluated on the remaining position. Since v0.6.3, the documented convention is **"SL _always_ executes before TP when hit in the same bar"** (see changelog); the code resolves this by checking `is_limit_hit_before_stop` and skipping the limit fill if the limit price is beyond the stop price in the direction of the stop.  
- **Gapped stops**: if the market gaps through a resting stop, the fill is at the **bar's open**, not the stop level (fixed in #1373).  
- **Contingent SL/TP orders** always use next bar's open, even with `trade_on_close=True`.  
- **Spread**: constant rate applied on both sides via `adjusted_price = price * (1 + sign(size) * spread)`.  
- **Commission**: applied **twice per round-trip** (entry + exit) since v0.6.0; can be a float, a `(fixed, relative)` tuple, or a callable `f(size, price)`.  
- **trade_on_close=True**: only affects non-contingent market orders (fills at current bar's close); SL/TP still fill on next bar's open.

**Source:** kernc/backtesting.py, `backtesting/backtesting.py` (master branch), `_process_orders()` method (lines ~500–650); CHANGELOG.md v0.6.3 entry; issue #1373 fix.  
**Evidence:** Code is the source; no external backtest results published. The same-bar SL/TP rule is explicitly coded and documented in the changelog.  
**Critique:** The same-bar "limit before stop" check is a pessimistic but arbitrary convention — real intraday path is unknown. It can overstate losses when both levels are inside one bar. The gap-fill-at-open fix (#1373) is correct. `trade_on_close` is a known source of look-ahead if misused.  
**Survives costs?** The engine models spread + commission on both sides, which is a minimum viable cost model. It does **not** model slippage beyond spread, overnight swaps, or per-bar spread variation (issue #1300, #1393, #1396 open). For CFDs with swaps, this is incomplete.  
**Next step:** TradeLab should adopt the same-bar SL-before-TP convention (loss) and gap-fill-at-open rule. Extend cost model with per-bar spread, swap, and configurable slippage.

## 2 · RULE · optimize() — grid search with constraints and heatmaps
**Rules:**  
- `method="grid"` (default): exhaustive or randomized cartesian product.  
  - `max_tries=None` → exhaustive; `0 < max_tries ≤ 1` → fraction of grid; integer → absolute cap.  
  - `constraint=lambda p: bool` filters parameter combos before evaluation (e.g. `p.n1 < p.n2`).  
  - `return_heatmap=True` returns a `pd.Series` with MultiIndex of all tried combos and the `maximize` metric value — enables plateau detection via `heatmap.groupby([...]).mean()`.  
  - Parallelized via `multiprocessing.Pool` + `SharedMemory`.  
- `method="sambo"`: model-based optimization (SAMBO library, SCE-UA algorithm).  
  - Only needs interval bounds per parameter, not discrete grids.  
  - `max_tries` default 200; `return_optimization=True` returns raw `scipy.optimize.OptimizeResult` for partial-dependency plots.  
  - Sequential; better for high-dimensional spaces.  
- `maximize`: string key from `run()` results (e.g. `'SQN'`, `'Equity Final [$]'`) or callable `f(stats) -> float`.  
- `random_state` for reproducibility.

**Source:** `backtesting/backtesting.py` `optimize()` method (lines ~1100–1300); `doc/examples/Parameter Heatmap & Optimization.py`.  
**Evidence:** Example notebook demonstrates heatmap → plateau selection workflow. No published out-of-sample validation of the optimizer itself.  
**Critique:** Grid search with `return_heatmap` is the practical tool for finding plateaus (not single peaks). The `constraint` function is essential to avoid invalid combos (e.g. fast MA > slow MA). SAMBO adds a dependency and is slower per iteration but needs fewer evaluations. No built-in multiple-testing correction (deflated Sharpe, PBO) — issue #1388 open.  
**Survives costs?** Optimizer uses whatever cost model the `Backtest` instance has (spread, commission). If costs are incomplete, optimized params will overfit to the incomplete model.  
**Next step:** Use grid search + heatmap + constraint to map plateaus; then validate plateau regions on OOS windows. Add deflated Sharpe / PBO gate (see `eslazarev/purged-cross-validation`, `ITheClixs/crypto-return-predictability`).

## 3 · LEAD · AGPL-3.0 licence — describe, do not copy
**Rules:** The repo is licensed under **GNU Affero General Public License v3** (AGPL-3.0).  
- Permits use, modification, distribution **only if** the complete corresponding source is made available to users interacting with the modified version over a network.  
- **TradeLab implication**: We may **describe the methodology in our own words** and cite the repo; we **must not copy code verbatim** into TradeLab's codebase. Any TradeLab service exposing backtesting.py logic over a network would trigger the source-disclosure requirement.

**Source:** `LICENSE.md` (full AGPL-3.0 text).  
**Evidence:** Licence file in repo root.  
**Critique:** AGPL is viral copyleft for network services. Acceptable for research/reference; not for incorporation.  
**Survives costs?** N/A — licence, not a strategy.  
**Next step:** Document the fill/optimize conventions in TradeLab's own docs; re-implement the pessimistic same-bar SL/TP and gap-fill rules natively.

## 4 · NOT-TO-TRADE · Optimistic fill bugs fixed in recent versions
**Rules:** Several GitHub issues reveal past optimistic-fill bugs that inflated results:  
- **#119 (open)**: Stop loss placed on bar *N* fills at bar *N+1* open, not same-bar — user expected same-bar fill. Current behavior is correct (next-bar open).  
- **#1370 / #1373 (closed)**: With `trade_on_close=True`, a buy stop at 105 gapped to 110 open filled at 105 (impossible). Fixed in v0.6.6: gapped stops now fill at the **bar's open**.  
- **#249 (open)**: Request to buy at open and close at close of same candle — not supported; engine only fills market orders at next open (or prior close with `trade_on_close`).  
- **Changelog v0.6.3**: "SL _always_ executes before TP when hit in the same bar" — this pessimistic rule was added to counter earlier optimistic behavior.

**Source:** GitHub issues #119, #1370, #1373, #249; CHANGELOG.md.  
**Evidence:** Issue threads with code samples and maintainer fixes.  
**Critique:** The project has a history of fixing optimistic fill bugs. Current behavior (next-bar open for market, gap-fill-at-open for stops, SL-before-TP on same bar) is conservative and defensible.  
**Survives costs?** These fixes reduce PnL vs. optimistic variants — they help survival.  
**Next step:** Verify TradeLab's fill simulator matches these conventions exactly. Add a test case for each: gapped stop, same-bar SL+TP, trade_on_close market vs. contingent.

## Good places for future searches
- https://github.com/kernc/backtesting.py — primary source; read `backtesting/backtesting.py` for engine, `_stats.py` for metrics, `lib.py` for helpers.  
- https://github.com/kernc/backtesting.py/issues/119 — same-bar SL/TP discussion.  
- https://github.com/kernc/backtesting.py/issues/1373 — gap-fill fix.  
- https://github.com/kernc/backtesting.py/blob/master/doc/examples/Parameter%20Heatmap%20%26%20Optimization.py — heatmap/plateau workflow.  
- https://github.com/eslazarev/purged-cross-validation — purged/embargo CV for OOS validation of optimized params.