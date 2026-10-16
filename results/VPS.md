# VPS · 2026-10-16 04:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 21m · restarts 9 · CPU 0.0% · mem 407 MiB of 1536 MiB (27%)
- **autoheal** running (healthy) · up 5d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 9h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 5h 13m · restarts 1 · CPU 4.7% · mem 529 MiB of 1024 MiB (52%)
- **lab-api** running (healthy) · up 3h 21m · restarts 9 · CPU 0.7% · mem 54 MiB of 256 MiB (21%)
- **lab-sync** running · up 3h 21m · restarts 9 · CPU 0.0% · mem 101 MiB of 256 MiB (39%)
- **research** running · up 3h 19m · restarts 9 · CPU 0.0% · mem 536 MiB of 5632 MiB (10%)
- **trader** running (healthy) · up 17h 19m · restarts 0 · CPU 12.8% · mem 85 MiB of 256 MiB (33%)

## Disk
- data/: 5.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ 47b6c65 (code 06bbd01) · behind main 0 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-16 04:37 UTC (0m ago) · HEAD last moved 10-16 04:26 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 06bbd01 · dashboard 7d3ab9f · lab-api 06bbd01 · lab-sync 06bbd01 · research 06bbd01 · trader a21d698 · main's code 06bbd01

## Cron
- lab_ops: last 10-16 04:37 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 04:35 UTC (2m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-16 04:07 UTC (31m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 04:37 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader c49a63923721 · Lab c49a63923721 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 04:37 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T04:38:02+00:00","checkout":{"behind":0,"branch":"main","changed":9,"code_commit":"06bbd01","commit":"47b6c65","head_moved":"2026-10-16T04:26:45+00:00","last_fetch":"2026-10-16T04:37:18+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"06bbd01","dashboard":"7d3ab9f","lab-api":"06bbd01","lab-sync":"06bbd01","research":"06bbd01","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":407.4,"restarts":9,"service":"analyzer","state":"running","uptime_s":12078},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":465612},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.3,"restarts":0,"service":"db","state":"running","uptime_s":379599},{"commit":null,"cpu_pct":4.73,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":529.0,"restarts":1,"service":"harvester","state":"running","uptime_s":18826},{"commit":null,"cpu_pct":0.69,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":54.5,"restarts":9,"service":"lab-api","state":"running","uptime_s":12081},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":100.9,"restarts":9,"service":"lab-sync","state":"running","uptime_s":12082},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":535.9,"restarts":9,"service":"research","state":"running","uptime_s":11995},{"commit":"a21d6984b525","cpu_pct":12.75,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":85.4,"restarts":0,"service":"trader","state":"running","uptime_s":62393}],"cron":{"lab_ops":{"at":"2026-10-16T04:37:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T04:35:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-16T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T04:37:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c49a63923721","bundle_pending":null,"lab_bundle":"c49a63923721","last_ok":"2026-10-16T04:37:13+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
