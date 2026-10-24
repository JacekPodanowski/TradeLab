# VPS · 2026-10-24 09:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 56m · restarts 8 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 16h · restarts 0 · CPU 7.8% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 59m · restarts 30 · CPU 1.3% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 16h · restarts 0 · CPU 12.9% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 31m · restarts 40 · CPU 7.6% · mem 437 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 1h 59m · restarts 8 · CPU 1.1% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 0m · restarts 8 · CPU 0.0% · mem 115 MiB of 256 MiB (45%)
- **research** running · up 2h 0m · restarts 8 · CPU 0.0% · mem 268 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 1d 22h · restarts 0 · CPU 1.1% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ 485d370 (code 4e85b5a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-24 09:11 UTC (0m ago) · HEAD last moved 10-24 09:02 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 4e85b5a · dashboard 4e85b5a · lab-api 4e85b5a · lab-sync 4e85b5a · research 4e85b5a · trader efc9857 · main's code 4e85b5a

## Cron
- lab_ops: last 10-24 09:11 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 09:10 UTC (2m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-24 09:07 UTC (5m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 09:11 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 09:11 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T09:12:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"4e85b5a","commit":"485d370","head_moved":"2026-10-24T09:02:20+00:00","last_fetch":"2026-10-24T09:11:45+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4e85b5a","dashboard":"4e85b5a","lab-api":"4e85b5a","lab-sync":"4e85b5a","research":"4e85b5a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.2,"restarts":8,"service":"analyzer","state":"running","uptime_s":6971},{"commit":null,"cpu_pct":7.8,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":492399},{"commit":null,"cpu_pct":1.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.4,"restarts":30,"service":"dashboard","state":"running","uptime_s":7187},{"commit":null,"cpu_pct":12.86,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.7,"restarts":0,"service":"db","state":"running","uptime_s":492399},{"commit":null,"cpu_pct":7.64,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":436.6,"restarts":40,"service":"harvester","state":"running","uptime_s":1880},{"commit":null,"cpu_pct":1.1,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":8,"service":"lab-api","state":"running","uptime_s":7182},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":114.6,"restarts":8,"service":"lab-sync","state":"running","uptime_s":7232},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":268.2,"restarts":8,"service":"research","state":"running","uptime_s":7226},{"commit":"efc9857b8379","cpu_pct":1.1,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.4,"restarts":0,"service":"trader","state":"running","uptime_s":168615}],"cron":{"lab_ops":{"at":"2026-10-24T09:11:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T09:10:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-24T09:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T09:11:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T09:11:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
