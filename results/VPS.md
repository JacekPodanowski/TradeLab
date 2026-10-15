# VPS · 2026-10-15 23:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9h 39m · restarts 7 · CPU 0.0% · mem 524 MiB of 1536 MiB (34%)
- **autoheal** running (healthy) · up 5d 4h · restarts 0 · CPU 8.8% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 4h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 1m · restarts 1 · CPU 5.6% · mem 387 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 9h 39m · restarts 7 · CPU 1.1% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 9h 39m · restarts 7 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 9h 38m · restarts 7 · CPU 0.0% · mem 405 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 12h 7m · restarts 0 · CPU 0.3% · mem 93 MiB of 256 MiB (36%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ f533f9b (code 04bd815) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-15 23:25 UTC (0m ago) · HEAD last moved 10-15 23:20 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 04bd815 · dashboard 7d3ab9f · lab-api 04bd815 · lab-sync 04bd815 · research 04bd815 · trader a21d698 · main's code 04bd815

## Cron
- lab_ops: last 10-15 23:25 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 23:25 UTC (0m ago), exit 0, 3.6 s
- trader_autodeploy: last 10-15 23:07 UTC (19m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 23:25 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 3d60640d0d00 · Lab 3d60640d0d00 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 23:25 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T23:26:03+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"04bd815","commit":"f533f9b","head_moved":"2026-10-15T23:20:32+00:00","last_fetch":"2026-10-15T23:25:46+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"04bd815","dashboard":"7d3ab9f","lab-api":"04bd815","lab-sync":"04bd815","research":"04bd815","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":524.4,"restarts":7,"service":"analyzer","state":"running","uptime_s":34756},{"commit":null,"cpu_pct":8.83,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":446893},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":31.7,"restarts":0,"service":"db","state":"running","uptime_s":360880},{"commit":null,"cpu_pct":5.6,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":386.6,"restarts":1,"service":"harvester","state":"running","uptime_s":107},{"commit":null,"cpu_pct":1.14,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":7,"service":"lab-api","state":"running","uptime_s":34756},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.7,"restarts":7,"service":"lab-sync","state":"running","uptime_s":34760},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":405.1,"restarts":7,"service":"research","state":"running","uptime_s":34699},{"commit":"a21d6984b525","cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":93.3,"restarts":0,"service":"trader","state":"running","uptime_s":43674}],"cron":{"lab_ops":{"at":"2026-10-15T23:25:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T23:25:05+00:00","exit":0,"seconds":3.6},"trader_autodeploy":{"at":"2026-10-15T23:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T23:25:16+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3d60640d0d00","bundle_pending":null,"lab_bundle":"3d60640d0d00","last_ok":"2026-10-15T23:25:41+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
