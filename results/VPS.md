# VPS · 2026-10-25 06:53 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 37m · restarts 10 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 6d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4h 41m · restarts 32 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 6d 14h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 36m · restarts 71 · CPU 2.0% · mem 390 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 4h 41m · restarts 10 · CPU 0.3% · mem 63 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 42m · restarts 10 · CPU 0.0% · mem 125 MiB of 256 MiB (49%)
- **research** running · up 4h 40m · restarts 10 · CPU 0.0% · mem 385 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 2d 20h · restarts 0 · CPU 1.0% · mem 219 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.4 of 95.8 GB used

## Checkout
- main @ ca99c4a (code 2a3e73b) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-25 06:52 UTC (0m ago) · HEAD last moved 10-25 06:40 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 06:52 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 06:50 UTC (2m ago), exit 0, 3.4 s
- trader_autodeploy: last 10-25 06:07 UTC (46m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 06:52 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader cb4ff8f6c03f · Lab cb4ff8f6c03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 06:52 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T06:53:02+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"2a3e73b","commit":"ca99c4a","head_moved":"2026-10-25T06:40:33+00:00","last_fetch":"2026-10-25T06:52:11+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.3,"restarts":10,"service":"analyzer","state":"running","uptime_s":16626},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":570459},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.5,"restarts":32,"service":"dashboard","state":"running","uptime_s":16914},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.3,"restarts":0,"service":"db","state":"running","uptime_s":570459},{"commit":null,"cpu_pct":2.04,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":389.5,"restarts":71,"service":"harvester","state":"running","uptime_s":2187},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.6,"restarts":10,"service":"lab-api","state":"running","uptime_s":16904},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":125.4,"restarts":10,"service":"lab-sync","state":"running","uptime_s":16921},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":385.3,"restarts":10,"service":"research","state":"running","uptime_s":16857},{"commit":"efc9857b8379","cpu_pct":1.0,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":219.2,"restarts":0,"service":"trader","state":"running","uptime_s":246675}],"cron":{"lab_ops":{"at":"2026-10-25T06:52:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T06:50:04+00:00","exit":0,"seconds":3.4},"trader_autodeploy":{"at":"2026-10-25T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T06:52:30+00:00"},"trader":{"broker_connected":true,"bundle_applied":"cb4ff8f6c03f","bundle_pending":null,"lab_bundle":"cb4ff8f6c03f","last_ok":"2026-10-25T06:52:06+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
