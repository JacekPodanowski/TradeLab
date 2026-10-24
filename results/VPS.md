# VPS · 2026-10-24 11:37 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 21m · restarts 8 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 19h · restarts 0 · CPU 2.9% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4h 24m · restarts 30 · CPU 0.3% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 19h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 12m · restarts 44 · CPU 3.1% · mem 381 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 4h 24m · restarts 8 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 25m · restarts 8 · CPU 0.0% · mem 124 MiB of 256 MiB (49%)
- **research** running · up 4h 25m · restarts 8 · CPU 10.6% · mem 315 MiB of 6144 MiB (5%)
- **trader** running (healthy) · up 2d 1h · restarts 0 · CPU 0.7% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ 29b5a17 (code 4e85b5a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-24 11:36 UTC (0m ago) · HEAD last moved 10-24 11:24 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 4e85b5a · dashboard 4e85b5a · lab-api 4e85b5a · lab-sync 4e85b5a · research 4e85b5a · trader efc9857 · main's code 4e85b5a

## Cron
- lab_ops: last 10-24 11:36 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 11:35 UTC (1m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-24 11:07 UTC (30m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 11:36 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 11:37 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T11:37:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"4e85b5a","commit":"29b5a17","head_moved":"2026-10-24T11:24:58+00:00","last_fetch":"2026-10-24T11:36:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4e85b5a","dashboard":"4e85b5a","lab-api":"4e85b5a","lab-sync":"4e85b5a","research":"4e85b5a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.2,"restarts":8,"service":"analyzer","state":"running","uptime_s":15671},{"commit":null,"cpu_pct":2.88,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":501099},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.4,"restarts":30,"service":"dashboard","state":"running","uptime_s":15887},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.0,"restarts":0,"service":"db","state":"running","uptime_s":501099},{"commit":null,"cpu_pct":3.11,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":380.8,"restarts":44,"service":"harvester","state":"running","uptime_s":727},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":8,"service":"lab-api","state":"running","uptime_s":15882},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":124.5,"restarts":8,"service":"lab-sync","state":"running","uptime_s":15932},{"commit":null,"cpu_pct":10.64,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":315.1,"restarts":8,"service":"research","state":"running","uptime_s":15926},{"commit":"efc9857b8379","cpu_pct":0.72,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.1,"restarts":0,"service":"trader","state":"running","uptime_s":177315}],"cron":{"lab_ops":{"at":"2026-10-24T11:36:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T11:35:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-24T11:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T11:37:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T11:36:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
