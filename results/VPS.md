# VPS · 2026-10-16 05:11 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 54m · restarts 9 · CPU 0.0% · mem 400 MiB of 1536 MiB (26%)
- **autoheal** running (healthy) · up 5d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 9h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 30m · restarts 2 · CPU 2.7% · mem 386 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 3h 54m · restarts 9 · CPU 0.2% · mem 54 MiB of 256 MiB (21%)
- **lab-sync** running · up 3h 54m · restarts 9 · CPU 0.0% · mem 105 MiB of 256 MiB (41%)
- **research** running · up 3h 52m · restarts 9 · CPU 12.6% · mem 536 MiB of 5632 MiB (10%)
- **trader** running (healthy) · up 17h 52m · restarts 0 · CPU 1.0% · mem 86 MiB of 256 MiB (33%)

## Disk
- data/: 5.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ aca43a2 (code 06bbd01) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-16 05:10 UTC (0m ago) · HEAD last moved 10-16 04:58 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 06bbd01 · dashboard 7d3ab9f · lab-api 06bbd01 · lab-sync 06bbd01 · research 06bbd01 · trader a21d698 · main's code 06bbd01

## Cron
- lab_ops: last 10-16 05:10 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 05:10 UTC (1m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-16 05:07 UTC (4m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 05:10 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader c49a63923721 · Lab c49a63923721 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 05:11 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T05:11:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"06bbd01","commit":"aca43a2","head_moved":"2026-10-16T04:58:18+00:00","last_fetch":"2026-10-16T05:10:49+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"06bbd01","dashboard":"7d3ab9f","lab-api":"06bbd01","lab-sync":"06bbd01","research":"06bbd01","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":400.5,"restarts":9,"service":"analyzer","state":"running","uptime_s":14059},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":467593},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.4,"restarts":0,"service":"db","state":"running","uptime_s":381580},{"commit":null,"cpu_pct":2.68,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":385.7,"restarts":2,"service":"harvester","state":"running","uptime_s":1817},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":54.5,"restarts":9,"service":"lab-api","state":"running","uptime_s":14062},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":105.2,"restarts":9,"service":"lab-sync","state":"running","uptime_s":14063},{"commit":null,"cpu_pct":12.6,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":536.1,"restarts":9,"service":"research","state":"running","uptime_s":13976},{"commit":"a21d6984b525","cpu_pct":1.04,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":85.5,"restarts":0,"service":"trader","state":"running","uptime_s":64374}],"cron":{"lab_ops":{"at":"2026-10-16T05:10:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T05:10:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-16T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T05:11:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c49a63923721","bundle_pending":null,"lab_bundle":"c49a63923721","last_ok":"2026-10-16T05:10:47+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
