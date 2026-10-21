# VPS · 2026-10-21 03:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 12m · restarts 3 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 15m · restarts 16 · CPU 0.3% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 2d 11h · restarts 0 · CPU 0.1% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 5h 15m · restarts 0 · CPU 64.9% · mem 482 MiB of 1024 MiB (47%)
- **lab-api** running (healthy) · up 1h 15m · restarts 3 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 16m · restarts 4 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 1h 14m · restarts 4 · CPU 0.3% · mem 306 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 13h 52m · restarts 0 · CPU 0.2% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.24 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ 94f9f41 (code d1b79a5) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-21 03:37 UTC (0m ago) · HEAD last moved 10-21 03:24 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer d1b79a5 · dashboard d1b79a5 · lab-api d1b79a5 · lab-sync d1b79a5 · research d1b79a5 · trader a21d698 · main's code d1b79a5

## Cron
- lab_ops: last 10-21 03:37 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-21 03:35 UTC (3m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-21 03:07 UTC (30m ago), exit 0, 3.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 03:37 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 541ffc6cba46 · Lab 541ffc6cba46 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 03:36 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T03:38:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"d1b79a5","commit":"94f9f41","head_moved":"2026-10-21T03:24:48+00:00","last_fetch":"2026-10-21T03:37:23+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d1b79a5","dashboard":"d1b79a5","lab-api":"d1b79a5","lab-sync":"d1b79a5","research":"d1b79a5","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.8,"restarts":3,"service":"analyzer","state":"running","uptime_s":4333},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":213159},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.0,"restarts":16,"service":"dashboard","state":"running","uptime_s":4528},{"commit":null,"cpu_pct":0.12,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.2,"restarts":0,"service":"db","state":"running","uptime_s":213159},{"commit":null,"cpu_pct":64.86,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":481.5,"restarts":0,"service":"harvester","state":"running","uptime_s":18950},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":3,"service":"lab-api","state":"running","uptime_s":4544},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.1,"restarts":4,"service":"lab-sync","state":"running","uptime_s":4585},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":305.9,"restarts":4,"service":"research","state":"running","uptime_s":4482},{"commit":"a21d6984b525","cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.7,"restarts":0,"service":"trader","state":"running","uptime_s":49944}],"cron":{"lab_ops":{"at":"2026-10-21T03:37:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-21T03:35:01+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-21T03:07:06+00:00","exit":0,"seconds":3.9}},"disk":{"data_gb":6.24,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T03:36:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"541ffc6cba46","bundle_pending":null,"lab_bundle":"541ffc6cba46","last_ok":"2026-10-21T03:37:21+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
