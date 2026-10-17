# VPS · 2026-10-17 00:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 12h 5m · restarts 3 · CPU 0.0% · mem 160 MiB of 1536 MiB (10%)
- **autoheal** running (healthy) · up 6d 4h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 5h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1m · restarts 1 · CPU 125.4% · mem 406 MiB of 1024 MiB (40%)
- **lab-api** running (healthy) · up 12h 6m · restarts 3 · CPU 1.6% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 12h 6m · restarts 3 · CPU 0.0% · mem 96 MiB of 256 MiB (38%)
- **research** running · up 12h 5m · restarts 3 · CPU 0.0% · mem 586 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 12h 38m · restarts 0 · CPU 0.8% · mem 161 MiB of 256 MiB (63%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ 3844145 (code 2dfbc32) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-17 00:16 UTC (0m ago) · HEAD last moved 10-17 00:15 UTC (1m ago)
- lock files: none

## Code each service runs
- analyzer 2dfbc32 · dashboard 7d3ab9f · lab-api 2dfbc32 · lab-sync 2dfbc32 · research 2dfbc32 · trader a21d698 · main's code 2dfbc32

## Cron
- lab_ops: last 10-17 00:16 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 00:15 UTC (2m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-17 00:07 UTC (10m ago), exit 0, 3.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 00:16 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader f7a6e02ad569 · Lab f7a6e02ad569 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-17 00:16 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T00:17:11+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"2dfbc32","commit":"3844145","head_moved":"2026-10-17T00:15:42+00:00","last_fetch":"2026-10-17T00:16:46+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2dfbc32","dashboard":"7d3ab9f","lab-api":"2dfbc32","lab-sync":"2dfbc32","research":"2dfbc32","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":159.8,"restarts":3,"service":"analyzer","state":"running","uptime_s":43503},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":536360},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.1,"restarts":0,"service":"db","state":"running","uptime_s":450347},{"commit":null,"cpu_pct":125.38,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":406.2,"restarts":1,"service":"harvester","state":"running","uptime_s":114},{"commit":null,"cpu_pct":1.56,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":3,"service":"lab-api","state":"running","uptime_s":43572},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":96.1,"restarts":3,"service":"lab-sync","state":"running","uptime_s":43575},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":586.4,"restarts":3,"service":"research","state":"running","uptime_s":43507},{"commit":"a21d6984b525","cpu_pct":0.85,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":160.8,"restarts":0,"service":"trader","state":"running","uptime_s":45505}],"cron":{"lab_ops":{"at":"2026-10-17T00:16:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T00:15:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-17T00:07:05+00:00","exit":0,"seconds":3.9}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T00:16:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f7a6e02ad569","bundle_pending":null,"lab_bundle":"f7a6e02ad569","last_ok":"2026-10-17T00:16:44+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
