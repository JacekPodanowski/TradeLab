# VPS · 2026-10-16 16:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 54m · restarts 3 · CPU 0.0% · mem 124 MiB of 1536 MiB (8%)
- **autoheal** running (healthy) · up 5d 20h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 4d 20h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 50m · restarts 3 · CPU 7.8% · mem 391 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 3h 56m · restarts 3 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 56m · restarts 3 · CPU 0.0% · mem 101 MiB of 256 MiB (40%)
- **research** running · up 3h 54m · restarts 3 · CPU 0.0% · mem 599 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 4h 28m · restarts 0 · CPU 0.4% · mem 164 MiB of 256 MiB (64%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.4 of 95.8 GB used

## Checkout
- main @ bbe3638 (code 2dfbc32) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-16 16:06 UTC (0m ago) · HEAD last moved 10-16 15:51 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 2dfbc32 · dashboard 7d3ab9f · lab-api 2dfbc32 · lab-sync 2dfbc32 · research 2dfbc32 · trader a21d698 · main's code 2dfbc32

## Cron
- lab_ops: last 10-16 16:06 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 16:05 UTC (1m ago), exit 0, 0.5 s
- trader_autodeploy: last 10-16 16:07 UTC (0m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 16:06 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader e38b8de741f7 · Lab e38b8de741f7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 16:06 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T16:07:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"2dfbc32","commit":"bbe3638","head_moved":"2026-10-16T15:51:59+00:00","last_fetch":"2026-10-16T16:06:39+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2dfbc32","dashboard":"7d3ab9f","lab-api":"2dfbc32","lab-sync":"2dfbc32","research":"2dfbc32","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":123.6,"restarts":3,"service":"analyzer","state":"running","uptime_s":14093},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":506951},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.1,"restarts":0,"service":"db","state":"running","uptime_s":420937},{"commit":null,"cpu_pct":7.75,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":390.6,"restarts":3,"service":"harvester","state":"running","uptime_s":6630},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":3,"service":"lab-api","state":"running","uptime_s":14163},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":101.3,"restarts":3,"service":"lab-sync","state":"running","uptime_s":14165},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":599.0,"restarts":3,"service":"research","state":"running","uptime_s":14097},{"commit":"a21d6984b525","cpu_pct":0.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":164.0,"restarts":0,"service":"trader","state":"running","uptime_s":16095}],"cron":{"lab_ops":{"at":"2026-10-16T16:06:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T16:05:02+00:00","exit":0,"seconds":0.5},"trader_autodeploy":{"at":"2026-10-16T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T16:06:37+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e38b8de741f7","bundle_pending":null,"lab_bundle":"e38b8de741f7","last_ok":"2026-10-16T16:06:37+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
