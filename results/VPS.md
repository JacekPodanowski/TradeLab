# VPS · 2026-10-16 07:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 56m · restarts 10 · CPU 0.0% · mem 51 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 12h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 12h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 52m · restarts 3 · CPU 8.4% · mem 377 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 59m · restarts 10 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 1h 0m · restarts 10 · CPU 0.0% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 59m · restarts 10 · CPU 0.0% · mem 424 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 20h 15m · restarts 0 · CPU 0.4% · mem 132 MiB of 256 MiB (51%)

## Disk
- data/: 5.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.9 of 95.8 GB used

## Checkout
- main @ 91281fe (code a0df5c9) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-16 07:33 UTC (0m ago) · HEAD last moved 10-16 07:20 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer a0df5c9 · dashboard 7d3ab9f · lab-api a0df5c9 · lab-sync a0df5c9 · research a0df5c9 · trader a21d698 · main's code a0df5c9

## Cron
- lab_ops: last 10-16 07:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 07:30 UTC (4m ago), exit 0, 1.8 s
- trader_autodeploy: last 10-16 07:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 07:33 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 79c5592437fe · Lab 79c5592437fe · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 07:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T07:34:04+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"a0df5c9","commit":"91281fe","head_moved":"2026-10-16T07:20:51+00:00","last_fetch":"2026-10-16T07:33:30+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a0df5c9","dashboard":"7d3ab9f","lab-api":"a0df5c9","lab-sync":"a0df5c9","research":"a0df5c9","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":51.3,"restarts":10,"service":"analyzer","state":"running","uptime_s":3416},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":476174},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.2,"restarts":0,"service":"db","state":"running","uptime_s":390160},{"commit":null,"cpu_pct":8.36,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":377.1,"restarts":3,"service":"harvester","state":"running","uptime_s":3130},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":10,"service":"lab-api","state":"running","uptime_s":3597},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":101.8,"restarts":10,"service":"lab-sync","state":"running","uptime_s":3651},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":423.6,"restarts":10,"service":"research","state":"running","uptime_s":3562},{"commit":"a21d6984b525","cpu_pct":0.42,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":131.8,"restarts":0,"service":"trader","state":"running","uptime_s":72954}],"cron":{"lab_ops":{"at":"2026-10-16T07:33:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T07:30:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-10-16T07:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T07:33:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"79c5592437fe","bundle_pending":null,"lab_bundle":"79c5592437fe","last_ok":"2026-10-16T07:33:28+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
