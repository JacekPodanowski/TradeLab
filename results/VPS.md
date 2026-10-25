# VPS · 2026-10-25 18:18 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 2m · restarts 11 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4h 2m · restarts 33 · CPU 0.5% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 7d 1h · restarts 0 · CPU 0.0% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 23m · restarts 88 · CPU 0.0% · mem 12 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 4h 2m · restarts 11 · CPU 0.7% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 4h 2m · restarts 11 · CPU 0.0% · mem 127 MiB of 256 MiB (50%)
- **research** running · up 4h 2m · restarts 11 · CPU 0.0% · mem 344 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 3d 7h · restarts 0 · CPU 1.1% · mem 206 MiB of 512 MiB (40%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.6 of 95.8 GB used

## Checkout
- main @ 0b46558 (code 47250a8) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-25 18:17 UTC (0m ago) · HEAD last moved 10-25 18:11 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 47250a8 · dashboard 47250a8 · lab-api 47250a8 · lab-sync 47250a8 · research 47250a8 · trader efc9857 · main's code 47250a8

## Cron
- lab_ops: last 10-25 18:17 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 18:15 UTC (3m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-25 18:07 UTC (10m ago), exit 0, 3.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 18:17 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 744e43999e52 · Lab 744e43999e52 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 18:17 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T18:18:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"47250a8","commit":"0b46558","head_moved":"2026-10-25T18:11:55+00:00","last_fetch":"2026-10-25T18:17:14+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"47250a8","dashboard":"47250a8","lab-api":"47250a8","lab-sync":"47250a8","research":"47250a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.0,"restarts":11,"service":"analyzer","state":"running","uptime_s":14530},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":611560},{"commit":null,"cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.8,"restarts":33,"service":"dashboard","state":"running","uptime_s":14535},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":25.6,"restarts":0,"service":"db","state":"running","uptime_s":611560},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":12.1,"restarts":88,"service":"harvester","state":"running","uptime_s":1417},{"commit":null,"cpu_pct":0.68,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":11,"service":"lab-api","state":"running","uptime_s":14527},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":127.4,"restarts":11,"service":"lab-sync","state":"running","uptime_s":14577},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":343.6,"restarts":11,"service":"research","state":"running","uptime_s":14561},{"commit":"efc9857b8379","cpu_pct":1.13,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":205.8,"restarts":0,"service":"trader","state":"running","uptime_s":287775}],"cron":{"lab_ops":{"at":"2026-10-25T18:17:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T18:15:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-25T18:07:05+00:00","exit":0,"seconds":3.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T18:17:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"744e43999e52","bundle_pending":null,"lab_bundle":"744e43999e52","last_ok":"2026-10-25T18:17:06+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
