# VPS · 2026-10-15 21:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 13m · restarts 7 · CPU 0.0% · mem 512 MiB of 1536 MiB (33%)
- **autoheal** running (healthy) · up 5d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 1h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 34m · restarts 5 · CPU 16.1% · mem 391 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 7h 13m · restarts 7 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 7h 13m · restarts 7 · CPU 0.0% · mem 103 MiB of 256 MiB (40%)
- **research** running · up 7h 12m · restarts 7 · CPU 0.0% · mem 391 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 9h 41m · restarts 0 · CPU 0.3% · mem 98 MiB of 256 MiB (38%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 54d27cc (code 04bd815) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-15 20:59 UTC (0m ago) · HEAD last moved 10-15 20:53 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 04bd815 · dashboard 7d3ab9f · lab-api 04bd815 · lab-sync 04bd815 · research 04bd815 · trader a21d698 · main's code 04bd815

## Cron
- lab_ops: last 10-15 20:59 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 21:00 UTC (0m ago), exit 0, 4.9 s
- trader_autodeploy: last 10-15 20:07 UTC (53m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 20:59 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader fafa02bb248f · Lab fafa02bb248f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 20:59 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T21:00:06+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"04bd815","commit":"54d27cc","head_moved":"2026-10-15T20:53:09+00:00","last_fetch":"2026-10-15T20:59:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"04bd815","dashboard":"7d3ab9f","lab-api":"04bd815","lab-sync":"04bd815","research":"04bd815","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":511.7,"restarts":7,"service":"analyzer","state":"running","uptime_s":25999},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":438136},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":31.9,"restarts":0,"service":"db","state":"running","uptime_s":352122},{"commit":null,"cpu_pct":16.07,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":390.9,"restarts":5,"service":"harvester","state":"running","uptime_s":2088},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":7,"service":"lab-api","state":"running","uptime_s":25999},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.6,"restarts":7,"service":"lab-sync","state":"running","uptime_s":26003},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":391.2,"restarts":7,"service":"research","state":"running","uptime_s":25942},{"commit":"a21d6984b525","cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":97.8,"restarts":0,"service":"trader","state":"running","uptime_s":34917}],"cron":{"lab_ops":{"at":"2026-10-15T20:59:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T21:00:06+00:00","exit":0,"seconds":4.9},"trader_autodeploy":{"at":"2026-10-15T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T20:59:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"fafa02bb248f","bundle_pending":null,"lab_bundle":"fafa02bb248f","last_ok":"2026-10-15T20:59:25+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
