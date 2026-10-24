# VPS · 2026-10-24 09:23 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 7m · restarts 8 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 16h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 10m · restarts 30 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 16h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 1m · restarts 41 · CPU 5.0% · mem 385 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 2h 10m · restarts 8 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 11m · restarts 8 · CPU 0.0% · mem 122 MiB of 256 MiB (48%)
- **research** running · up 2h 11m · restarts 8 · CPU 0.0% · mem 268 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 1d 23h · restarts 0 · CPU 1.1% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ 15da9d8 (code 4e85b5a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-24 09:22 UTC (0m ago) · HEAD last moved 10-24 09:18 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 4e85b5a · dashboard 4e85b5a · lab-api 4e85b5a · lab-sync 4e85b5a · research 4e85b5a · trader efc9857 · main's code 4e85b5a

## Cron
- lab_ops: last 10-24 09:22 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 09:20 UTC (2m ago), exit 0, 3.3 s
- trader_autodeploy: last 10-24 09:07 UTC (16m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 09:22 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 09:22 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T09:23:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"4e85b5a","commit":"15da9d8","head_moved":"2026-10-24T09:18:14+00:00","last_fetch":"2026-10-24T09:22:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4e85b5a","dashboard":"4e85b5a","lab-api":"4e85b5a","lab-sync":"4e85b5a","research":"4e85b5a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.2,"restarts":8,"service":"analyzer","state":"running","uptime_s":7632},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":493060},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.5,"restarts":30,"service":"dashboard","state":"running","uptime_s":7848},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.7,"restarts":0,"service":"db","state":"running","uptime_s":493060},{"commit":null,"cpu_pct":5.04,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":384.6,"restarts":41,"service":"harvester","state":"running","uptime_s":77},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":8,"service":"lab-api","state":"running","uptime_s":7842},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":122.2,"restarts":8,"service":"lab-sync","state":"running","uptime_s":7893},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":268.4,"restarts":8,"service":"research","state":"running","uptime_s":7887},{"commit":"efc9857b8379","cpu_pct":1.13,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.4,"restarts":0,"service":"trader","state":"running","uptime_s":169276}],"cron":{"lab_ops":{"at":"2026-10-24T09:22:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T09:20:04+00:00","exit":0,"seconds":3.3},"trader_autodeploy":{"at":"2026-10-24T09:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T09:22:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T09:22:24+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
