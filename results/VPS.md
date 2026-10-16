# VPS · 2026-10-16 04:49 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 32m · restarts 9 · CPU 0.0% · mem 404 MiB of 1536 MiB (26%)
- **autoheal** running (healthy) · up 5d 9h · restarts 0 · CPU 7.6% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 9h · restarts 0 · CPU 8.6% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 8m · restarts 2 · CPU 21.8% · mem 403 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 3h 32m · restarts 9 · CPU 0.3% · mem 54 MiB of 256 MiB (21%)
- **lab-sync** running · up 3h 32m · restarts 9 · CPU 0.0% · mem 105 MiB of 256 MiB (41%)
- **research** running · up 3h 30m · restarts 9 · CPU 0.0% · mem 536 MiB of 5632 MiB (10%)
- **trader** running (healthy) · up 17h 30m · restarts 0 · CPU 0.4% · mem 86 MiB of 256 MiB (33%)

## Disk
- data/: 5.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ 2671aab (code 06bbd01) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-16 04:48 UTC (0m ago) · HEAD last moved 10-16 04:42 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 06bbd01 · dashboard 7d3ab9f · lab-api 06bbd01 · lab-sync 06bbd01 · research 06bbd01 · trader a21d698 · main's code 06bbd01

## Cron
- lab_ops: last 10-16 04:48 UTC (1m ago), exit 0, 0.6 s
- lab_watchdog: last 10-16 04:45 UTC (3m ago), exit 0, 3.6 s
- trader_autodeploy: last 10-16 04:07 UTC (42m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 04:48 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader c49a63923721 · Lab c49a63923721 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 04:48 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T04:49:04+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"06bbd01","commit":"2671aab","head_moved":"2026-10-16T04:42:34+00:00","last_fetch":"2026-10-16T04:48:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"06bbd01","dashboard":"7d3ab9f","lab-api":"06bbd01","lab-sync":"06bbd01","research":"06bbd01","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":404.4,"restarts":9,"service":"analyzer","state":"running","uptime_s":12740},{"commit":null,"cpu_pct":7.64,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":466274},{"commit":null,"cpu_pct":8.55,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.4,"restarts":0,"service":"db","state":"running","uptime_s":380261},{"commit":null,"cpu_pct":21.82,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":402.8,"restarts":2,"service":"harvester","state":"running","uptime_s":498},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":54.5,"restarts":9,"service":"lab-api","state":"running","uptime_s":12743},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.8,"restarts":9,"service":"lab-sync","state":"running","uptime_s":12744},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":535.9,"restarts":9,"service":"research","state":"running","uptime_s":12657},{"commit":"a21d6984b525","cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":85.5,"restarts":0,"service":"trader","state":"running","uptime_s":63055}],"cron":{"lab_ops":{"at":"2026-10-16T04:48:02+00:00","exit":0,"seconds":0.6},"lab_watchdog":{"at":"2026-10-16T04:45:05+00:00","exit":0,"seconds":3.6},"trader_autodeploy":{"at":"2026-10-16T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T04:48:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c49a63923721","bundle_pending":null,"lab_bundle":"c49a63923721","last_ok":"2026-10-16T04:48:50+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
