# CONNECTION: do we need a second cTrader Open API app?

**For the local agent on the owner's PC** (it has `.env` and the VPS; the cloud session has neither, and cannot reach cTrader). Written 2026-10-21 by a cloud session. Delete this file when the answer is in `docs/BROKER.md`.

## Why

The spread logger (`src/tradelab/broker/spreads.py`, `tradelab spreads log`) refuses the Trader's token pair and demands its own `SPREADS_CTRADER_*` pair from "a second Open API app", because a token refresh was assumed to log other holders out. cTrader **rejected our second app** (review@ctraderapi.com, 2026-10-21):

> You already have an approved Open API application. Any approved cTrader Open API application supports multiple connections, that allow simultaneous operation of 2 or more products.

So: can the logger (and anything else) use the **same app** instead? Two things to prove:

1. **Many connections, one access token, at once**: cTrader says yes.
2. **What a refresh does to the others**: undocumented. Forum: a 2022 staff reply says a refresh invalidates the previous access token; the help FAQ says a refresh token is valid until used or until you re-authorise. Whether two separate Playground grants of the same app give independent pairs is unconfirmed. This decides it.

## The test (read only: no order is ever sent; no token or secret is printed)

Script: `scripts/ctrader_one_app_check.py` (branch `ccr-6a547541-i5m0pg`, or on `main` if merged). Pull it first. It reads credentials from the environment; load `.env` into the shell yourself without printing it.

### Stage 1: safe, run it now

Two connections at once on the Trader's access token; it never refreshes.

```
python scripts/ctrader_one_app_check.py --stage 1
```

Needs `CTRADER_CLIENT_ID`, `CTRADER_CLIENT_SECRET`, `CTRADER_ACCESS_TOKEN`. Pass = `RESULT: one app is enough for this stage` (both connections list the same accounts, and the first still works after the second logged in).

> Do not run it on the PC while the VPS Trader is the one holding the pair if the pair is near expiry (the script does not refresh, so it is harmless otherwise).

### Stage 2: decides the question, needs two throwaway pairs

1. openapi.ctrader.com → Applications → the TradeLab app → Playground → scope **trading** → Get token, **twice** (two separate grants, both demo accounts ticked). Call them A and B. These are **throwaway: never the Trader's pair**.
2. Put them in the shell: `ONEAPP_A_ACCESS`, `ONEAPP_A_REFRESH`, `ONEAPP_B_ACCESS`, `ONEAPP_B_REFRESH` (plus the app's `CTRADER_CLIENT_ID` / `_SECRET`).
3. `python scripts/ctrader_one_app_check.py --stage 2`

It refreshes B, then checks: does **A's access token** still work, does **A's refresh token** still refresh. Paste the output (OK / FAIL lines only) into the report.

Note: authorising a third time later may or may not kill A/B; if stage 2 fails oddly, redo the two grants and try again once before concluding.

## Decision rules (written in advance)

| Result | Meaning | Do |
|---|---|---|
| Stage 1 FAIL | Even simultaneous use on one token breaks | Stop. Report to the owner; the Trader stays the only login. |
| Stage 1 pass, Stage 2 pass (A alive after B refreshed) | Separate grants of one app are independent | **No second app needed.** Make the logger use its own grant of the existing app: in `logger_credentials` keep `SPREADS_CTRADER_*` but let `CLIENT_ID` / `CLIENT_SECRET` default to the Trader's `CTRADER_CLIENT_*` (the guard against reusing the Trader's *refresh token* stays). Update `docs/BROKER.md` (lines 7-11 and the spread-logger section), `.env.example`, and the logger test in `tests/unit/test_spreads.py`. |
| Stage 1 pass, Stage 2 FAIL (A dies when B refreshes) | A refresh by one holder logs the others out | Keep the Trader as the only login. The logger must not log in: read spreads through the Trader (a `/quotes` or `/symbols` endpoint on `node/api.py`, like `/bars`) or drop the Pepperstone side. Put this in IDEAS.md as `PROPOSED` (new endpoint = owner's call). Update `docs/BROKER.md` with the finding. |

Either way, record the finding in `docs/BROKER.md` (one short paragraph, with the date) and remove the "second Open API application" wording that is now wrong, then run `python scripts/test_changed.py` before the commit.

## Never

Print or copy any token or secret; run stage 2 with the Trader's own pair; send any order; restart the Trader with positions open.
