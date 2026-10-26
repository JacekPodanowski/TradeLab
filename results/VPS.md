# VPS · 2026-10-26 10:14 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 43m · restarts 12 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 17h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 43m · restarts 34 · CPU 52.9% · mem 65 MiB of 192 MiB (34%)
- **db** running (healthy) · up 7d 17h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (30%)
- **harvester** running · up 39m · restarts 109 · CPU 4.1% · mem 392 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 2h 43m · restarts 12 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 2h 44m · restarts 12 · CPU 0.0% · mem 120 MiB of 256 MiB (47%)
- **research** running · up 2h 43m · restarts 12 · CPU 105.0% · mem 888 MiB of 6144 MiB (14%)
- **trader** running (healthy) · up 3d 23h · restarts 0 · CPU 3.9% · mem 219 MiB of 512 MiB (43%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.9 of 95.8 GB used

## Checkout
- main @ 477a452 (code 10631ff) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-26 10:13 UTC (0m ago) · HEAD last moved 10-26 10:07 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 10631ff · dashboard 10631ff · lab-api 10631ff · lab-sync 10631ff · research 10631ff · trader efc9857 · main's code 10631ff

## Cron
- lab_ops: last 10-26 10:13 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-26 10:10 UTC (4m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-26 10:07 UTC (7m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 10:13 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 10:13 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T10:14:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"10631ff","commit":"477a452","head_moved":"2026-10-26T10:07:55+00:00","last_fetch":"2026-10-26T10:13:14+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"10631ff","dashboard":"10631ff","lab-api":"10631ff","lab-sync":"10631ff","research":"10631ff","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.1,"restarts":12,"service":"analyzer","state":"running","uptime_s":9789},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":668919},{"commit":null,"cpu_pct":52.94,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.2,"restarts":34,"service":"dashboard","state":"running","uptime_s":9813},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.9,"restarts":0,"service":"db","state":"running","uptime_s":668919},{"commit":null,"cpu_pct":4.11,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":391.6,"restarts":109,"service":"harvester","state":"running","uptime_s":2380},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.6,"restarts":12,"service":"lab-api","state":"running","uptime_s":9803},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":119.9,"restarts":12,"service":"lab-sync","state":"running","uptime_s":9847},{"commit":null,"cpu_pct":104.98,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":887.7,"restarts":12,"service":"research","state":"running","uptime_s":9824},{"commit":"efc9857b8379","cpu_pct":3.89,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":218.9,"restarts":0,"service":"trader","state":"running","uptime_s":345135}],"cron":{"lab_ops":{"at":"2026-10-26T10:13:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-26T10:10:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-26T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.9},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T10:13:25+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T10:13:09+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
