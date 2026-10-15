# VPS · 2026-10-15 11:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7m · restarts 0 · CPU 0.0% · mem 377 MiB of 1536 MiB (25%)
- **autoheal** running (healthy) · up 4d 16h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 16h · restarts 0 · CPU 0.0% · mem 30 MiB of 320 MiB (10%)
- **harvester** running · up 13h 2m · restarts 0 · CPU 200.7% · mem 575 MiB of 1024 MiB (56%)
- **lab-api** running (healthy) · up 7m · restarts 0 · CPU 1.0% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 7m · restarts 0 · CPU 0.0% · mem 84 MiB of 256 MiB (33%)
- **research** running · up 7m · restarts 0 · CPU 0.0% · mem 117 MiB of 5632 MiB (2%)
- **trader** running (healthy) · up 7m · restarts 0 · CPU 5.3% · mem 64 MiB of 256 MiB (25%)

## Disk
- data/: 5.53 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ fd42814 (code ac1bfed) · behind main 0 (as of the last fetch) · 12 changed tracked file(s)
- last fetch 10-15 11:25 UTC (0m ago) · HEAD last moved 10-15 11:23 UTC (2m ago)
- lock files: none

## Code each service runs
- analyzer ac1bfed · dashboard 7d3ab9f · lab-api ac1bfed · lab-sync ac1bfed · research ac1bfed · trader a21d698 · main's code ac1bfed

## Cron
- lab_ops: last 10-15 11:25 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-15 11:25 UTC (0m ago), exit 0, 2.5 s
- trader_autodeploy: last 10-15 11:07 UTC (19m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 11:25 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader ccb8d8398118 · Lab ccb8d8398118 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 11:25 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T11:26:02+00:00","checkout":{"behind":0,"branch":"main","changed":12,"code_commit":"ac1bfed","commit":"fd42814","head_moved":"2026-10-15T11:23:33+00:00","last_fetch":"2026-10-15T11:25:38+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ac1bfed","dashboard":"7d3ab9f","lab-api":"ac1bfed","lab-sync":"ac1bfed","research":"ac1bfed","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":377.0,"restarts":0,"service":"analyzer","state":"running","uptime_s":472},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":403691},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":30.4,"restarts":0,"service":"db","state":"running","uptime_s":317678},{"commit":null,"cpu_pct":200.73,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":575.0,"restarts":0,"service":"harvester","state":"running","uptime_s":46969},{"commit":null,"cpu_pct":1.01,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":0,"service":"lab-api","state":"running","uptime_s":472},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":84.4,"restarts":0,"service":"lab-sync","state":"running","uptime_s":472},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":117.2,"restarts":0,"service":"research","state":"running","uptime_s":472},{"commit":"a21d6984b525","cpu_pct":5.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":0,"service":"trader","state":"running","uptime_s":472}],"cron":{"lab_ops":{"at":"2026-10-15T11:25:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-15T11:25:04+00:00","exit":0,"seconds":2.5},"trader_autodeploy":{"at":"2026-10-15T11:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.53,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T11:25:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ccb8d8398118","bundle_pending":null,"lab_bundle":"ccb8d8398118","last_ok":"2026-10-15T11:25:36+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
