# repo-china-frameworks-scan
Searched: GitHub REST API (repo meta + recursive trees + raw source), 6 repos. Result: 2 useful engineering leads, 4 nothing. Blocked or empty sites: none (api.github.com and raw.githubusercontent.com answered plain, no headers). Note: `known.md` read; `C:/Users/Jacek/Stuff/Sprzety/TradeLab/knowledge/failed.md` unreadable from this Linux checkout (Windows path, file not found) — near-duplicate check done against `known.md` only. Budget ~12 reads, spent ~19 (overrun on the two walk-forward leads only).

## 1 · RULE · hikyuu walk-forward + slippage-distribution and A-share cost engineering
**Rules:** Cost as coded (`hikyuu_cpp/hikyuu/trade_manage/imp/FixedATradeCost.cpp`): commission 0.0018 (min 5.0), stamptax 0.001 (A/GEM sells only), transferfee 0.001 (min 1.0, SH buys only); variants FixedA2015/2017, FixedETF, Zero. Slippage as coded: FixedPercent, FixedValue, Normal, LogNormal, TruncNormal, Uniform. Validation: `SYS_WalkForward` (`system/imp/WalkForwardSystem.cpp`, `crt/SYS_WalkForward.h`, unit test `test_SYS_WalkForward.cpp`, docs `trade_sys/walkforward.rst` in en+zh).
**Source:** fasiondog/hikyuu, https://github.com/fasiondog/hikyuu — licence Apache-2.0 (API: `apache-2.0`). 3,553 stars, C++/Python, active 2026-10-06.
**Evidence:** Source-read (tree 2,307 paths + 1 raw file). No intraday non-A-share strategy result found; examples/docs are system-trading demos, no PnL/trades/period quoted here. No overfitting test (DSR/PBO/purged-CV) seen.
**Critique:** Costs are A-share stamp-duty/transfer-fee machinery, not CFD round-trip; slippage distributions are stochastic overlays, not a spread+commission+swap model. Walk-forward exists but acceptance gates unknown (not read).
**Survives costs?** No, as a cost model — A-share taxes don't map to our CFDs. Yes, as engineering: the only repo in this set with walk-forward in-tree plus a slippage family to copy.
**Next step:** Lift the WalkForward slicing/retrain convention and one stochastic slippage shape for a cost-stress sleeve; do not lift commission numbers.

## 2 · RULE · akquant NextOpen-default fill taxonomy + ML walk-forward harness
**Rules:** Fill as coded (`python/akquant/backtest/fill_mode.py`): named modes only — NextOpen (default, `open,1,same_cycle`, no look-ahead), NextClose, NextAverage (OHLC4), NextHighLowMid (HL2), CurrentClose (close,0 + timer immediate/deferred). Slippage as coded (`src/execution/slippage.rs`): Zero default, Fixed(delta), Percent(rate), side-signed. Walk-forward as coded in example `examples/10_ml_walk_forward.py`: `set_validation(method="walk_forward", train_window=50, test_window=20, rolling_step=10, frequency="1m")` on a logistic-regression demo; second harness `examples/55_functional_ml_walk_forward.py` (not read).
**Source:** akfamily/akquant, https://github.com/akfamily/akquant — licence MIT. 2,392 stars, Rust+Python, pushed 2026-09-28. Tree 873 paths.
**Evidence:** Source-read (tree + 2 raw files + example header). No intraday non-A-share strategy result with numbers; the walk-forward files are ML demos, no PnL/trades/period quoted. Fee override exists (`src/market/fee_override.rs`, tests `test_instrument_fee_override.py`, `test_cost_config_consolidation.py` — not read).
**Critique:** Cleanest fill convention of the six (illegal combos unrepresentable by construction); but default slippage is Zero and fee values unknown, so headline numbers from this engine would be gross, not net.
**Survives costs?** As convention, yes: adopt NextOpen-default + explicit CurrentClose-only exception as our fill rule. As numbers, unknown — fee defaults not read.
**Next step:** Copy the FillMode enum mapping (NextOpen default) into our simulator audit list; read `fee_override.rs` + `engine.py` only if we need a Rust fill reference.

## 3 · NOT-TO-TRADE · rqalpha: real cost code, A-share-only, commercial-use licence block
**Rules:** Slippage as coded (`.../sys_simulation/slippage.py`): PriceRatioSlippage(rate in [0,1), default 0.) side-signed with limit-up/down clamp; TickSizeSlippage; LimitPriceSlippage. Costs as coded (`.../sys_transaction_cost/deciders.py`): stock commission 0.0008×multiplier with min-commission map, sell-side stamp tax 0.0005 (0.001 pre-2023-08-28 via event listener), ETF profiles, futures open/close/close-today ratios from exchange parameter tables.
**Source:** ricequant/rqalpha, https://github.com/ricequant/rqalpha — licence Other/NOASSERTION; file headers add a RiceQuant custom clause (non-commercial = Apache-2.0, any commercial use needs written permission, `public@ricequant.com`). 6,810 stars, pushed 2026-09-28.
**Evidence:** Source-read (tree + 2 raw files). Examples are daily A-share/futures demos (buy_and_hold, golden_cross, macd, rsi, turtle, pair_trading — turtle/RSI/ORB-adjacent = failed families in `known.md`); no intraday non-A-share result with numbers. No walk-forward or overfitting test seen (has `optimizing_parameters.rst` grid doc, not a validation gate).
**Critique:** Best-documented A-share tax logic here, useless for CFD spread/commission/swap; matching-engine fill side not audited.
**Survives costs?** No — wrong market, wrong fee base, and licence forbids our commercial reuse of code/rules verbatim.
**Next step:** Do not lift code; note the min-commission-per-order carry map and the 2023-08-28 stamp-tax regime switch as patterns only.

## 4 · NOT-TO-TRADE · zvt: nothing for fill, costs, validation, or intraday edge
**Rules:** Unknown (no cost/slippage/walk-forward paths found — filtered 704-path tree for cost|commiss|slipp|tax|fill|match|walk|forward|overfit|purg|deflat|backtest|fee|stamp returned only `fill_project.py` scaffolding).
**Source:** zvtvz/zvt, https://github.com/zvtvz/zvt — licence MIT. 4,311 stars, pushed 2026-07-01.
**Evidence:** Tree-filter only (no raw source read, budget). No intraday non-A-share strategy result surfaced.
**Critique:** Modular data/ML framework, not a backtest-convention source.
**Survives costs?** Nothing to transfer.
**Next step:** Skip unless a later topic needs its data layer.

## 5 · NOT-TO-TRADE · AI-Quant-Framework + YuminQuant: skeletons, nothing to lift
**Rules:** Unknown (source not read, budget stopped after confirming skeleton shape).
**Source:** itriones/AI-Quant-Framework, https://github.com/itriones/AI-Quant-Framework — MIT, 41 stars, created+pushed 2026-08-30 (single-day history); root = AGENTS/README/docs/src(`ai_quant`)/tests. YuminQuant/YuminQuant, https://github.com/YuminQuant/YuminQuant — licence null (none), 25 stars; folders Alpha/CTA/EventDriven with `CTA.py/bar_generator.py/main.py` shape (personal-study layout).
**Evidence:** Repo meta + root/CTA/Alpha listings only. No costs, no validation, no intraday non-A-share result with numbers seen.
**Critique:** AI-generated-starter smell (tiny, single-push, docs-heavy); Yumin is an unlicensed personal notebook — do not copy in either case.
**Survives costs?** Nothing to transfer.
**Next step:** Skip both.

## Good places for future searches
- https://github.com/fasiondog/hikyuu/blob/master/hikyuu_cpp/hikyuu/trade_sys/system/imp/WalkForwardSystem.cpp: only in-tree walk-forward in this set — read its window/embargo/acceptance logic next.
- https://github.com/akfamily/akquant/blob/main/python/akquant/backtest/engine.py: NextOpen-default engine behind the cleanest fill taxonomy seen — read for gap/session handling.
- https://github.com/akfamily/akquant/blob/main/src/market/fee_override.rs: per-instrument fee override — candidate pattern for our CFD spread/swap table.
