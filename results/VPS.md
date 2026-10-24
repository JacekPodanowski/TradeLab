# VPS · 2026-10-24 12:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 18m · restarts 8 · CPU 0.0% · mem 78 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 5d 20h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 5h 21m · restarts 30 · CPU 0.3% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 20h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 28m · restarts 45 · CPU 2.2% · mem 391 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 5h 21m · restarts 8 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 5h 22m · restarts 8 · CPU 0.0% · mem 126 MiB of 256 MiB (49%)
- **research** running · up 5h 22m · restarts 8 · CPU 0.0% · mem 325 MiB of 6144 MiB (5%)
- **trader** running (healthy) · up 2d 2h · restarts 0 · CPU 0.5% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ 2388b26 (code 4e85b5a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-24 12:33 UTC (0m ago) · HEAD last moved 10-24 12:28 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 4e85b5a · dashboard 4e85b5a · lab-api 4e85b5a · lab-sync 4e85b5a · research 4e85b5a · trader efc9857 · main's code 4e85b5a

## Cron
- lab_ops: last 10-24 12:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 12:30 UTC (4m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-24 12:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 12:33 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 12:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T12:34:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"4e85b5a","commit":"2388b26","head_moved":"2026-10-24T12:28:04+00:00","last_fetch":"2026-10-24T12:33:20+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4e85b5a","dashboard":"4e85b5a","lab-api":"4e85b5a","lab-sync":"4e85b5a","research":"4e85b5a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":78.5,"restarts":8,"service":"analyzer","state":"running","uptime_s":19091},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":504519},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.4,"restarts":30,"service":"dashboard","state":"running","uptime_s":19307},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.6,"restarts":0,"service":"db","state":"running","uptime_s":504519},{"commit":null,"cpu_pct":2.18,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":390.8,"restarts":45,"service":"harvester","state":"running","uptime_s":1685},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":8,"service":"lab-api","state":"running","uptime_s":19302},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":125.5,"restarts":8,"service":"lab-sync","state":"running","uptime_s":19352},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":325.1,"restarts":8,"service":"research","state":"running","uptime_s":19346},{"commit":"efc9857b8379","cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.2,"restarts":0,"service":"trader","state":"running","uptime_s":180735}],"cron":{"lab_ops":{"at":"2026-10-24T12:33:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T12:30:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-24T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T12:33:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T12:33:15+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
