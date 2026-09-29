# Broker setup: demo accounts and API keys

This guide gets you everything the **BROKERS** section at the top of `.env` needs. It takes about 20 minutes, plus waiting for the app approval.

TradeLab talks to the brokers through the **cTrader Open API**. You don't install any trading program. You need three things:

| What | Where it comes from | Goes into `.env` |
|---|---|---|
| Two demo accounts (IC Markets = main, Pepperstone = backup) | the brokers' websites | account IDs (found later by the bot) |
| One Open API **app** | openapi.ctrader.com | `CTRADER_CLIENT_ID`, `CTRADER_CLIENT_SECRET` |
| One **token pair** that lets the app trade your accounts | the app's Playground | `CTRADER_ACCESS_TOKEN`, `CTRADER_REFRESH_TOKEN` |

**The key idea:** your **cTrader ID** is one login (your e-mail) that holds all your cTrader accounts, at every broker. One app plus one token therefore covers both brokers, **if you open both demos with the same e-mail address**.

---

## Step 1 · IC Markets demo (main)

1. Go to [icmarkets.com](https://www.icmarkets.com) → **Try a free demo** (or *Open demo account*).
2. Fill in the form:
   - Platform: **cTrader**
   - Account type: **Raw Spread**
   - Currency: **USD**
   - Leverage: the highest offered (EU accounts are capped at 1:30, which is fine)
   - Balance: the highest the form allows (aim for 1,000,000)
3. Use **your main e-mail**. If you have no cTrader ID yet, this creates one, and you set its password.
4. Open [app.ctrader.com](https://app.ctrader.com), log in with that e-mail and check that the demo account appears.
5. In cTrader, check that the account is **Hedging**, not Netting. You can see this in the account info or the account selector. The bot runs many strategies on the same symbol, and a netting account would merge their positions.

## Step 2 · Pepperstone demo (backup)

1. Go to [pepperstone.com](https://pepperstone.com) → **Try a free demo** (you may have to create a Pepperstone client-area login first).
2. Choose the same settings: **cTrader**, **Razor**, **USD**, the highest leverage and the highest balance.
3. Use the **same e-mail** as your cTrader ID.
4. Log in at [app.ctrader.com](https://app.ctrader.com) again. You should now see **both** demo accounts in the account list.

> If Pepperstone puts the account under a different cTrader ID (a different e-mail), that works too, but it needs a second app login. Tell the AI so the setup can be changed.

## Step 3 · Register the Open API app (once)

1. Go to [openapi.ctrader.com](https://openapi.ctrader.com) and log in with your **cTrader ID**.
2. Open **Applications** → **Add new app**.
3. Fill in:
   - Name: `TradeLab`
   - Description: `Personal automated trading research bot`
   - Redirect URI: `http://localhost:5055/callback` (used later by `tradelab broker login`)
4. Submit. The app's status is **Submitted** and then changes to **Active** after Spotware reviews it. This is often quick, but it can take a day or two.
5. When it is **Active**, click **Credentials** and copy:
   - Client ID → `CTRADER_CLIENT_ID`
   - Secret → `CTRADER_CLIENT_SECRET`

## Step 4 · Get the tokens (the Playground)

1. On the app's page, click **Playground**.
2. Choose the scope **trading**. The other scope, *accounts*, is read-only, and the bot couldn't place orders with it.
3. Click **Get token**. A cTrader login window opens: log in, **tick both demo accounts**, and allow access.
   When it asks what to allow, choose **"Access your accounts and trade"**:

   | Option | Choose? |
   |---|---|
   | Access info on your accounts | no: read-only, the Trader couldn't place orders |
   | Access any available account info | no |
   | **Access your accounts and trade** | **yes**: your own accounts, with trading |
   | Access any available account and trade | no: that's for apps that manage other people's accounts |
4. The Playground shows two long strings. Copy them:
   - Access token → `CTRADER_ACCESS_TOKEN` (valid for about 30 days)
   - Refresh token → `CTRADER_REFRESH_TOKEN`

About these tokens:
- The bot renews the access token by itself with the refresh token. Each renewal gives a **new** refresh token and makes the old one invalid, so the bot keeps the current pair in `data/brokers/ctrader/tokens.json`. The values in `.env` are only the starting point.
- **Don't** paste the same tokens into a second machine that runs at the same time (for example the future VPS Trader). The first renewal would log the other one out. Each machine gets its own tokens: repeat Step 4 for it.
- During development, one token pair in the repo's `.env` is enough. The Trader on this PC uses it, and the Lab gets its price history through the Trader (`LAB_BARS_SOURCE=trader`), so the Lab never logs in by itself. `tradelab broker check` / `accounts` log in with the same `.env` pair. Once the Trader has renewed it (about once a month), those two commands stop working until you paste a fresh pair; the Trader itself keeps working, because it keeps its renewed pair in its own volume.
- If the bot ever says the token is invalid, repeat Step 4 and paste the new pair.

## Step 5 · Fill in `.env`

The top of `.env` then looks like this:

```
BROKER=icmarkets
BROKER_BACKUP=pepperstone

CTRADER_CLIENT_ID=12345_AbCdEf...
CTRADER_CLIENT_SECRET=XyZ...
CTRADER_ACCESS_TOKEN=...
CTRADER_REFRESH_TOKEN=...

ICMARKETS_ACCOUNT_ID=
ICMARKETS_ENV=demo

PEPPERSTONE_ACCOUNT_ID=
PEPPERSTONE_ENV=demo
```

**Leave the two `_ACCOUNT_ID` lines empty for now.** The account ID the API needs (`ctidTraderAccountId`) is **not** the login number you see in cTrader. Once the broker layer exists, one command lists them:

```
tradelab broker accounts
```

It shows each account with its broker, login number, demo/live and the ID to paste. Then this command connects and prints the account, a live quote and the latency:

```
tradelab broker check
```

---

## Keep in mind

- **Never share or commit** the Client Secret or the tokens. `.env` and `data/` are git-ignored. If a secret leaks, open the app page on openapi.ctrader.com, create a new secret, and repeat Step 4.
- **Demo accounts expire** after about 90 days without activity. The main account trades every day. Open the backup in cTrader now and then, or place one small trade there.
- **Real money** needs more than `*_ENV=live`: the bot also requires `ALLOW_LIVE=true` and `mode: live` in `control/bot.yaml`. Keep all three off during research.
