# VPS · 2026-10-15 19:16 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 29m · restarts 7 · CPU 0.0% · mem 401 MiB of 1536 MiB (26%)
- **autoheal** running (healthy) · up 4d 23h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 0h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 50m · restarts 4 · CPU 34.5% · mem 385 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 5h 29m · restarts 7 · CPU 0.7% · mem 66 MiB of 256 MiB (26%)
- **lab-sync** running · up 5h 29m · restarts 7 · CPU 0.1% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 5h 28m · restarts 7 · CPU 1.2% · mem 391 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 7h 57m · restarts 0 · CPU 4.8% · mem 97 MiB of 256 MiB (38%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 1474918 (code 04bd815) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-15 19:16 UTC (-1m ago) · HEAD last moved 10-15 19:02 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 04bd815 · dashboard 7d3ab9f · lab-api 04bd815 · lab-sync 04bd815 · research 04bd815 · trader a21d698 · main's code 04bd815

## Cron
- lab_ops: last 10-15 19:15 UTC (0m ago), exit 0, 1.6 s
- lab_watchdog: last 10-15 19:15 UTC (0m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-15 19:07 UTC (9m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 19:15 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader fafa02bb248f · Lab fafa02bb248f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 19:15 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T19:16:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"04bd815","commit":"1474918","head_moved":"2026-10-15T19:02:28+00:00","last_fetch":"2026-10-15T19:16:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"04bd815","dashboard":"7d3ab9f","lab-api":"04bd815","lab-sync":"04bd815","research":"04bd815","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":401.4,"restarts":7,"service":"analyzer","state":"running","uptime_s":19755},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":431891},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":31.6,"restarts":0,"service":"db","state":"running","uptime_s":345878},{"commit":null,"cpu_pct":34.46,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":385.1,"restarts":4,"service":"harvester","state":"running","uptime_s":3050},{"commit":null,"cpu_pct":0.73,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.9,"restarts":7,"service":"lab-api","state":"running","uptime_s":19754},{"commit":null,"cpu_pct":0.09,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.3,"restarts":7,"service":"lab-sync","state":"running","uptime_s":19758},{"commit":null,"cpu_pct":1.17,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":391.3,"restarts":7,"service":"research","state":"running","uptime_s":19698},{"commit":"a21d6984b525","cpu_pct":4.84,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":97.1,"restarts":0,"service":"trader","state":"running","uptime_s":28672}],"cron":{"lab_ops":{"at":"2026-10-15T19:15:03+00:00","exit":0,"seconds":1.6},"lab_watchdog":{"at":"2026-10-15T19:15:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-15T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T19:15:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"fafa02bb248f","bundle_pending":null,"lab_bundle":"fafa02bb248f","last_ok":"2026-10-15T19:15:59+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
