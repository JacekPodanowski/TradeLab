# VPS · 2026-10-15 22:21 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 34m · restarts 7 · CPU 0.0% · mem 544 MiB of 1536 MiB (35%)
- **autoheal** running (healthy) · up 5d 3h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 3h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 1h 55m · restarts 5 · CPU 6.0% · mem 378 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 8h 34m · restarts 7 · CPU 1.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 8h 34m · restarts 7 · CPU 0.0% · mem 109 MiB of 256 MiB (43%)
- **research** running · up 8h 33m · restarts 7 · CPU 105.3% · mem 391 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 11h 2m · restarts 0 · CPU 0.2% · mem 96 MiB of 256 MiB (38%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 7563c99 (code 04bd815) · behind main 0 (as of the last fetch) · 21 changed tracked file(s)
- last fetch 10-15 22:20 UTC (0m ago) · HEAD last moved 10-15 22:20 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer 04bd815 · dashboard 7d3ab9f · lab-api 04bd815 · lab-sync 04bd815 · research 04bd815 · trader a21d698 · main's code 04bd815

## Cron
- lab_ops: last 10-15 22:20 UTC (0m ago), exit 0, 4.0 s
- lab_watchdog: last 10-15 22:20 UTC (0m ago), exit 0, 4.1 s
- trader_autodeploy: last 10-15 22:07 UTC (14m ago), exit 0, 0.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 22:20 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader fafa02bb248f · Lab fafa02bb248f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 22:20 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T22:21:02+00:00","checkout":{"behind":0,"branch":"main","changed":21,"code_commit":"04bd815","commit":"7563c99","head_moved":"2026-10-15T22:20:30+00:00","last_fetch":"2026-10-15T22:20:30+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"04bd815","dashboard":"7d3ab9f","lab-api":"04bd815","lab-sync":"04bd815","research":"04bd815","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":544.2,"restarts":7,"service":"analyzer","state":"running","uptime_s":30856},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":442992},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":31.8,"restarts":0,"service":"db","state":"running","uptime_s":356979},{"commit":null,"cpu_pct":6.04,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":378.5,"restarts":5,"service":"harvester","state":"running","uptime_s":6944},{"commit":null,"cpu_pct":1.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":7,"service":"lab-api","state":"running","uptime_s":30855},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":109.1,"restarts":7,"service":"lab-sync","state":"running","uptime_s":30859},{"commit":null,"cpu_pct":105.27,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":391.1,"restarts":7,"service":"research","state":"running","uptime_s":30798},{"commit":"a21d6984b525","cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":96.0,"restarts":0,"service":"trader","state":"running","uptime_s":39773}],"cron":{"lab_ops":{"at":"2026-10-15T22:20:06+00:00","exit":0,"seconds":4.0},"lab_watchdog":{"at":"2026-10-15T22:20:06+00:00","exit":0,"seconds":4.1},"trader_autodeploy":{"at":"2026-10-15T22:07:01+00:00","exit":0,"seconds":0.1}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T22:20:23+00:00"},"trader":{"broker_connected":true,"bundle_applied":"fafa02bb248f","bundle_pending":null,"lab_bundle":"fafa02bb248f","last_ok":"2026-10-15T22:20:28+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
