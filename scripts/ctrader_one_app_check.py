"""Do we need a second cTrader Open API app? The experiment (read only: no order is ever sent).

cTrader's answer (review@ctraderapi.com, 2026-10-21): one approved app supports many simultaneous connections.
What is not documented is what a token REFRESH does to other holders, so this checks it in stages. It prints
only OK / FAIL and error codes, never a token or secret. Credentials come from the environment:

  CTRADER_CLIENT_ID, CTRADER_CLIENT_SECRET     the one app
  CTRADER_ACCESS_TOKEN                         stage 1 (read only; refresh is never called)
  ONEAPP_A_ACCESS, ONEAPP_A_REFRESH            stage 2: a THROWAWAY pair from Playground grant 1
  ONEAPP_B_ACCESS, ONEAPP_B_REFRESH            stage 2: a THROWAWAY pair from Playground grant 2
  ONEAPP_ENV=demo                              (default)

Stage 1  two connections at once on the same access token: both app-auth and list accounts?
Stage 2  A and B are two separate grants of the same app and user. Refresh B, then ask: does A's access token
         still work? does A's refresh token still refresh? If yes, the logger can have its own pair from this
         same app and the second app is not needed. If no, one refresh logs the other out: keep the Trader as
         the only login (docs/BROKER.md) or ask Spotware for a second app under another reason.
Run stage 2 only with pairs made for the test, never the Trader's (the Trader's refresh token could die).

  python scripts/ctrader_one_app_check.py [--stage 1|2|all]
"""
from __future__ import annotations

import argparse
import asyncio
import os
import sys

from tradelab.broker.base import BrokerError
from tradelab.broker.ctrader import messages as M
from tradelab.broker.ctrader.client import CTraderClient, endpoint

ENV = os.environ.get("ONEAPP_ENV", "demo")


async def connect(app_id: str, app_secret: str) -> CTraderClient:
    c = CTraderClient(endpoint(ENV))
    await c.connect()
    await c.request(M.APPLICATION_AUTH_REQ, {"clientId": app_id, "clientSecret": app_secret})
    return c


async def accounts(c: CTraderClient, access: str) -> int:
    res = await c.request(M.GET_ACCOUNTS_BY_ACCESS_TOKEN_REQ, {"accessToken": access})
    return len(res["payload"].get("ctidTraderAccount") or [])


async def probe(app, access: str) -> str:
    """OK (n accounts) or the broker's error code, on a fresh connection."""
    c = None
    try:
        c = await connect(*app)
        return f"OK ({await accounts(c, access)} accounts)"
    except BrokerError as e:
        return f"FAIL {e.code}"
    finally:
        if c is not None:
            await c.close()


async def stage1(app, access: str) -> bool:
    print("Stage 1: two connections at once on one access token")
    c1, c2 = await asyncio.gather(connect(*app), connect(*app))
    try:
        n1, n2 = await asyncio.gather(accounts(c1, access), accounts(c2, access))
        n1b = await accounts(c1, access)            # the first still works after the second logged in
        print(f"  both connections list accounts: {n1}, {n2}, again on the first: {n1b}")
        return n1 == n2 == n1b and n1 > 0
    except BrokerError as e:
        print(f"  FAIL {e.code}")
        return False
    finally:
        await asyncio.gather(c1.close(), c2.close())


async def stage2(app, a, b) -> bool:
    print("Stage 2: refresh B, is A still alive?")
    print("  A before:", await probe(app, a[0]))
    print("  B before:", await probe(app, b[0]))
    c = await connect(*app)
    try:
        res = await c.request(M.REFRESH_TOKEN_REQ, {"refreshToken": b[1]})
        b_new = res["payload"]["accessToken"]
        print("  refreshed B: OK (B's old pair is now spent; this pair was for the test)")
    except BrokerError as e:
        print(f"  refresh of B FAIL {e.code}")
        return False
    finally:
        await c.close()
    a_access = await probe(app, a[0])
    b_old = await probe(app, b[0])
    b_now = await probe(app, b_new)
    print("  A's access token after B refreshed:", a_access)
    print("  B's OLD access token after its refresh:", b_old, "(info only)")
    print("  B's new access token:", b_now)
    c = await connect(*app)
    try:
        await c.request(M.REFRESH_TOKEN_REQ, {"refreshToken": a[1]})
        a_refresh = "OK"
    except BrokerError as e:
        a_refresh = f"FAIL {e.code}"
    finally:
        await c.close()
    print("  A's refresh token after B refreshed:", a_refresh)
    return a_access.startswith("OK") and a_refresh == "OK"


def need(*names: str) -> list[str]:
    got = [os.environ.get(n, "").strip() for n in names]
    if not all(got):
        sys.exit("missing in the environment: " + ", ".join(n for n, v in zip(names, got) if not v))
    return got


async def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--stage", choices=("1", "2", "all"), default="1")
    args = ap.parse_args()
    ok = True
    if args.stage in ("1", "all"):
        cid, sec, tok = need("CTRADER_CLIENT_ID", "CTRADER_CLIENT_SECRET", "CTRADER_ACCESS_TOKEN")
        ok &= await stage1((cid, sec), tok)
    if args.stage in ("2", "all"):
        cid, sec, a_acc, a_ref, b_acc, b_ref = need("CTRADER_CLIENT_ID", "CTRADER_CLIENT_SECRET", "ONEAPP_A_ACCESS",
                                                    "ONEAPP_A_REFRESH", "ONEAPP_B_ACCESS", "ONEAPP_B_REFRESH")
        ok &= await stage2((cid, sec), (a_acc, a_ref), (b_acc, b_ref))
    print("RESULT:", "one app is enough for this stage" if ok else "NOT shown to be enough")
    return 0 if ok else 2


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
