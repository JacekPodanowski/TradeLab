# VPS · 2026-10-26 09:41 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 10m · restarts 12 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 17h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 10m · restarts 34 · CPU 0.3% · mem 65 MiB of 192 MiB (34%)
- **db** running (healthy) · up 7d 17h · restarts 0 · CPU 2.9% · mem 25 MiB of 128 MiB (20%)
- **harvester** running · up 6m · restarts 109 · CPU 4.2% · mem 435 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 2h 10m · restarts 12 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 2h 11m · restarts 12 · CPU 0.0% · mem 123 MiB of 256 MiB (48%)
- **research** running · up 2h 10m · restarts 12 · CPU 0.1% · mem 702 MiB of 6144 MiB (11%)
- **trader** running (healthy) · up 3d 23h · restarts 0 · CPU 3.8% · mem 219 MiB of 512 MiB (43%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.9 of 95.8 GB used

## Checkout
- main @ 30e0489 (code 10631ff) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-26 09:40 UTC (0m ago) · HEAD last moved 10-26 09:36 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 10631ff · dashboard 10631ff · lab-api 10631ff · lab-sync 10631ff · research 10631ff · trader efc9857 · main's code 10631ff

## Cron
- lab_ops: last 10-26 09:40 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 09:40 UTC (1m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-26 09:07 UTC (34m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 09:40 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 09:40 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-26T09:41:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"10631ff","commit":"30e0489","head_moved":"2026-10-26T09:36:21+00:00","last_fetch":"2026-10-26T09:40:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"10631ff","dashboard":"10631ff","lab-api":"10631ff","lab-sync":"10631ff","research":"10631ff","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.1,"restarts":12,"service":"analyzer","state":"running","uptime_s":7809},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":666939},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.2,"restarts":34,"service":"dashboard","state":"running","uptime_s":7833},{"commit":null,"cpu_pct":2.86,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":25.1,"restarts":0,"service":"db","state":"running","uptime_s":666939},{"commit":null,"cpu_pct":4.2,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":434.8,"restarts":109,"service":"harvester","state":"running","uptime_s":401},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.5,"restarts":12,"service":"lab-api","state":"running","uptime_s":7823},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":123.0,"restarts":12,"service":"lab-sync","state":"running","uptime_s":7867},{"commit":null,"cpu_pct":0.08,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":701.5,"restarts":12,"service":"research","state":"running","uptime_s":7844},{"commit":"efc9857b8379","cpu_pct":3.82,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":218.8,"restarts":0,"service":"trader","state":"running","uptime_s":343155}],"cron":{"lab_ops":{"at":"2026-10-26T09:40:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T09:40:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-26T09:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T09:40:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T09:40:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
