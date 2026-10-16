# VPS · 2026-10-16 10:58 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 20m · restarts 10 · CPU 0.0% · mem 397 MiB of 1536 MiB (26%)
- **autoheal** running (healthy) · up 5d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 15h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 42m · restarts 0 · CPU 2.8% · mem 376 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 4h 23m · restarts 10 · CPU 0.2% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 4h 24m · restarts 10 · CPU 0.0% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 4h 23m · restarts 10 · CPU 0.0% · mem 443 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 23h 39m · restarts 0 · CPU 23.1% · mem 133 MiB of 256 MiB (52%)

## Disk
- data/: 5.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.9 of 95.8 GB used

## Checkout
- main @ 4432ab4 (code a0df5c9) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-16 10:57 UTC (0m ago) · HEAD last moved 10-16 10:46 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer a0df5c9 · dashboard 7d3ab9f · lab-api a0df5c9 · lab-sync a0df5c9 · research a0df5c9 · trader a21d698 · main's code a0df5c9

## Cron
- lab_ops: last 10-16 10:57 UTC (0m ago), exit 0, 1.1 s
- lab_watchdog: last 10-16 10:55 UTC (2m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-16 10:07 UTC (51m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 10:57 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 79c5592437fe · Lab 79c5592437fe · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 10:58 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T10:58:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"a0df5c9","commit":"4432ab4","head_moved":"2026-10-16T10:46:10+00:00","last_fetch":"2026-10-16T10:57:40+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a0df5c9","dashboard":"7d3ab9f","lab-api":"a0df5c9","lab-sync":"a0df5c9","research":"a0df5c9","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":397.1,"restarts":10,"service":"analyzer","state":"running","uptime_s":15653},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":488411},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.5,"restarts":0,"service":"db","state":"running","uptime_s":402397},{"commit":null,"cpu_pct":2.83,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":376.1,"restarts":0,"service":"harvester","state":"running","uptime_s":2564},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.0,"restarts":10,"service":"lab-api","state":"running","uptime_s":15834},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.5,"restarts":10,"service":"lab-sync","state":"running","uptime_s":15888},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":442.7,"restarts":10,"service":"research","state":"running","uptime_s":15799},{"commit":"a21d6984b525","cpu_pct":23.11,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":132.8,"restarts":0,"service":"trader","state":"running","uptime_s":85192}],"cron":{"lab_ops":{"at":"2026-10-16T10:57:02+00:00","exit":0,"seconds":1.1},"lab_watchdog":{"at":"2026-10-16T10:55:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-16T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T10:58:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"79c5592437fe","bundle_pending":null,"lab_bundle":"79c5592437fe","last_ok":"2026-10-16T10:57:38+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
