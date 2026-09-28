# TradeLab: Docker commands

Run every command from the project folder. Technical details are below the commands.

---

# Start everything

```
docker compose up -d --build
```

# Start MT5 and database only (works today, before the bot code exists)

```
docker compose up -d mt5 db autoheal
```

# Start web panel (sample data until the analyzer exists)

```
docker compose --profile preview stop panel-preview
docker compose up -d --build dashboard
```

# Run web panel without Docker (development, sample data)

```
pip install -e ".[test]"
$env:DASHBOARD_FIXTURES=1; uvicorn tradelab.dashboard.app:app --port 7777
```

# Start static design prototype instead of the panel (same port)

```
docker compose stop dashboard
docker compose --profile preview up -d panel-preview
```

# Set web panel password (only for DASHBOARD_AUTH=login on a server)

```
docker compose run --rm --no-deps dashboard tradelab dashboard set-password
```

# Rebuild MT5 and tester images from scratch

```
docker compose build --no-cache --pull mt5
docker compose --profile tools build --no-cache tester
```

# See the MT5 terminal (screenshot of its invisible display)

```
docker compose exec mt5 bash -c "apt-get update -qq && apt-get install -y -qq x11-apps imagemagick >/dev/null; xwd -root -display :99 -silent | convert xwd:- png:/tmp/mt5.png"
docker cp tradelab-mt5:/tmp/mt5.png mt5-screen.png
start mt5-screen.png
```

# Open web panel

```
start http://localhost:7777
```

# Status

```
docker compose ps
```

# Bot logs (live)

```
docker compose logs -f bot
```

# All logs (last 200 lines)

```
docker compose logs --tail 200
```

# Stop

```
docker compose stop
```

# Start again after stop

```
docker compose start
```

# Restart the bot

```
docker compose restart bot
```

# Restart MT5 terminal

```
docker compose restart mt5
```

# New demo account, guided (IC Markets or any broker)

```
powershell -ExecutionPolicy Bypass -File scripts\new-account.ps1
```

# List old and new demo accounts

```
type data\accounts.log
```

# Stop and remove containers (data is kept)

```
docker compose down
```

# Update after git pull (rebuild bot image)

```
docker compose up -d --build bot analyzer dashboard
```

# Update database and autoheal images

```
docker compose pull db autoheal
docker compose up -d db autoheal
```

# Rebuild the MT5 image (after changing the pinned commit)

```
docker compose build mt5
docker compose up -d mt5
```

# Validate all strategies

```
docker compose exec bot tradelab validate strategies/
```

# Backtest a strategy

```
docker compose exec analyzer tradelab backtest london_breakout@v1 --from 2025-01-01
```

# Run analysis now (rebuild results/)

```
docker compose exec analyzer tradelab analyze
```

# Publish results to git now

```
docker compose exec analyzer tradelab publish
```

# Pause new trades (emergency)

```
docker compose exec bot tradelab pause
```

# Resume trading

```
docker compose exec bot tradelab resume
```

# Run wake-up recovery now

```
docker compose exec bot tradelab resync
```

# Check after sleep / hibernation

```
docker compose ps
docker compose logs --since 30m bot
```

# Test strategy and config files

```
docker compose run --rm --no-deps tester pytest tests/unit
```

# Test broker connection and live data

```
docker compose up -d mt5
docker compose run --rm tester pytest tests/live -m live
```

# Test placing, modifying and closing orders (demo only)

```
docker compose run --rm tester pytest tests/live -m live_trading
```

# Rebuild the test container (after changing docker/tests.Dockerfile)

```
docker compose build tester
```

# Run all tests inside the bot container

```
docker compose run --rm bot pytest
```

# Run position-manager / trader tests only

```
docker compose run --rm bot pytest tests/trader
```

# Database shell

```
docker compose exec db psql -U tradelab -d tradelab
```

# Backup database

```
docker compose exec db sh -c 'pg_dump -U "$POSTGRES_USER" -d "$POSTGRES_DB" -Fc -f /tmp/tradelab.dump'
docker compose cp db:/tmp/tradelab.dump ./backups/tradelab-$(Get-Date -Format yyyy-MM-dd).dump
```

# Restore database (replace FILE with your backup name)

```
docker compose stop bot analyzer dashboard
docker compose cp ./backups/FILE.dump db:/tmp/restore.dump
docker compose exec db sh -c 'pg_restore -U "$POSTGRES_USER" -d "$POSTGRES_DB" --clean /tmp/restore.dump'
docker compose start bot analyzer dashboard
```

# Shell inside the bot

```
docker compose exec bot bash
```

# CPU and RAM usage

```
docker stats --no-stream
```

# Free disk space (safe)

```
docker image prune -f
docker builder prune -f
```

# Disk usage

```
docker system df
```

# Reinstall MT5 from scratch (keeps trade data)

```
docker compose stop mt5
docker compose rm -f mt5
docker volume rm tradelab_mt5_config
docker compose up -d mt5
```

# Check ports 7777 / 18001 are free

```
netstat -ano | findstr ":7777 :18001"
```

---

## Technical details

### Services

| Service | Container | What it is | Address |
|---|---|---|---|
| `mt5` | `tradelab-mt5` | Slim headless MT5 (Wine 10, 64-bit) + gRPC bridge on 8001 (also localhost:18001 for tests) | no web view; see "See the MT5 terminal" |
| `db` | `tradelab-db` | PostgreSQL journal | internal only |
| `bot` | `tradelab-bot` | Live trading engine, applies `control/` from git | – |
| `analyzer` | `tradelab-analyzer` | Nightly analysis, evolution, research jobs, git publishing | – |
| `dashboard` | `tradelab-dashboard` | Web panel ([docs/FRONTEND.md](docs/FRONTEND.md)); sample data while `DASHBOARD_FIXTURES=1` | http://localhost:7777 |
| `autoheal` | `tradelab-autoheal` | Restarts containers whose healthcheck fails | – |

`db` and `autoheal` use ready-made images. `mt5` is TradeLab's own **slim image** (`docker/mt5`, about 2 GB instead of the ~10 GB desktop image): Debian slim + Wine 10.0 (64-bit only) + an invisible display + Windows Python with the gRPC bridge. It has no web desktop; to see the terminal, take a screenshot (command above).

Ports are bound to `127.0.0.1`, so they can't be reached from other devices on your network. To change them, edit `MT5_WEB_PORT` / `DASHBOARD_PORT` in `.env`.

### One-time setup

1. Install Docker Desktop with the WSL2 backend.
2. In Docker Desktop, turn on Settings → General → "Start Docker Desktop when you sign in", so TradeLab comes back after a reboot.
3. In Settings → Resources, give Docker at least 6 GB RAM and 30 GB disk. The MT5 image is about 2 GB.
4. Fill in `.env`: every line under a `PASTE` comment.
5. The first `mt5` start takes about 5 minutes, because it installs Wine and MT5 into the `mt5_config` volume. After that it starts in seconds.

### Data and volumes

| Volume | Contains | Deleting it means |
|---|---|---|
| `tradelab_pg_data` | The whole trade journal | **All trading history is lost.** Never delete it without a backup |
| `tradelab_mt5_config` | Wine + MT5 install + login | MT5 reinstalls itself on the next start. No trade data is lost |

Never run `docker compose down -v`: it deletes both volumes.

### Sleep and hibernation

Nothing to do. Containers resume, the bot runs its recovery procedure (README §9), and every position had a stop-loss on the broker's server while the PC slept. If Docker Desktop didn't come back, start it and all containers restart by themselves (`restart: unless-stopped`). In the logs, look for `GAP`, `RECOVER` and `RECONNECT`.

### Troubleshooting

| Problem | Fix |
|---|---|
| `port is already allocated` | Change `MT5_WEB_PORT` / `DASHBOARD_PORT` in `.env`, then start again |
| MT5 not logged in | Check `MT5_LOGIN`, `MT5_PASSWORD`, `MT5_SERVER` in `.env`, then `docker compose up -d --force-recreate mt5`; take a screenshot to see the terminal's Journal |
| Bot logs `BRIDGE_TMO` | Restart MT5, wait about 1 minute, then restart the bot |
| A container keeps restarting | Check `docker compose logs --tail 100 <service>` and look for the first error |
| Times look wrong after sleep | The bot uses broker time automatically. To fix the WSL clock as well: `wsl --shutdown`, then restart Docker Desktop |
| "A debugger has been found running in your system" | MetaQuotes' anti-debug check. Keep Wine at **10.0** (Wine 11 triggers it) and keep `cap_add: SYS_PTRACE` + `seccomp:unconfined` on the mt5 service |
| Tests or tools can't reach the bridge | The bridge listens on IPv6 inside Wine; `socat` exposes it on 8001. Check `docker compose logs mt5` for `exposing bridge on port 8001` |

### Moving to a server later

```
git clone <your private repo> tradelab
cd tradelab
cp .env.example .env
nano .env
docker compose up -d --build
```

On a server, set `DASHBOARD_AUTH=login` in `.env` and set the password once (command above). Then reach the panel through an SSH tunnel instead of opening ports to the internet:

```
ssh -L 7777:localhost:7777 user@server
```
