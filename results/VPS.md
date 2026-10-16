# VPS · 2026-10-16 01:27 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10m · restarts 9 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 6h · restarts 0 · CPU 6.3% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 6h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 2h 2m · restarts 1 · CPU 0.0% · mem 96 MiB of 1024 MiB (9%)
- **lab-api** running (healthy) · up 10m · restarts 9 · CPU 0.2% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 10m · restarts 9 · CPU 0.0% · mem 93 MiB of 256 MiB (36%)
- **research** running · up 8m · restarts 9 · CPU 191.5% · mem 3004 MiB of 5632 MiB (53%)
- **trader** running (healthy) · up 14h 8m · restarts 0 · CPU 0.7% · mem 86 MiB of 256 MiB (34%)

## Disk
- data/: 5.58 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ fc213ca (code 06bbd01) · behind main 0 (as of the last fetch) · 14 changed tracked file(s)
- last fetch 10-16 01:26 UTC (0m ago) · HEAD last moved 10-16 01:22 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 06bbd01 · dashboard 7d3ab9f · lab-api 06bbd01 · lab-sync 06bbd01 · research 06bbd01 · trader a21d698 · main's code 06bbd01

## Cron
- lab_ops: last 10-16 01:26 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 01:25 UTC (2m ago), exit 0, 0.5 s
- trader_autodeploy: last 10-16 01:07 UTC (19m ago), exit 0, 4.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 01:26 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader d83201ba48c4 · Lab d83201ba48c4 · the same

## Research
- ON (default: default on) · queue 170 task(s), about 0.1 h · status 10-16 01:27 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T01:27:03+00:00","checkout":{"behind":0,"branch":"main","changed":14,"code_commit":"06bbd01","commit":"fc213ca","head_moved":"2026-10-16T01:22:15+00:00","last_fetch":"2026-10-16T01:26:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"06bbd01","dashboard":"7d3ab9f","lab-api":"06bbd01","lab-sync":"06bbd01","research":"06bbd01","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.7,"restarts":9,"service":"analyzer","state":"running","uptime_s":619},{"commit":null,"cpu_pct":6.31,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":454153},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":31.6,"restarts":0,"service":"db","state":"running","uptime_s":368140},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":95.7,"restarts":1,"service":"harvester","state":"running","uptime_s":7367},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.1,"restarts":9,"service":"lab-api","state":"running","uptime_s":622},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":93.2,"restarts":9,"service":"lab-sync","state":"running","uptime_s":623},{"commit":null,"cpu_pct":191.5,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":3004.4,"restarts":9,"service":"research","state":"running","uptime_s":536},{"commit":"a21d6984b525","cpu_pct":0.69,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":85.9,"restarts":0,"service":"trader","state":"running","uptime_s":50934}],"cron":{"lab_ops":{"at":"2026-10-16T01:26:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T01:25:02+00:00","exit":0,"seconds":0.5},"trader_autodeploy":{"at":"2026-10-16T01:07:05+00:00","exit":0,"seconds":4.0}},"disk":{"data_gb":5.58,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":170,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T01:27:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d83201ba48c4","bundle_pending":null,"lab_bundle":"d83201ba48c4","last_ok":"2026-10-16T01:26:24+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
