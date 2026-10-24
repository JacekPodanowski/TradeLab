# VPS · 2026-10-24 19:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 40m · restarts 9 · CPU 0.0% · mem 73 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 6d 2h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 4h 42m · restarts 31 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 6d 2h · restarts 0 · CPU 0.2% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 4m · restarts 55 · CPU 51.8% · mem 386 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 4h 42m · restarts 9 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 43m · restarts 9 · CPU 0.0% · mem 118 MiB of 256 MiB (46%)
- **research** running · up 4h 42m · restarts 9 · CPU 2.5% · mem 305 MiB of 6144 MiB (5%)
- **trader** running (healthy) · up 2d 8h · restarts 0 · CPU 8.0% · mem 223 MiB of 512 MiB (44%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.3 of 95.8 GB used

## Checkout
- main @ 533df58 (code c94e2b4) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-24 19:00 UTC (0m ago) · HEAD last moved 10-24 18:46 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer c94e2b4 · dashboard c94e2b4 · lab-api c94e2b4 · lab-sync c94e2b4 · research c94e2b4 · trader efc9857 · main's code c94e2b4

## Cron
- lab_ops: last 10-24 19:00 UTC (0m ago), exit 0, 2.4 s
- lab_watchdog: last 10-24 19:00 UTC (0m ago), exit 0, 2.3 s
- trader_autodeploy: last 10-24 18:07 UTC (53m ago), exit 0, 4.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 19:00 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 19:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T19:01:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"c94e2b4","commit":"533df58","head_moved":"2026-10-24T18:46:26+00:00","last_fetch":"2026-10-24T19:00:14+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c94e2b4","dashboard":"c94e2b4","lab-api":"c94e2b4","lab-sync":"c94e2b4","research":"c94e2b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":73.2,"restarts":9,"service":"analyzer","state":"running","uptime_s":16813},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":527738},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":31,"service":"dashboard","state":"running","uptime_s":16950},{"commit":null,"cpu_pct":0.17,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.8,"restarts":0,"service":"db","state":"running","uptime_s":527738},{"commit":null,"cpu_pct":51.75,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":385.6,"restarts":55,"service":"harvester","state":"running","uptime_s":273},{"commit":null,"cpu_pct":0.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":9,"service":"lab-api","state":"running","uptime_s":16942},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":118.5,"restarts":9,"service":"lab-sync","state":"running","uptime_s":16983},{"commit":null,"cpu_pct":2.51,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":305.0,"restarts":9,"service":"research","state":"running","uptime_s":16944},{"commit":"efc9857b8379","cpu_pct":7.96,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":223.2,"restarts":0,"service":"trader","state":"running","uptime_s":203954}],"cron":{"lab_ops":{"at":"2026-10-24T19:00:04+00:00","exit":0,"seconds":2.4},"lab_watchdog":{"at":"2026-10-24T19:00:03+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-10-24T18:07:06+00:00","exit":0,"seconds":4.5}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T19:00:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T19:00:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
