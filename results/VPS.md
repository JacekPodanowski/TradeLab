# VPS · 2026-10-24 12:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 54m · restarts 8 · CPU 0.0% · mem 79 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 5d 19h · restarts 0 · CPU 24.6% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4h 57m · restarts 30 · CPU 46.1% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 19h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 4m · restarts 45 · CPU 23.7% · mem 379 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 4h 57m · restarts 8 · CPU 3.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 58m · restarts 8 · CPU 0.0% · mem 121 MiB of 256 MiB (47%)
- **research** running · up 4h 58m · restarts 8 · CPU 0.1% · mem 322 MiB of 6144 MiB (5%)
- **trader** running (healthy) · up 2d 1h · restarts 0 · CPU 6.4% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ 4991bf6 (code 4e85b5a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-24 12:10 UTC (-1m ago) · HEAD last moved 10-24 11:56 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 4e85b5a · dashboard 4e85b5a · lab-api 4e85b5a · lab-sync 4e85b5a · research 4e85b5a · trader efc9857 · main's code 4e85b5a

## Cron
- lab_ops: last 10-24 12:09 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 12:10 UTC (0m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-24 12:07 UTC (3m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 12:10 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 12:10 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T12:10:04+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"4e85b5a","commit":"4991bf6","head_moved":"2026-10-24T11:56:27+00:00","last_fetch":"2026-10-24T12:10:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4e85b5a","dashboard":"4e85b5a","lab-api":"4e85b5a","lab-sync":"4e85b5a","research":"4e85b5a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":78.7,"restarts":8,"service":"analyzer","state":"running","uptime_s":17652},{"commit":null,"cpu_pct":24.55,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":503081},{"commit":null,"cpu_pct":46.1,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.4,"restarts":30,"service":"dashboard","state":"running","uptime_s":17869},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.0,"restarts":0,"service":"db","state":"running","uptime_s":503081},{"commit":null,"cpu_pct":23.74,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":378.6,"restarts":45,"service":"harvester","state":"running","uptime_s":246},{"commit":null,"cpu_pct":3.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":8,"service":"lab-api","state":"running","uptime_s":17863},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":121.4,"restarts":8,"service":"lab-sync","state":"running","uptime_s":17913},{"commit":null,"cpu_pct":0.07,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":322.5,"restarts":8,"service":"research","state":"running","uptime_s":17908},{"commit":"efc9857b8379","cpu_pct":6.36,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.3,"restarts":0,"service":"trader","state":"running","uptime_s":179296}],"cron":{"lab_ops":{"at":"2026-10-24T12:09:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T12:10:04+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-24T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T12:10:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T12:10:02+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
