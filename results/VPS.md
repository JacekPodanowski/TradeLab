# VPS · 2026-10-24 09:56 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 40m · restarts 8 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 17h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 43m · restarts 30 · CPU 1.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 17h · restarts 0 · CPU 5.3% · mem 38 MiB of 128 MiB (29%)
- **harvester** running · up 34m · restarts 41 · CPU 5.2% · mem 386 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 2h 43m · restarts 8 · CPU 2.6% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 44m · restarts 8 · CPU 90.5% · mem 119 MiB of 256 MiB (47%)
- **research** running · up 2h 44m · restarts 8 · CPU 111.0% · mem 639 MiB of 6144 MiB (10%)
- **trader** running (healthy) · up 1d 23h · restarts 0 · CPU 0.8% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ a42898a (code 4e85b5a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-24 09:55 UTC (0m ago) · HEAD last moved 10-24 09:49 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 4e85b5a · dashboard 4e85b5a · lab-api 4e85b5a · lab-sync 4e85b5a · research 4e85b5a · trader efc9857 · main's code 4e85b5a

## Cron
- lab_ops: last 10-24 09:55 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 09:55 UTC (1m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-24 09:07 UTC (49m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 09:56 UTC (-1m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 09:55 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T09:56:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"4e85b5a","commit":"a42898a","head_moved":"2026-10-24T09:49:47+00:00","last_fetch":"2026-10-24T09:55:03+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4e85b5a","dashboard":"4e85b5a","lab-api":"4e85b5a","lab-sync":"4e85b5a","research":"4e85b5a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.2,"restarts":8,"service":"analyzer","state":"running","uptime_s":9611},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":495039},{"commit":null,"cpu_pct":1.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.5,"restarts":30,"service":"dashboard","state":"running","uptime_s":9827},{"commit":null,"cpu_pct":5.3,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.7,"restarts":0,"service":"db","state":"running","uptime_s":495039},{"commit":null,"cpu_pct":5.17,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":386.0,"restarts":41,"service":"harvester","state":"running","uptime_s":2056},{"commit":null,"cpu_pct":2.62,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":8,"service":"lab-api","state":"running","uptime_s":9821},{"commit":null,"cpu_pct":90.45,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":119.1,"restarts":8,"service":"lab-sync","state":"running","uptime_s":9872},{"commit":null,"cpu_pct":110.97,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":638.6,"restarts":8,"service":"research","state":"running","uptime_s":9866},{"commit":"efc9857b8379","cpu_pct":0.78,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.2,"restarts":0,"service":"trader","state":"running","uptime_s":171255}],"cron":{"lab_ops":{"at":"2026-10-24T09:55:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T09:55:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-24T09:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T09:55:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T09:56:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
