# VPS · 2026-10-25 05:37 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 21m · restarts 10 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 6d 13h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 3h 25m · restarts 32 · CPU 0.3% · mem 71 MiB of 256 MiB (28%)
- **db** running (healthy) · up 6d 13h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 1m · restarts 70 · CPU 14.2% · mem 394 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 3h 25m · restarts 10 · CPU 1.0% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 26m · restarts 10 · CPU 0.0% · mem 121 MiB of 256 MiB (47%)
- **research** running · up 3h 24m · restarts 10 · CPU 0.0% · mem 355 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 2d 19h · restarts 0 · CPU 3.1% · mem 219 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.4 of 95.8 GB used

## Checkout
- main @ 40cf43a (code 2a3e73b) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-25 05:36 UTC (0m ago) · HEAD last moved 10-25 05:21 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 05:36 UTC (0m ago), exit 0, 2.8 s
- lab_watchdog: last 10-25 05:35 UTC (1m ago), exit 0, 2.7 s
- trader_autodeploy: last 10-25 05:07 UTC (30m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 05:36 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader cb4ff8f6c03f · Lab cb4ff8f6c03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 05:36 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T05:37:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"2a3e73b","commit":"40cf43a","head_moved":"2026-10-25T05:21:57+00:00","last_fetch":"2026-10-25T05:36:47+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.3,"restarts":10,"service":"analyzer","state":"running","uptime_s":12065},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":565898},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.2,"restarts":32,"service":"dashboard","state":"running","uptime_s":12353},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.3,"restarts":0,"service":"db","state":"running","uptime_s":565898},{"commit":null,"cpu_pct":14.17,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":393.7,"restarts":70,"service":"harvester","state":"running","uptime_s":90},{"commit":null,"cpu_pct":0.97,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":10,"service":"lab-api","state":"running","uptime_s":12343},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":120.7,"restarts":10,"service":"lab-sync","state":"running","uptime_s":12360},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":354.6,"restarts":10,"service":"research","state":"running","uptime_s":12296},{"commit":"efc9857b8379","cpu_pct":3.15,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":219.2,"restarts":0,"service":"trader","state":"running","uptime_s":242114}],"cron":{"lab_ops":{"at":"2026-10-25T05:36:04+00:00","exit":0,"seconds":2.8},"lab_watchdog":{"at":"2026-10-25T05:35:04+00:00","exit":0,"seconds":2.7},"trader_autodeploy":{"at":"2026-10-25T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T05:36:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"cb4ff8f6c03f","bundle_pending":null,"lab_bundle":"cb4ff8f6c03f","last_ok":"2026-10-25T05:36:45+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
