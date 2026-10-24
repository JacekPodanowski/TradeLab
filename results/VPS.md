# VPS · 2026-10-24 09:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 29m · restarts 8 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 17h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 32m · restarts 30 · CPU 0.4% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 17h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 23m · restarts 41 · CPU 0.0% · mem 19 MiB of 1152 MiB (2%)
- **lab-api** running (healthy) · up 2h 32m · restarts 8 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 33m · restarts 8 · CPU 0.0% · mem 119 MiB of 256 MiB (46%)
- **research** running · up 2h 33m · restarts 8 · CPU 0.0% · mem 278 MiB of 6144 MiB (5%)
- **trader** running (healthy) · up 1d 23h · restarts 0 · CPU 1.0% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ 001f890 (code 4e85b5a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-24 09:44 UTC (0m ago) · HEAD last moved 10-24 09:34 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 4e85b5a · dashboard 4e85b5a · lab-api 4e85b5a · lab-sync 4e85b5a · research 4e85b5a · trader efc9857 · main's code 4e85b5a

## Cron
- lab_ops: last 10-24 09:44 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 09:45 UTC (0m ago), exit 0, 3.1 s
- trader_autodeploy: last 10-24 09:07 UTC (38m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 09:44 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 09:44 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T09:45:05+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"4e85b5a","commit":"001f890","head_moved":"2026-10-24T09:34:00+00:00","last_fetch":"2026-10-24T09:44:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4e85b5a","dashboard":"4e85b5a","lab-api":"4e85b5a","lab-sync":"4e85b5a","research":"4e85b5a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.2,"restarts":8,"service":"analyzer","state":"running","uptime_s":8953},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":494381},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.5,"restarts":30,"service":"dashboard","state":"running","uptime_s":9169},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.7,"restarts":0,"service":"db","state":"running","uptime_s":494381},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":18.6,"restarts":41,"service":"harvester","state":"running","uptime_s":1399},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":8,"service":"lab-api","state":"running","uptime_s":9164},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":118.9,"restarts":8,"service":"lab-sync","state":"running","uptime_s":9214},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":277.6,"restarts":8,"service":"research","state":"running","uptime_s":9208},{"commit":"efc9857b8379","cpu_pct":0.99,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.1,"restarts":0,"service":"trader","state":"running","uptime_s":170597}],"cron":{"lab_ops":{"at":"2026-10-24T09:44:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T09:45:04+00:00","exit":0,"seconds":3.1},"trader_autodeploy":{"at":"2026-10-24T09:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T09:44:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T09:44:28+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
