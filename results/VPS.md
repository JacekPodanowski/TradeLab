# VPS · 2026-10-24 17:02 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 41m · restarts 9 · CPU 0.0% · mem 73 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 6d 0h · restarts 0 · CPU 16.3% · mem 9 MiB of 64 MiB (14%)
- **dashboard** running (healthy) · up 2h 43m · restarts 31 · CPU 1.1% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 6d 0h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 8m · restarts 52 · CPU 5.0% · mem 378 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 2h 43m · restarts 9 · CPU 0.3% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 44m · restarts 9 · CPU 0.0% · mem 114 MiB of 256 MiB (44%)
- **research** running · up 2h 43m · restarts 9 · CPU 113.0% · mem 732 MiB of 6144 MiB (12%)
- **trader** running (healthy) · up 2d 6h · restarts 0 · CPU 2.8% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.2 of 95.8 GB used

## Checkout
- main @ 1c45468 (code c94e2b4) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-24 17:01 UTC (0m ago) · HEAD last moved 10-24 16:55 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer c94e2b4 · dashboard c94e2b4 · lab-api c94e2b4 · lab-sync c94e2b4 · research c94e2b4 · trader efc9857 · main's code c94e2b4

## Cron
- lab_ops: last 10-24 17:01 UTC (1m ago), exit 0, 0.4 s
- lab_watchdog: last 10-24 17:00 UTC (2m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-24 16:07 UTC (55m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 17:01 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 17:01 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T17:02:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"c94e2b4","commit":"1c45468","head_moved":"2026-10-24T16:55:22+00:00","last_fetch":"2026-10-24T17:01:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c94e2b4","dashboard":"c94e2b4","lab-api":"c94e2b4","lab-sync":"c94e2b4","research":"c94e2b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":73.2,"restarts":9,"service":"analyzer","state":"running","uptime_s":9673},{"commit":null,"cpu_pct":16.27,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":8.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":520598},{"commit":null,"cpu_pct":1.06,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":31,"service":"dashboard","state":"running","uptime_s":9810},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.8,"restarts":0,"service":"db","state":"running","uptime_s":520598},{"commit":null,"cpu_pct":5.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":377.7,"restarts":52,"service":"harvester","state":"running","uptime_s":526},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":9,"service":"lab-api","state":"running","uptime_s":9802},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":113.8,"restarts":9,"service":"lab-sync","state":"running","uptime_s":9843},{"commit":null,"cpu_pct":113.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":731.9,"restarts":9,"service":"research","state":"running","uptime_s":9804},{"commit":"efc9857b8379","cpu_pct":2.83,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.2,"restarts":0,"service":"trader","state":"running","uptime_s":196814}],"cron":{"lab_ops":{"at":"2026-10-24T17:01:02+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-10-24T17:00:02+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-24T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T17:01:13+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T17:01:41+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
