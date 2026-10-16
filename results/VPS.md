# VPS · 2026-10-16 07:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 34m · restarts 10 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 11h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 12h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 30m · restarts 3 · CPU 1.6% · mem 386 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 37m · restarts 10 · CPU 0.3% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 38m · restarts 10 · CPU 0.0% · mem 84 MiB of 256 MiB (33%)
- **research** running · up 37m · restarts 10 · CPU 428.0% · mem 1396 MiB of 5632 MiB (25%)
- **trader** running (healthy) · up 19h 53m · restarts 0 · CPU 0.5% · mem 100 MiB of 256 MiB (39%)

## Disk
- data/: 5.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ 94f7734 (code a0df5c9) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-16 07:11 UTC (0m ago) · HEAD last moved 10-16 07:04 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer a0df5c9 · dashboard 7d3ab9f · lab-api a0df5c9 · lab-sync a0df5c9 · research a0df5c9 · trader a21d698 · main's code a0df5c9

## Cron
- lab_ops: last 10-16 07:11 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 07:10 UTC (2m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-16 07:07 UTC (5m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 07:11 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 79c5592437fe · Lab 79c5592437fe · the same

## Research
- ON (default: default on) · queue 55 task(s), about 0.0 h · status 10-16 07:12 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T07:12:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"a0df5c9","commit":"94f7734","head_moved":"2026-10-16T07:04:59+00:00","last_fetch":"2026-10-16T07:11:21+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a0df5c9","dashboard":"7d3ab9f","lab-api":"a0df5c9","lab-sync":"a0df5c9","research":"a0df5c9","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.7,"restarts":10,"service":"analyzer","state":"running","uptime_s":2096},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":474854},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.2,"restarts":0,"service":"db","state":"running","uptime_s":388840},{"commit":null,"cpu_pct":1.57,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":386.4,"restarts":3,"service":"harvester","state":"running","uptime_s":1810},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":64.0,"restarts":10,"service":"lab-api","state":"running","uptime_s":2277},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":84.5,"restarts":10,"service":"lab-sync","state":"running","uptime_s":2331},{"commit":null,"cpu_pct":427.99,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1395.7,"restarts":10,"service":"research","state":"running","uptime_s":2242},{"commit":"a21d6984b525","cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":100.1,"restarts":0,"service":"trader","state":"running","uptime_s":71635}],"cron":{"lab_ops":{"at":"2026-10-16T07:11:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T07:10:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-16T07:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":55,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T07:12:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"79c5592437fe","bundle_pending":null,"lab_bundle":"79c5592437fe","last_ok":"2026-10-16T07:11:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
