# VPS · 2026-10-25 20:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 14m · restarts 11 · CPU 0.0% · mem 81 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 4h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 6h 14m · restarts 33 · CPU 0.3% · mem 71 MiB of 256 MiB (28%)
- **db** running (healthy) · up 7d 4h · restarts 0 · CPU 0.0% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 32m · restarts 91 · CPU 31.0% · mem 494 MiB of 1152 MiB (43%)
- **lab-api** running (healthy) · up 6h 14m · restarts 11 · CPU 0.3% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 6h 14m · restarts 11 · CPU 38.0% · mem 128 MiB of 256 MiB (50%)
- **research** running · up 6h 14m · restarts 11 · CPU 0.3% · mem 364 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 3d 10h · restarts 0 · CPU 112.8% · mem 206 MiB of 512 MiB (40%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.6 of 95.8 GB used

## Checkout
- main @ 23f29df (code 47250a8) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-25 20:30 UTC (-1m ago) · HEAD last moved 10-25 20:17 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 47250a8 · dashboard 47250a8 · lab-api 47250a8 · lab-sync 47250a8 · research 47250a8 · trader efc9857 · main's code 47250a8

## Cron
- lab_ops: last 10-25 20:29 UTC (1m ago), exit 0, 1.1 s
- lab_watchdog: last 10-25 20:30 UTC (-1m ago), exit 0, 2.7 s
- trader_autodeploy: last 10-25 20:07 UTC (23m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 20:30 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 744e43999e52 · Lab 744e43999e52 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 20:30 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T20:30:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"47250a8","commit":"23f29df","head_moved":"2026-10-25T20:17:31+00:00","last_fetch":"2026-10-25T20:30:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"47250a8","dashboard":"47250a8","lab-api":"47250a8","lab-sync":"47250a8","research":"47250a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":81.1,"restarts":11,"service":"analyzer","state":"running","uptime_s":22449},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":619479},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.9,"restarts":33,"service":"dashboard","state":"running","uptime_s":22454},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":25.8,"restarts":0,"service":"db","state":"running","uptime_s":619479},{"commit":null,"cpu_pct":30.96,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":494.5,"restarts":91,"service":"harvester","state":"running","uptime_s":1949},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":11,"service":"lab-api","state":"running","uptime_s":22446},{"commit":null,"cpu_pct":38.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":128.2,"restarts":11,"service":"lab-sync","state":"running","uptime_s":22496},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":364.0,"restarts":11,"service":"research","state":"running","uptime_s":22480},{"commit":"efc9857b8379","cpu_pct":112.76,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":205.8,"restarts":0,"service":"trader","state":"running","uptime_s":295694}],"cron":{"lab_ops":{"at":"2026-10-25T20:29:02+00:00","exit":0,"seconds":1.1},"lab_watchdog":{"at":"2026-10-25T20:30:05+00:00","exit":0,"seconds":2.7},"trader_autodeploy":{"at":"2026-10-25T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T20:30:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"744e43999e52","bundle_pending":null,"lab_bundle":"744e43999e52","last_ok":"2026-10-25T20:30:02+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
