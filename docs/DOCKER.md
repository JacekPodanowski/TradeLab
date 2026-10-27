# TradeLab: Docker commands

Run every command from the project folder. Never run `docker compose down -v`: it deletes the Lab's database (the full trade history).

## The Trader and the Lab

TradeLab runs as one Docker compose project, `tradelab` (`docker-compose.yml`), on the VPS and on the PC (owner,
2026-10-10: the VPS Manager shows it as one app, the Trader inside it):

- **The Trader** is the deployable trading bot: the `trader` service (one container, code baked into its image).
- **The Lab** is everything else: `db`, `lab-sync`, `research`, `harvester` (the free research agents: it mounts only `../WebHarvester`, [FREE_RESEARCH.md](FREE_RESEARCH.md)), `analyzer`, `dashboard` (the panel: profiles `panel` and `vps`; it runs on the VPS since 2026-10-17 on the Tailscale address, http://vps1:7777, [VPS.md](VPS.md#the-panel-on-the-vps-owner-2026-10-17); `lab-api` is a `vps`-profile service for the CLI) and `autoheal`. The Lab's own services (`db`, `lab-sync`, `research`, `analyzer`) are in the `lab` and `vps` profiles: the VPS runs them, the PC doesn't (`lab` alone = a PC Lab for development). The PC runs only `helper` (profile `helper`: the PC lends its cores to the VPS Lab, [VPS.md](VPS.md#the-pc-helps-phase-2)): `COMPOSE_PROFILES=helper`.

**One token pair serves one Trader.** The VPS runs the Trader and the harvester 24/7: both are in the `vps` compose
profile, which only the VPS switches on (`COMPOSE_PROFILES=vps` in `.env.vps`). On the PC a plain
`docker compose up -d` starts only what `COMPOSE_PROFILES` names (on the PC the helper). The PC's Lab never commits or pushes; it only fetches
`main` and fast-forwards when nothing local is in the way (`LAB_MODE=local`, `gitsync.follow`). The PC's Trader is for
emergencies only ([VPS.md](VPS.md#the-emergency-trader-on-the-pc-manual-only)).

The Lab always starts the connection. Every minute it checks the Trader's status (`TRADER_URL` in `.env`). Every 4 hours it collects the Trader's new trades and acknowledges them, so the Trader can delete them. It also sends the trading settings whenever `control/` or the strategies change. The Trader never calls the Lab; it only answers, with `TRADER_TOKEN`.

# Start everything (the VPS)

```
docker compose up -d --build
```

# Start the Lab without the Trader (the PC)

```
docker compose up -d --build db lab-sync research harvester analyzer dashboard autoheal
```

# Status

```
docker compose ps
```

# The Trader as the Lab sees it

```
docker compose exec lab-sync tradelab trader status
```

# Trader logs (live)

```
docker compose logs -f trader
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

An hour after each routine run (00:07, 03:07, 08:07, 15:07, 18:07 UTC; the Inventor runs at 23:00 and 11:00, the Developer at 02:00 and 14:00, the Keeper at 22:00 and 10:00 UTC, the Executor at 01:00, 07:00, 13:00 and 17:00),
`scripts/trader_autodeploy.py` checks whether `main` changed the Trader's code (`src/`, `config/`, `Dockerfile`,
`pyproject.toml`; `config/` since 2026-10-06: the image copies the broker symbol maps and the costs)
since its image was built (the image's `tradelab.code` label). If so, and the Trader holds no
position and no pending order, it builds the image from a clean checkout of `main` (`data/trader-build`, never the
working copy) and recreates the container; busy = it waits for the next slot. Strategies and `control/` don't need
it: the Lab sends them as the bundle. **On the VPS** cron runs it every hour at :07 (docs/VPS.md); the script itself
picks the UTC hours. Anywhere else it refuses (it would start a second Trader); the PC's old Windows task "TradeLab
Trader autodeploy" is disabled.
Each run is a line in `data/trader_autodeploy.log`.

```
python3 scripts/trader_autodeploy.py --dry-run     (on the VPS) what it would do now
python3 scripts/trader_autodeploy.py --now         (on the VPS) check and deploy now (still only when idle)
python3 scripts/trader_autodeploy.py --force       (on the VPS) the hard way: deploy now even with open positions (owner only, demo)
```

# A crashed Lab service starts again

`restart: unless-stopped` gives up after a crash loop, and stops retrying while Docker Desktop is paused (2026-10-06:
lab-sync was down 3 hours). On the VPS cron runs `scripts/lab_watchdog.py` every 5 minutes ([VPS.md](VPS.md); the PC's
old Windows task is disabled): a TradeLab container that exited **with an error** is started again; one you stopped yourself (exit 0,
137, 143) is left alone. Each restart is a line in `data/lab_watchdog.log`. A broken `control/bot.yaml` no longer
crashes the workers: they keep its last good settings (`tradelab/botcfg.py`).

```
python3 scripts/lab_watchdog.py --dry-run     (on the VPS) what it would start now
```

# Restart the Trader

```
docker compose restart trader
```

# Stop

```
docker compose stop              # everything, the Trader included
docker compose stop trader       # only the Trader
```

# Update after git pull

```
docker compose up -d --build     # the VPS (the Trader also updates itself: above)
```

# The PC helper: start and stop

The helper runs on the PC only when you start it by hand. Nothing starts it at logon, and Docker doesn't start it
on its own (`restart: no`).

**How to start it**

1. Open PowerShell and go to the TradeLab folder:
   ```
   cd C:\Users\Jacek\Stuff\Sprzety\TradeLab
   ```
2. Start the helper and its load sampler (`pc_load.py`):
   ```
   powershell -NoProfile -ExecutionPolicy Bypass -File scripts\helper_up.ps1
   ```
   It starts `pc_load.py` first and waits until it writes its data, then builds and starts the `tradelab-helper`
   container. It ends with `Helper running; pc_load.py running.` If anything fails, it stops the sampler again and shows an error.

**How to stop it**

1. In the same PowerShell window (still in the TradeLab folder):
   ```
   powershell -NoProfile -ExecutionPolicy Bypass -File scripts\helper_down.ps1
   ```
   It stops the container first, which gives the helper 60 s to hand its tasks back to the VPS. Then it stops
   `pc_load.py`. It ends with `Helper stopped; pc_load.py stopped.`

**Checking it**

```
docker compose --profile helper ps          # is the helper running?
docker compose logs --tail 20 helper        # what the helper is doing
```

**What the log tells you**

- `scripts/pc_load.py is not running`: the helper stopped itself, because without the sampler it can't see that
  you're at the PC. Its container stays off. Start it with `helper_up.ps1`.
- No such message while it runs: the helper follows you at the PC (`light`, `backoff`, `away`). The details are in
  [VPS.md](VPS.md#the-pc-helps-phase-2).

# Run the tests

```
docker compose exec lab-sync pytest
```

# Try everything without broker keys (fake cTrader server)

```
docker run --rm -p 127.0.0.1:5036:5036 tradelab:latest tradelab broker fake-server --host 0.0.0.0
```

Keys it accepts and its two accounts are listed at the top of `src/tradelab/broker/ctrader/fake_server.py`. Point a Trader at it with `CTRADER_URL=ws://host.docker.internal:5036`.

# The VPS (24/7: the Lab, the Trader, the WebHarvester)

One compose file serves the PC and the VPS: `LAB_MODE` and the limits `LAB_CORES`,
`LAB_RAM_MB`, `LAB_DISK_GB` in `.env`. The move, the settings, cron and the manual emergency Trader on the PC:
[VPS.md](VPS.md).
