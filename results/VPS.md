# VPS · 2026-10-25 02:21 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5m · restarts 10 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 6d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9m · restarts 32 · CPU 0.5% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 6d 9h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 32m · restarts 64 · CPU 7.4% · mem 396 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 9m · restarts 10 · CPU 0.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10m · restarts 10 · CPU 0.1% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 8m · restarts 10 · CPU 18.5% · mem 180 MiB of 6144 MiB (3%)
- **trader** running (healthy) · up 2d 15h · restarts 0 · CPU 1.0% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.3 of 95.8 GB used

## Checkout
- main @ ec1e29d (code 2a3e73b) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-25 02:20 UTC (0m ago) · HEAD last moved 10-25 02:16 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 02:20 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 02:20 UTC (0m ago), exit 0, 5.1 s
- trader_autodeploy: last 10-25 02:07 UTC (14m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 02:20 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader cb4ff8f6c03f · Lab cb4ff8f6c03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 02:21 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T02:21:03+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"2a3e73b","commit":"ec1e29d","head_moved":"2026-10-25T02:16:30+00:00","last_fetch":"2026-10-25T02:20:41+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.8,"restarts":10,"service":"analyzer","state":"running","uptime_s":306},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":554140},{"commit":null,"cpu_pct":0.48,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.1,"restarts":32,"service":"dashboard","state":"running","uptime_s":594},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.0,"restarts":0,"service":"db","state":"running","uptime_s":554140},{"commit":null,"cpu_pct":7.36,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":395.5,"restarts":64,"service":"harvester","state":"running","uptime_s":1976},{"commit":null,"cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":10,"service":"lab-api","state":"running","uptime_s":584},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.0,"restarts":10,"service":"lab-sync","state":"running","uptime_s":601},{"commit":null,"cpu_pct":18.5,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":180.3,"restarts":10,"service":"research","state":"running","uptime_s":537},{"commit":"efc9857b8379","cpu_pct":1.0,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.4,"restarts":0,"service":"trader","state":"running","uptime_s":230355}],"cron":{"lab_ops":{"at":"2026-10-25T02:20:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T02:20:06+00:00","exit":0,"seconds":5.1},"trader_autodeploy":{"at":"2026-10-25T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T02:21:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"cb4ff8f6c03f","bundle_pending":null,"lab_bundle":"cb4ff8f6c03f","last_ok":"2026-10-25T02:20:38+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
