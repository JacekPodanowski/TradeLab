# VPS · 2026-10-22 12:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 23m · restarts 3 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 20h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 23m · restarts 25 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 3d 20h · restarts 0 · CPU 5.7% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 35m · restarts 11 · CPU 18.7% · mem 389 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 23m · restarts 3 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 23m · restarts 3 · CPU 0.1% · mem 105 MiB of 256 MiB (41%)
- **research** running · up 23m · restarts 3 · CPU 0.0% · mem 233 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 2h 17m · restarts 0 · CPU 3.1% · mem 186 MiB of 512 MiB (36%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ 2097ab0 (code 85912dc) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-22 12:38 UTC (0m ago) · HEAD last moved 10-22 12:31 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 85912dc · dashboard 85912dc · lab-api 85912dc · lab-sync 85912dc · research 85912dc · trader efc9857 · main's code 85912dc

## Cron
- lab_ops: last 10-22 12:38 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 12:35 UTC (4m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-22 12:07 UTC (32m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 12:38 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 12:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T12:39:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"85912dc","commit":"2097ab0","head_moved":"2026-10-22T12:31:07+00:00","last_fetch":"2026-10-22T12:38:28+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"85912dc","dashboard":"85912dc","lab-api":"85912dc","lab-sync":"85912dc","research":"85912dc","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":3,"service":"analyzer","state":"running","uptime_s":1394},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":332020},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":25,"service":"dashboard","state":"running","uptime_s":1422},{"commit":null,"cpu_pct":5.7,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.5,"restarts":0,"service":"db","state":"running","uptime_s":332020},{"commit":null,"cpu_pct":18.67,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":389.1,"restarts":11,"service":"harvester","state":"running","uptime_s":5744},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":3,"service":"lab-api","state":"running","uptime_s":1422},{"commit":null,"cpu_pct":0.13,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":105.4,"restarts":3,"service":"lab-sync","state":"running","uptime_s":1429},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":233.0,"restarts":3,"service":"research","state":"running","uptime_s":1413},{"commit":"efc9857b8379","cpu_pct":3.06,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":186.0,"restarts":0,"service":"trader","state":"running","uptime_s":8236}],"cron":{"lab_ops":{"at":"2026-10-22T12:38:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T12:35:02+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-22T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T12:38:49+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T12:38:26+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
