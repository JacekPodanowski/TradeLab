# VPS · 2026-10-24 21:56 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 35m · restarts 9 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 6d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 7h 37m · restarts 31 · CPU 1.0% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 6d 5h · restarts 0 · CPU 4.2% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 15m · restarts 59 · CPU 0.0% · mem 13 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 7h 37m · restarts 9 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 7h 38m · restarts 9 · CPU 0.0% · mem 133 MiB of 256 MiB (52%)
- **research** running · up 7h 37m · restarts 9 · CPU 0.0% · mem 328 MiB of 6144 MiB (5%)
- **trader** running (healthy) · up 2d 11h · restarts 0 · CPU 0.6% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.3 of 95.8 GB used

## Checkout
- main @ d1ba04b (code c94e2b4) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-24 21:55 UTC (0m ago) · HEAD last moved 10-24 21:41 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer c94e2b4 · dashboard c94e2b4 · lab-api c94e2b4 · lab-sync c94e2b4 · research c94e2b4 · trader efc9857 · main's code c94e2b4

## Cron
- lab_ops: last 10-24 21:55 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-24 21:55 UTC (1m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-24 21:07 UTC (49m ago), exit 0, 0.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 21:55 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 21:55 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T21:56:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"c94e2b4","commit":"d1ba04b","head_moved":"2026-10-24T21:41:34+00:00","last_fetch":"2026-10-24T21:55:15+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c94e2b4","dashboard":"c94e2b4","lab-api":"c94e2b4","lab-sync":"c94e2b4","research":"c94e2b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.5,"restarts":9,"service":"analyzer","state":"running","uptime_s":27314},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":538240},{"commit":null,"cpu_pct":1.03,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":31,"service":"dashboard","state":"running","uptime_s":27451},{"commit":null,"cpu_pct":4.24,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.2,"restarts":0,"service":"db","state":"running","uptime_s":538240},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":12.9,"restarts":59,"service":"harvester","state":"running","uptime_s":918},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":9,"service":"lab-api","state":"running","uptime_s":27444},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":132.8,"restarts":9,"service":"lab-sync","state":"running","uptime_s":27484},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":328.3,"restarts":9,"service":"research","state":"running","uptime_s":27445},{"commit":"efc9857b8379","cpu_pct":0.63,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.2,"restarts":0,"service":"trader","state":"running","uptime_s":214455}],"cron":{"lab_ops":{"at":"2026-10-24T21:55:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-24T21:55:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-24T21:07:02+00:00","exit":0,"seconds":0.1}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T21:55:37+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T21:55:12+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
