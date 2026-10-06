# repo-live-backtest-parity
Searched: GitHub API (5 repos, file trees + key source files). Result: 5 items. Blocked or empty sites: none.

## 1 · STRATEGY · barter-rs/barter-rs
**Rules:** Single event-driven `Engine` runs both live and backtest. Swap `LiveClock` → `HistoricalClock` and live market stream → in-memory CSV/DB feed. Enable `AuditMode::Enabled` to get `StateReplicaManager` that replicates every engine state change (orders, positions, risk, stats) for deterministic replay. Mock exchange (`barter-execution/src/exchange/mock/mod.rs`) simulates latency_ms, fees_percent, and full order state machine (OpenInFlight → Open → CancelInFlight → Filled/Cancelled/Expired).
**Source:** barter-rs/barter-rs, MIT, https://github.com/barter-rs/barter-rs
**Evidence:** 2,330★; examples `engine_sync_with_audit_replica_engine_state.rs`, `engine_sync_with_live_market_data_and_mock_execution_and_audit.rs`; bench `benches/backtest/mod.rs` runs same strategy structs against historical data. Cost model: fees_percent + latency_ms applied per trade in mock exchange.
**Critique:** Rust type system enforces same code paths; audit stream is the parity proof. No synthetic data — missing bars surface as gaps. Order state machine is explicit and serializable.
**Survives costs?** Yes — mock exchange charges fees on both sides, latency on each request. User must configure realistic values.
**Next step:** Adopt the `AuditMode` + `StateReplicaManager` pattern: emit every state delta to an append-only log in both live and backtest; diff the logs to prove parity.

## 2 · FORMATION · Lumiwealth/lumibot
**Rules:** Three-tier accuracy ladder. Tier 1: deterministic regression suites vs stored vendor artifacts (DataBento futures baselines). Tier 2: manual audits of session gaps, rolls, tick rounding, stop behavior on gap reopens. Tier 3 (gold): replay a live-traded interval and match broker-reported fills, timestamps, PnL within tick tolerances. Live accessors (`get_orders`, `get_positions`, `get_cash`) **force a broker refresh** before returning; backtest uses simulated state for determinism. `BacktestingBroker` applies exchange-specific order filters (min size, price increment, extended-hours rules).
**Source:** Lumiwealth/lumibot, GPL-3.0, https://github.com/Lumiwealth/lumibot
**Evidence:** 2,103★; docs `BACKTESTING_ACCURACY_VALIDATION.md`, `BACKTESTING_ARCHITECTURE.md`, `BROKER_ORDER_SEMANTICS.md`, `IBKR_DATABENTO_FUTURES_PARITY.md`. Futures parity run script compares fill sequence & equity curve vs stored artifacts. Tolerances defined per asset class (futures: tick size; crypto: decimal precision).
**Critique:** Strongest validation discipline seen — Tier 3 is the only true parity test. "Never fabricate data" rule eliminates silent lookahead. Broker-specific semantics avoid one-size-fits-all errors.
**Survives costs?** Yes — fees downloaded from user's exchange tier; margin rules for shorts (Alpaca). Slippage model noted as TODO.
**Next step:** Implement Tier 3 replay harness: persist live orders+fills+data stream; re-run backtest with same data; assert fill sequence & PnL within tick tolerance.

## 3 · RULE · blankly-finance/blankly
**Rules:** Event-based backtest engine (not vectorized) for realism. `BacktestingWrapper` implements same interface as live: `time()`, `get_backtesting_price(asset)`, `history()`. `PaperTradeInterface` and `BacktestController` share **order filter** logic (min/max size, base/quote increments, price filters, fractional rules, notional diffs) pulled from exchange at runtime. `StrategyStructure` class constructs schedulers/websockets identically for live and backtest; only data source swaps.
**Source:** blankly-finance/blankly, LGPL-3.0, https://github.com/blankly-finance/blankly
**Evidence:** 2,479★; `BACKTESTING_ENGINEERING.md`, `exchanges/interfaces/paper_trade/backtest_controller.py`, `backtesting_wrapper.py`. Fees fetched from exchange per user tier. Limit orders evaluated on every price change at data resolution.
**Critique:** Shared order-filter code is a practical parity win — catches impossible orders before live. Event loop is slower but correct. No explicit live-replay validation; relies on same-code-path argument.
**Survives costs?** Yes — exchange-specific fees, margin for shorts (Alpaca). Slippage model listed as "suggested feature" (not yet implemented).
**Next step:** Extract the order-filter validation module; run it as a pre-flight gate in both backtest and live order submission.

## 4 · STRATEGY · coding-kitties/investing-algorithm-framework
**Rules:** Dual-engine design (event + vector) with **automated CI regression proving parity**. Same `TradingStrategy` class implements `generate_signals(ctx, data)` (event/live/paper) and `generate_signal_series(data)` (vector). Event engine processes bar-by-bar with sliding `warmup_window`; vector engine batch-computes indicators once. CI test (`TestEngineLevelTradeParity`) shows 98.6% signal agreement, 100% of vector trades have event counterpart within 2 days. `context.sync_portfolio(market)` reconciles cash: live → broker free balance minus reserved-for-pending-orders; backtest → materialized `ScheduledDeposit` schedule. Pipeline system (cross-sectional factors) runs identically in both modes (Phase 3 live hardening).
**Source:** coding-kitties/investing-algorithm-framework, Apache-2.0, https://github.com/coding-kitties/investing-algorithm-framework
**Evidence:** 2,155★; `docs/architecture/backtest/vector-vs-event-engine-parity.md` (CI-verified numbers), `docs/architecture/strategy/strategy.md`, `docusaurus/docs/Advanced Concepts/portfolio-sync.md`. Warmup_window fix documented: doubling it vs slowest indicator period closes the gap.
**Critique:** Only repo with **quantified, automated parity evidence** in CI. The warmup-window divergence is a known, understood numerical artifact (sliding vs growing window), not a logic bug. Portfolio sync is a clean abstraction for cash-flow parity.
**Survives costs?** Cost model declared in strategy slots (`trading_costs`); applied in both engines via eight-phase pipeline (Size → Budget → Emit).
**Next step:** Copy the CI parity test pattern: run event+vector engines on same strategy/data/window in TradeLab CI; assert trade-set equality (or documented tolerance).

## 5 · FORMATION · Drakkar-Software/OctoBot
**Rules:** `async_channel` **synchronized mode** — same `Channel`/`Producer`/`Consumer` message bus runs live and backtest. Backtest uses `TimeUpdater` + `TimeManager` to advance a deterministic clock; `synchronized_perform_consumers_queue()` drains consumers in priority order (HIGH → MEDIUM → OPTIONAL) with **no async tasks spawned**, eliminating non-determinism. Data flows through identical channel topology: raw price → evaluators → strategies → orders. Historical data stored as SQLite `.data` files (atomic write via `.part` rename) with description schema versioning.
**Source:** Drakkar-Software/OctoBot, GPL-3.0, https://github.com/Drakkar-Software/OctoBot
**Evidence:** 6,680★; `docs/content/developers/packages/backtesting.md`, `async-channel.md`. Synchronized mode is the parity mechanism: "replay events in a defined sequence without the non-determinism of concurrent tasks".
**Critique:** Elegant architectural parity — the bus *is* the contract. No separate backtest engine; just a deterministic driver. Whitelist timestamp mode handles sparse/social data. No published live-replay validation or cost-model detail in docs.
**Survives costs?** Unknown — docs don't detail fee/slippage/swap modeling in backtest.
**Next step:** Study `async_channel` synchronized mode for TradeLab's event bus: run live with async tasks, backtest with synchronized drain; same strategy code, zero logic divergence.

## Good places for future searches
- https://github.com/barter-rs/barter-rs — best audit/replica pattern; MIT licence; Rust enforce same code paths
- https://github.com/Lumiwealth/lumibot — Tier 3 live-replay validation discipline; broker-specific semantics; GPL-3.0
- https://github.com/blankly-finance/blankly — shared order-filter gate; event-based realism; LGPL-3.0
- https://github.com/coding-kitties/investing-algorithm-framework — only repo with CI-verified parity numbers (98.6%); dual-engine + portfolio sync; Apache-2.0
- https://github.com/Drakkar-Software/OctoBot — synchronized message bus = parity by construction; GPL-3.0