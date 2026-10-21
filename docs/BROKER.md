# The broker connection

TradeLab talks to the brokers through the **cTrader Open API** (JSON over WebSocket). The setup is done (2026-09-29): one Open API app, two demo accounts (IC Markets = main, Pepperstone = backup), both hedging, both under one cTrader ID. This page is for running it: who logs in with what, and what to do when something breaks.

## Who logs in

**Only the Trader.** cTrader gives one token pair per Open API app (owner, 2026-09-30), and each renewal (about once a month) returns a new refresh token and kills the old one, so two programs holding the same pair would log each other out. The Trader holds the pair (`CTRADER_ACCESS_TOKEN`, `CTRADER_REFRESH_TOKEN`, with the app's `CTRADER_CLIENT_ID`, `CTRADER_CLIENT_SECRET`) and keeps the renewed pair in its Docker volume (`trader_data`).

The **Lab never logs in to the broker.** All its history (the bar cache, the hourly top-up, the backfill, `scripts/history_download.py`) comes through the Trader's `GET /bars`. That uses the Trader's request budget (5 history requests a second per connection), which is why the top-up is a few requests an hour and the bulk download runs one symbol at a time with a 1-second pause. When the Trader is down, the Lab gets no new bars: the stale-data alert fires after 2 h, and the next top-up fills the gap.

The values in `.env` are only where the Trader starts. After its first renewal it uses its own saved pair, so an old pair in `.env` is harmless until you reset the Trader's storage. A second Open API application is not needed (cTrader refused one, 2026-10-21: any approved app supports several connections): anything else that needs prices (the spread logger) reads them through the Trader's login, below.

## Get a new token pair (5 minutes)

When the broker says the token is invalid, or the Trader moves to a new home:

1. [openapi.ctrader.com](https://openapi.ctrader.com) → **Applications** → the TradeLab app → **Playground**.
2. Scope **trading** → **Get token** → log in → tick **both demo accounts** → choose **"Access your accounts and trade"**.
3. Copy the access token and the refresh token into the Trader's `.env` (`CTRADER_ACCESS_TOKEN`, `CTRADER_REFRESH_TOKEN`).
4. Restart the Trader: `docker compose up -d trader`.

Never let two programs log in with the pair at the same time (for example the PC's Trader and a VPS Trader).

## Checks

| Command | Shows |
|---|---|
| `tradelab broker list` | the profiles, which are configured, main / backup |
| `tradelab broker accounts` | every account the token reaches, with the ID for `.env` (the `account id` column, **not** the login number) |
| `tradelab broker check [name]` | connect, account (demo, hedging, trading allowed), a quote, latency |
| `tradelab broker symbols [name] [--fix]` | every profile symbol exists at the broker |
| `pytest tests/live -m live` / `-m live_trading` | the read-only and the order tests on the demo |

## When something breaks

| Symptom | Cause | Fix |
|---|---|---|
| `CH_CTID_TRADER_ACCOUNT_NOT_FOUND` | `*_ACCOUNT_ID` holds the login number | `tradelab broker accounts`, paste the `account id` |
| `CH_ACCESS_TOKEN_INVALID` for one program | its pair was renewed elsewhere or expired | a new pair for that program (above) |
| `BLOCKED_PAYLOAD_TYPE: You are being rate limited` | too many requests on one connection | the Trader retries once; keep history on the Lab's connection |
| `INCORRECT_BOUNDARIES` on deals | a deal window over a week, or ending at the server's clock (~1 s behind ours) | handled in the adapter (2026-09-30) |
| A demo account is gone (≈ 90 days without activity) | expired | open a new demo, `tradelab broker accounts`, new ID in `.env`; the history continues (a new account epoch) |

## The spread logger (T-136)

`tradelab spreads log` measures both brokers side by side (read only, never an order): every minute the bid and ask of every symbol both profiles map (control/symbols.yaml's active list), once a day the swaps; every hour `results/brokers/spreads.csv` (broker, symbol, New York hour: median and p90 spread, swaps) and `results/brokers/SPREADS.md` (both against config/costs.yaml). **It never logs in** (2026-10-21, owner): the prices come from the Trader's own connections through `GET /quotes` (`node/quotes.py`). Switch: `tradelab spreads on` / `off` (the Trader saves it, no restart; **off by default**). From anywhere, no token needed: `tradelab ops ask spreads_on --wait` (or `spreads_off`). On, the Trader watches the symbols on its own broker and opens a second connection to the other one (Pepperstone) on the **same token file**, which never renews the pair (only the Trader does). Off, it unsubscribes and closes that connection: nothing is held. `tradelab spreads log` polls `/quotes` every minute (`TRADER_URL`, `TRADER_TOKEN`); it logs nothing while the Trader has it off. Swaps are read only on the older own-pair route (`tradelab spreads log --own-pair`, `SPREADS_CTRADER_*`, a second Open API app). `tradelab spreads summary` rewrites the summary now. On the VPS it waits for its compose service (IDEAS.md I-025).

## Keep in mind

- **Hedging accounts only**: many variants hold positions on one symbol; a netting account would merge them.
- **Balance**: the demo's 1,000,000 is margin headroom; results are in R with a fixed $100 risk, so the balance doesn't change them.
- **Real money** needs `*_ENV=live`, `mode: live` in `control/bot.yaml` **and** `ALLOW_LIVE=true` in `.env` (only you). Without all three the Trader refuses a live account and stands by (`LIVE_LOCKED`).
- **Never share or commit** the client secret or any token. If one leaks: a new secret on the app page, then new pairs for both programs.
