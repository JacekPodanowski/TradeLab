# TradeLab tests

# Check strategy and config files

```
docker compose run --rm --no-deps tester pytest tests/unit
```

# Check web panel (API shapes, pages, login, review buttons)

```
docker compose run --rm --no-deps tester pytest tests/dashboard
```

# Check broker connection and live data (read-only)

```
docker compose up -d mt5
docker compose run --rm tester pytest tests/live -m live
```

# Check orders and positions on the demo account

```
docker compose run --rm tester pytest tests/live -m live_trading
```

# Run everything that runs without MT5

```
docker compose run --rm --no-deps tester pytest
```

---

## What each suite proves

| Suite | Needs | Proves | Status |
|---|---|---|---|
| `unit/test_strategy_files.py` | nothing | Every strategy file is valid TSF. It checks identity, scope and description, timeframes, params and tune bounds, durations, no hold-forever, anchor times on bar closes (`E_TF_TIME`), known functions and indicators, symbol mapping, override keys, and unique magic numbers | ✅ runs today |
| `unit/test_config_files.py` | nothing | `control/*.yaml` are sane, the portfolio matches the strategy folders, symbol groups are mapped, `.env.example` covers every compose variable, `.env` is git-ignored, ports avoid 3000/8000 | ✅ runs today |
| `dashboard/` | nothing | Web panel: every `/api` endpoint matches the documented shape (fixtures), all pages and HTMX fragments render, trade filters and drawer, no login on localhost / refusal on a public address, login page, session cookie, rate limiting, logout, Review POST (and cross-site POSTs refused), `control/portfolio.yaml` writer keeps comments and commits only that file | ✅ runs today |
| `live/test_connection.py` | `mt5` container | Bridge reachable, terminal connected, **demo** account, **hedging** mode, trading and Algo Trading allowed, USD account, bridge latency < 500 ms, broker clock offset = whole hours | ✅ runs today |
| `live/test_market_data.py` | `mt5` container | Every symbol used by the strategies exists and is tradable, has a live tick and ≥ 300 closed bars on every timeframe (sorted, aligned, OHLC sane). Warns when the minimum lot is too big for the per-trade risk | ✅ runs today |
| `live/test_order_lifecycle.py` | `mt5` container, open market | **Open** a market order with server SL/TP → **modify** SL → **close** → **read the result** from deal history. Two positions on one symbol (hedging), pending order place and cancel, invalid stops rejected (10016) with nothing opened | ✅ runs today |
| `trader/` | Phase 1 code | Position manager with `FakeBroker`: fills, rejections, requotes, SL/TP hit, break-even, trailing, time exit, flatten, weekend, reverse, duplicate-send protection | planned (Phase 1) |
| `trader/test_recovery_sleep.py` | Phase 1 code | Sleep gaps of 5 min to 3 days with open positions: offline closes found, overdue flatten, trailing catch-up, stale signals ignored | planned (Phase 1) |
| `golden/` | Phase 1 code | Fixed bar files → exactly the expected trades for every strategy × timeframe | planned (Phase 1) |
| `analyzer/` | Phase 2 code | Known datasets → known E, PF, drawdown, CI, fit table and findings; BRIEF stays under its size budget | planned (Phase 2) |
| `live/test_position_manager_live.py` | Phase 1 code + `mt5` | TradeLab's own executor and position manager against the real demo: open → break-even → trail → flatten → journal row matches the broker's deals | planned (Phase 1) |

## Safety of live trading tests

- They **refuse to run** unless the connected account is a DEMO account (`pytest` exits with code 3).
- They use the **minimum lot**, magic number `990001` and the comment `tl:test`, so they never touch the bot's own positions.
- A teardown closes every test position and cancels every test order, **even when a test fails**.
- They are never selected by a plain `pytest` run; you must pass `-m live_trading`.

## Connection details

- Tests run in the **`tester` container** (`docker/tests.Dockerfile`): Python 3.13 plus the MT5 client that matches the mt5 image ([marlonsc/mt5linux](https://github.com/marlonsc/mt5linux), gRPC, pinned commit). That client requires Python 3.13 exactly, so it isn't installed on Windows. The unit tests also run on any local Python 3.12+ with `pip install pytest pyyaml`.
- Inside Docker, the tests connect to `mt5:8001`. From outside Docker they connect to `localhost:18001` (`MT5_BRIDGE_HOST_PORT` in `.env`, bound to localhost only).
- To override the address, set `TEST_MT5_HOST` / `TEST_MT5_PORT`.
- If orders fail with `10027`, **Algo Trading** is off. Turn it on in the terminal (web view at http://localhost:3777, "Algo Trading" toolbar button).
- The trading tests pick a market that is open right now (crypto first, since it trades 24/7). If none is open, they skip.
