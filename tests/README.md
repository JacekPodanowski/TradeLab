# TradeLab tests

# Which tests to run (agents: read CLAUDE.md, Rules of work 10)

```
python scripts/test_changed.py          # only the tests your change reaches, in parallel (the check before a commit)
python scripts/test_changed.py --list   # what it picked and why
python scripts/test_changed.py --fast   # also skip the slow tests (tests/slow_tests.txt)
python scripts/test_changed.py --full   # everything, in parallel (~3.5 min; --full --fast ~70 s)
```

# Check strategy and config files

```
docker compose exec lab-sync pytest tests/unit
```

# Check web panel (API shapes, pages, login, review buttons)

```
docker compose exec lab-sync pytest tests/dashboard
```

**Every test sees a plain machine** (tests/conftest.py `_not_the_lab`): LAB_MODE, LAB_URL, LAB_VPS_HOST, LAB_API_PORT and LAB_TOKEN are cleared and TRADELAB_HARVESTER points at an empty path, so the nightly run inside a Lab container reads none of the Lab's own state; a test that needs one sets it with monkeypatch.

# Check the Trader and the Lab together (real HTTP, fake cTrader broker)

```
docker compose exec lab-sync pytest tests/node
```

# Check broker connection and live data (read-only; needs the broker keys in .env)

```
docker compose exec lab-sync pytest tests/live -m live --broker icmarkets
```

# Check orders and positions on the demo account

```
docker compose exec lab-sync pytest tests/live -m live_trading --broker icmarkets
```

# Run everything that runs without the broker (the live tests skip)

```
docker compose exec lab-sync pytest
```

# Run everything, the live tests too

```
docker compose exec -e TRADELAB_LIVE_TESTS=1 lab-sync pytest
```

---

## What each suite proves

| Suite | Needs | Proves | Status |
|---|---|---|---|
| `unit/test_strategy_files.py` | nothing | Every strategy file is valid TSF. It checks identity, scope and description, timeframes, params and tune bounds, durations, no hold-forever, anchor times on bar closes (`E_TF_TIME`), known functions and indicators, symbol mapping, override keys, and unique magic numbers | ✅ runs today |
| `unit/test_config_files.py` | nothing | `control/*.yaml` are sane, the portfolio matches the strategy folders, symbol groups are mapped, `.env.example` covers every compose variable, `.env` is git-ignored, ports avoid 3000/8000 | ✅ runs today |
| `dashboard/` | nothing | Web panel: every `/api` endpoint matches the documented shape (fixtures), all pages and HTMX fragments render, trade filters and drawer, no login on localhost / refusal on a public address, login page, session cookie, rate limiting, logout, Review POST (and cross-site POSTs refused), `control/portfolio.yaml` writer keeps comments and commits only that file | ✅ runs today |
| `unit/test_ctrader_adapter.py` | nothing | The cTrader adapter against a **fake cTrader server** (local WebSocket, JSON): app and account auth, wrong secret refused, expired token refreshed and the rotated pair saved, new `.env` tokens win over the saved file, account list, symbol mapping per broker, bar decoding (low + deltas, closed bars only, paging past the server's cap), market order with relative SL/TP, modify, close, deals, hedging, pending order and cancel, bad stops / volume / market closed, reconnect after a drop, missing keys named | ✅ runs today |
| `unit/test_trader_store.py` | nothing | The Trader's journal: acknowledgements need a matching count and checksum, recent rows and open positions are kept, unacknowledged rows are never deleted, `store_id`; the settings bundle (what's in it, disabled families and pruned versions left out, damage detected); the Lab's pull slots | ✅ runs today |
| `unit/test_research_schedule.py` | nothing | Research mode as a pure function: default on/off, quiet windows, past-midnight windows, `24:00`, one-offs beat recurring, overrides with and without `until`, the DST switch, pruning; the config writer commits only `control/research.yaml`; bad input refused | ✅ runs today |
| `unit/test_backfill.py` | nothing | Backfill: full-month periods, queue order (1Y first, then 3Y; 5Y and 10Y only behind a promising 3Y; new versions jump; failed retried once; done cells never re-run), dates fixed across a pause, checkpoint and resume after a pause, no engine = bars cached and the cell waits, an absent Trader pauses without burning retries, the bar cache fetches only missing ranges, the worker runs when ON and pauses when OFF | ✅ runs today |
| `node/` | nothing | **The Trader and the Lab over real HTTP** (uvicorn threads, fake cTrader behind the Trader): token required, the Trader connects and records, the Lab collects and acknowledges and the Trader deletes (except open positions), repeated pulls add nothing, wrong checksums delete nothing, bundles applied at the next minute or refused, standby / resume, another Trader's new position forces standby, `/bars`, offline alert and recovery, the worker tick, takeover and handback | ✅ runs today |
| `dashboard/test_research_trader_pages.py` | nothing | The Research and Trader pages: render, pause / windows / default write `control/research.yaml` and commit only it, invalid times refused, JSON API shapes, cross-site writes refused, the backfill grid, the Trader card from the Lab's state | ✅ runs today |
| `live/` | broker keys in `.env` | The same checks on any broker through the `Broker` interface: connection, **demo** account, **hedging** mode, every strategy symbol exists, ≥ 300 clean closed bars on every timeframe, and an order lifecycle (open with SL/TP → modify → close → read the deal; hedging; pending place and cancel; invalid stops rejected). Checked against the fake server; they skip until the keys are in `.env` | ✅ ready, needs keys |
| `execution/` | Phase 1 code | Position manager with `FakeBroker`: fills, rejections, requotes, SL/TP hit, break-even, trailing, time exit, flatten, weekend, reverse, duplicate-send protection | planned (Phase 1) |
| `execution/test_recovery_sleep.py` | Phase 1 code | Sleep gaps of 5 min to 3 days with open positions: offline closes found, overdue flatten, trailing catch-up, stale signals ignored | planned (Phase 1) |
| `golden/` | Phase 1 code | Fixed bar files → exactly the expected trades for every strategy × timeframe | planned (Phase 1) |
| `unit/test_analyzer.py`, `dashboard/test_analyzer_source.py` | nothing | Known journal rows → known E, PF, drawdown, day-clustered CI, fit table, flags, NEEDS_ACTION, shadow outcomes; every report within its size budget; the panel's endpoints on a real analyzer run | ✅ (2026-09-30); segment findings later |
| `live/test_position_manager_live.py` | Phase 1 code + broker demo | TradeLab's own executor and position manager against the real demo: open → break-even → trail → flatten → journal row matches the broker's deals | planned (Phase 1) |

## Safety of live trading tests

- They **refuse to run** unless the connected account is a DEMO account (`pytest` exits with code 3).
- They use the **minimum lot**, the label `tl:test` and the comment `TEST: TradeLab live test, not a strategy trade` (visible in cTrader), so they are clearly test trades: the Trader never takes them for its own or another Trader's (the label names no Trader), and they never become strategy trades in the journal or `results/`.
- A teardown closes every test position and cancels every test order, **even when a test fails**.
- A plain `pytest` skips them; run them with `-m live` (read-only), `-m live_trading`, or all with `TRADELAB_LIVE_TESTS=1`. Without the broker keys in `.env` they skip anyway. All 22 passed on the IC Markets demo on 2026-09-30.

## Connection details

- Tests run inside any running Lab container (the Lab image includes pytest: `docker compose exec lab-sync pytest`), or on any local Python 3.12+ after `pip install -e .[test]` (Windows: `.venv\Scripts\python -m pytest`). There is no separate tester container any more.
- Live tests read the broker keys from `.env` ([docs/BROKER.md](../docs/BROKER.md)) and pick the broker with `--broker <name>` (default: `BROKER` from `.env`).
- The trading tests pick a market that is open right now (crypto first, since it trades 24/7). If none is open, they skip.
