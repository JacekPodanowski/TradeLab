# TradeLab: Docker commands

Run every command from the project folder. Never run `docker compose down -v`: it deletes the Lab's database (the full trade history).

## The Trader and the Lab

TradeLab runs as two Docker stacks from this one repo:

- **The Trader** is the deployable trading bot: `deploy/trader/compose.yml` (project `tradelab-trader`, one container). It runs on this PC now and on a VPS later.
- **The Lab** is the powerful local unit: `docker-compose.yml` (project `tradelab`). It holds `db`, `lab-sync`, `research`, `harvester` (the free research agents: it mounts only `../WebHarvester`, [FREE_RESEARCH.md](FREE_RESEARCH.md)), `analyzer`, `dashboard` and `autoheal`.

The Lab always starts the connection. Every minute it checks the Trader's status (`TRADER_URL` in `.env`). Every 4 hours it collects the Trader's new trades and acknowledges them, so the Trader can delete them. It also sends the trading settings whenever `control/` or the strategies change. The Trader never calls the Lab; it only answers, with `TRADER_TOKEN`.

# Start the Trader

```
docker compose -f deploy/trader/compose.yml up -d --build
```

# Start the Lab

```
docker compose up -d --build
```

# Status

```
docker compose ps
docker compose -f deploy/trader/compose.yml ps
```

# The Trader as the Lab sees it

```
docker compose exec lab-sync tradelab trader status
```

# Trader logs (live)

```
docker compose -f deploy/trader/compose.yml logs -f trader
```

# Lab logs (last 200 lines)

```
docker compose logs --tail 200
```

# Check the broker connection

```
docker compose exec lab-sync tradelab broker check
```

# Find the account IDs for .env

```
docker compose exec lab-sync tradelab broker accounts
```

# Check the symbol names at the broker

```
docker compose exec lab-sync tradelab broker symbols icmarkets --fix
```

# Pause new trades (emergency)

```
docker compose exec lab-sync tradelab trader standby
```

# Resume trading

```
docker compose exec lab-sync tradelab trader resume
```

# Collect the Trader's trades now

```
docker compose exec lab-sync tradelab trader pull
```

# Send the settings to the Trader now

```
docker compose exec lab-sync tradelab trader push-config
```

# Research: status

```
docker compose exec research tradelab research status
```

# Research: pause for 3 hours

```
docker compose exec research tradelab research off --for 3h
```

# Research: follow the schedule again

```
docker compose exec research tradelab research auto
```

# Research: quiet hours on weekdays

```
docker compose exec research tradelab research add --days mon-fri --start 9 --end 16
```

# Research: the backfill grid

```
docker compose exec research tradelab research backfill
```

# The Trader updates itself

An hour after each routine run (00:07, 01:07, 03:07, 17:07, 18:07 UTC; the Inventor runs at 00:00 and 17:00, the Developer at 02:00, the Manager at 16:00 and 23:00),
`scripts/trader_autodeploy.py` checks whether `main` changed the Trader's code (`src/`, `config/`, `Dockerfile`,
`pyproject.toml`, `deploy/trader/`; `config/` since 2026-10-06: the image copies the broker symbol maps and the costs)
since its image was built (the image's `tradelab.code` label). If so, and the Trader holds no
position and no pending order, it builds the image from a clean checkout of `main` (`data/trader-build`, never the
working copy) and recreates the container; busy = it waits for the next slot. Strategies and `control/` don't need
it: the Lab sends them as the bundle. Windows Task Scheduler runs it every hour at :07 (task "TradeLab Trader
autodeploy"); the script itself picks the UTC hours, so daylight saving and a late start after sleep do no harm.
Each run is a line in `data/trader_autodeploy.log`.

```
.venv\Scripts\python scripts/trader_autodeploy.py --dry-run     what it would do now
.venv\Scripts\python scripts/trader_autodeploy.py --now         check and deploy now (still only when idle)
Get-ScheduledTask -TaskName "TradeLab Trader autodeploy" | Get-ScheduledTaskInfo      (PowerShell) its next run
```

# A crashed Lab service starts again

`restart: unless-stopped` gives up after a crash loop, and stops retrying while Docker Desktop is paused (2026-10-06:
lab-sync was down 3 hours). Windows Task Scheduler runs `scripts/lab_watchdog.py` every 5 minutes (task "TradeLab Lab
watchdog"): a TradeLab container that exited **with an error** is started again; one you stopped yourself (exit 0,
137, 143) is left alone. Each restart is a line in `data/lab_watchdog.log`. A broken `control/bot.yaml` no longer
crashes the workers: they keep its last good settings (`tradelab/botcfg.py`).

```
.venv\Scripts\python scripts/lab_watchdog.py --dry-run     what it would start now
```

# Restart the Trader

```
docker compose -f deploy/trader/compose.yml restart trader
```

# Stop

```
docker compose stop
docker compose -f deploy/trader/compose.yml stop
```

# Update after git pull

```
docker compose up -d --build
docker compose -f deploy/trader/compose.yml up -d --build
```

# Run the tests

```
docker compose exec lab-sync pytest
```

# Try everything without broker keys (fake cTrader server)

```
docker run --rm -p 127.0.0.1:5036:5036 tradelab:latest tradelab broker fake-server --host 0.0.0.0
```

Keys it accepts and its two accounts are listed at the top of `src/tradelab/broker/ctrader/fake_server.py`. Point a Trader at it with `CTRADER_URL=ws://host.docker.internal:5036`.

# Move the Trader to a VPS

1. On the PC, build the image and push it to your private registry:

   ```
   docker build --target trader -t ghcr.io/<you>/tradelab-trader:latest .
   docker push ghcr.io/<you>/tradelab-trader:latest
   ```

   Without a registry, copy the image over SSH instead: `docker save tradelab-trader | ssh vps docker load`.
2. On the VPS, make a folder with `deploy/trader/compose.yml` and a copy of the repo's `.env` (the same file the Lab uses). In that copy change `TRADER_NODE_NAME=vps1` and `TRADER_IMAGE=ghcr.io/<you>/tradelab-trader:latest`, and paste a fresh cTrader token pair ([BROKER.md → Get a new token pair](BROKER.md#get-a-new-token-pair-5-minutes)). There is one pair per app: from then on the VPS Trader holds it, and the PC's Trader must not log in with the old one (a standby Trader on the PC needs a handover design first: TODO.md, the VPS item). `TRADER_TOKEN` stays the same. Then run:

   ```
   docker compose pull && docker compose up -d
   ```

3. Make the VPS reachable from the Lab. The simplest way is Tailscale, which needs no public port. The alternative is HTTPS through the VPS's reverse proxy. Keep `TRADER_BIND=127.0.0.1` either way.
4. In the Lab's `.env`, set `TRADER_URL=https://…` (the VPS). To keep a standby Trader on the PC for failover, run the PC's Trader with `TRADER_START_MODE=standby` on port 8788 and set `TRADER_BACKUP_URL=http://host.docker.internal:8788`:

   ```
   TRADER_START_MODE=standby TRADER_PORT=8788 docker compose -p tradelab-trader-backup -f deploy/trader/compose.yml up -d
   ```

5. `docker compose up -d` (the Lab picks up the new `.env`).

# The VPS is down: the PC trades

```
docker compose exec lab-sync tradelab trader takeover
```

# The VPS is back: it trades again

```
docker compose exec lab-sync tradelab trader handback
```
