# VPS · 2026-10-16 08:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 40m · restarts 10 · CPU 0.0% · mem 416 MiB of 1536 MiB (27%)
- **autoheal** running (healthy) · up 5d 12h · restarts 0 · CPU 0.0% · mem 1 MiB of 64 MiB (1%)
- **db** running (healthy) · up 4d 13h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 35m · restarts 3 · CPU 33.5% · mem 389 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 1h 43m · restarts 10 · CPU 0.4% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 1h 43m · restarts 10 · CPU 0.0% · mem 82 MiB of 256 MiB (32%)
- **research** running · up 1h 42m · restarts 10 · CPU 0.0% · mem 442 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 20h 59m · restarts 0 · CPU 1.1% · mem 131 MiB of 256 MiB (51%)

## Disk
- data/: 5.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.9 of 95.8 GB used

## Checkout
- main @ e305d11 (code a0df5c9) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-16 08:16 UTC (0m ago) · HEAD last moved 10-16 08:08 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer a0df5c9 · dashboard 7d3ab9f · lab-api a0df5c9 · lab-sync a0df5c9 · research a0df5c9 · trader a21d698 · main's code a0df5c9

## Cron
- lab_ops: last 10-16 08:16 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 08:15 UTC (2m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-16 08:07 UTC (10m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 08:16 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 79c5592437fe · Lab 79c5592437fe · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 08:17 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T08:17:11+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"a0df5c9","commit":"e305d11","head_moved":"2026-10-16T08:08:20+00:00","last_fetch":"2026-10-16T08:16:45+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a0df5c9","dashboard":"7d3ab9f","lab-api":"a0df5c9","lab-sync":"a0df5c9","research":"a0df5c9","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":415.9,"restarts":10,"service":"analyzer","state":"running","uptime_s":6003},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":0.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":478761},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.6,"restarts":0,"service":"db","state":"running","uptime_s":392747},{"commit":null,"cpu_pct":33.55,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":388.7,"restarts":3,"service":"harvester","state":"running","uptime_s":5717},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.0,"restarts":10,"service":"lab-api","state":"running","uptime_s":6184},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":82.0,"restarts":10,"service":"lab-sync","state":"running","uptime_s":6238},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":442.1,"restarts":10,"service":"research","state":"running","uptime_s":6149},{"commit":"a21d6984b525","cpu_pct":1.14,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":130.6,"restarts":0,"service":"trader","state":"running","uptime_s":75541}],"cron":{"lab_ops":{"at":"2026-10-16T08:16:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T08:15:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-16T08:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T08:17:12+00:00"},"trader":{"broker_connected":true,"bundle_applied":"79c5592437fe","bundle_pending":null,"lab_bundle":"79c5592437fe","last_ok":"2026-10-16T08:16:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
