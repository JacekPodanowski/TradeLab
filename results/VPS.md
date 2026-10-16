# VPS · 2026-10-16 03:06 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 49m · restarts 9 · CPU 0.0% · mem 40 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 7h · restarts 0 · CPU 0.0% · mem 31 MiB of 320 MiB (10%)
- **harvester** running · up 3h 41m · restarts 1 · CPU 2.8% · mem 597 MiB of 1024 MiB (58%)
- **lab-api** running (healthy) · up 1h 49m · restarts 9 · CPU 0.3% · mem 56 MiB of 256 MiB (22%)
- **lab-sync** running · up 1h 49m · restarts 9 · CPU 0.0% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 1h 47m · restarts 9 · CPU 16.0% · mem 2645 MiB of 5632 MiB (47%)
- **trader** running (healthy) · up 15h 47m · restarts 0 · CPU 0.3% · mem 85 MiB of 256 MiB (33%)

## Disk
- data/: 5.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ c1e051c (code 06bbd01) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-16 03:05 UTC (0m ago) · HEAD last moved 10-16 02:52 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 06bbd01 · dashboard 7d3ab9f · lab-api 06bbd01 · lab-sync 06bbd01 · research 06bbd01 · trader a21d698 · main's code 06bbd01

## Cron
- lab_ops: last 10-16 03:05 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-16 03:05 UTC (1m ago), exit 0, 3.1 s
- trader_autodeploy: last 10-16 02:07 UTC (59m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 03:05 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 2b684320d5f1 · Lab 2b684320d5f1 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 03:06 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T03:06:04+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"06bbd01","commit":"c1e051c","head_moved":"2026-10-16T02:52:06+00:00","last_fetch":"2026-10-16T03:05:43+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"06bbd01","dashboard":"7d3ab9f","lab-api":"06bbd01","lab-sync":"06bbd01","research":"06bbd01","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":39.9,"restarts":9,"service":"analyzer","state":"running","uptime_s":6559},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":460093},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":30.7,"restarts":0,"service":"db","state":"running","uptime_s":374080},{"commit":null,"cpu_pct":2.76,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":597.3,"restarts":1,"service":"harvester","state":"running","uptime_s":13307},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":56.4,"restarts":9,"service":"lab-api","state":"running","uptime_s":6563},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":101.8,"restarts":9,"service":"lab-sync","state":"running","uptime_s":6563},{"commit":null,"cpu_pct":16.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":2645.0,"restarts":9,"service":"research","state":"running","uptime_s":6476},{"commit":"a21d6984b525","cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":85.4,"restarts":0,"service":"trader","state":"running","uptime_s":56874}],"cron":{"lab_ops":{"at":"2026-10-16T03:05:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-16T03:05:04+00:00","exit":0,"seconds":3.1},"trader_autodeploy":{"at":"2026-10-16T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T03:06:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2b684320d5f1","bundle_pending":null,"lab_bundle":"2b684320d5f1","last_ok":"2026-10-16T03:05:41+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
