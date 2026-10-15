# VPS · 2026-10-15 22:06 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 19m · restarts 7 · CPU 0.0% · mem 489 MiB of 1536 MiB (32%)
- **autoheal** running (healthy) · up 5d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 2h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 1h 40m · restarts 5 · CPU 25.5% · mem 390 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 8h 19m · restarts 7 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 8h 19m · restarts 7 · CPU 0.0% · mem 107 MiB of 256 MiB (42%)
- **research** running · up 8h 18m · restarts 7 · CPU 0.1% · mem 391 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 10h 47m · restarts 0 · CPU 0.4% · mem 97 MiB of 256 MiB (38%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 1d5f0c7 (code 04bd815) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-15 22:05 UTC (0m ago) · HEAD last moved 10-15 21:56 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 04bd815 · dashboard 7d3ab9f · lab-api 04bd815 · lab-sync 04bd815 · research 04bd815 · trader a21d698 · main's code 04bd815

## Cron
- lab_ops: last 10-15 22:05 UTC (0m ago), exit 0, 1.8 s
- lab_watchdog: last 10-15 22:05 UTC (0m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-15 21:07 UTC (59m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 22:05 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader fafa02bb248f · Lab fafa02bb248f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 22:05 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T22:06:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"04bd815","commit":"1d5f0c7","head_moved":"2026-10-15T21:56:07+00:00","last_fetch":"2026-10-15T22:05:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"04bd815","dashboard":"7d3ab9f","lab-api":"04bd815","lab-sync":"04bd815","research":"04bd815","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":489.0,"restarts":7,"service":"analyzer","state":"running","uptime_s":29954},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":442091},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":31.8,"restarts":0,"service":"db","state":"running","uptime_s":356077},{"commit":null,"cpu_pct":25.46,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":389.8,"restarts":5,"service":"harvester","state":"running","uptime_s":6043},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.4,"restarts":7,"service":"lab-api","state":"running","uptime_s":29954},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.4,"restarts":7,"service":"lab-sync","state":"running","uptime_s":29958},{"commit":null,"cpu_pct":0.09,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":391.3,"restarts":7,"service":"research","state":"running","uptime_s":29897},{"commit":"a21d6984b525","cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":96.9,"restarts":0,"service":"trader","state":"running","uptime_s":38871}],"cron":{"lab_ops":{"at":"2026-10-15T22:05:03+00:00","exit":0,"seconds":1.8},"lab_watchdog":{"at":"2026-10-15T22:05:04+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-15T21:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T22:05:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"fafa02bb248f","bundle_pending":null,"lab_bundle":"fafa02bb248f","last_ok":"2026-10-15T22:05:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
