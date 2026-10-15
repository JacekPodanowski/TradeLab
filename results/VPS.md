# VPS · 2026-10-15 20:49 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 2m · restarts 7 · CPU 0.0% · mem 516 MiB of 1536 MiB (34%)
- **autoheal** running (healthy) · up 5d 1h · restarts 0 · CPU 10.1% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 1h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 23m · restarts 5 · CPU 13.1% · mem 391 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 7h 2m · restarts 7 · CPU 0.5% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 7h 2m · restarts 7 · CPU 0.0% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 7h 1m · restarts 7 · CPU 0.1% · mem 391 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 9h 30m · restarts 0 · CPU 0.5% · mem 97 MiB of 256 MiB (38%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 309462f (code 04bd815) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-15 20:48 UTC (0m ago) · HEAD last moved 10-15 20:37 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 04bd815 · dashboard 7d3ab9f · lab-api 04bd815 · lab-sync 04bd815 · research 04bd815 · trader a21d698 · main's code 04bd815

## Cron
- lab_ops: last 10-15 20:48 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 20:45 UTC (3m ago), exit 0, 3.0 s
- trader_autodeploy: last 10-15 20:07 UTC (42m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 20:48 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader fafa02bb248f · Lab fafa02bb248f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 20:48 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T20:49:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"04bd815","commit":"309462f","head_moved":"2026-10-15T20:37:26+00:00","last_fetch":"2026-10-15T20:48:57+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"04bd815","dashboard":"7d3ab9f","lab-api":"04bd815","lab-sync":"04bd815","research":"04bd815","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":515.7,"restarts":7,"service":"analyzer","state":"running","uptime_s":25335},{"commit":null,"cpu_pct":10.07,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":437471},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":31.9,"restarts":0,"service":"db","state":"running","uptime_s":351458},{"commit":null,"cpu_pct":13.1,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":390.8,"restarts":5,"service":"harvester","state":"running","uptime_s":1424},{"commit":null,"cpu_pct":0.48,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":7,"service":"lab-api","state":"running","uptime_s":25334},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.4,"restarts":7,"service":"lab-sync","state":"running","uptime_s":25339},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":391.1,"restarts":7,"service":"research","state":"running","uptime_s":25278},{"commit":"a21d6984b525","cpu_pct":0.5,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":97.3,"restarts":0,"service":"trader","state":"running","uptime_s":34252}],"cron":{"lab_ops":{"at":"2026-10-15T20:48:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T20:45:04+00:00","exit":0,"seconds":3.0},"trader_autodeploy":{"at":"2026-10-15T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T20:48:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"fafa02bb248f","bundle_pending":null,"lab_bundle":"fafa02bb248f","last_ok":"2026-10-15T20:48:55+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
