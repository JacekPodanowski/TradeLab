# VPS · 2026-10-25 19:46 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 30m · restarts 11 · CPU 0.0% · mem 81 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 3h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 5h 30m · restarts 33 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 7d 3h · restarts 0 · CPU 5.3% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 29m · restarts 90 · CPU 6.4% · mem 421 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 5h 30m · restarts 11 · CPU 0.2% · mem 68 MiB of 256 MiB (26%)
- **lab-sync** running · up 5h 30m · restarts 11 · CPU 0.0% · mem 128 MiB of 256 MiB (50%)
- **research** running · up 5h 30m · restarts 11 · CPU 0.0% · mem 357 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 3d 9h · restarts 0 · CPU 0.6% · mem 206 MiB of 512 MiB (40%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.6 of 95.8 GB used

## Checkout
- main @ f12f3ee (code 47250a8) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-25 19:45 UTC (0m ago) · HEAD last moved 10-25 19:30 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 47250a8 · dashboard 47250a8 · lab-api 47250a8 · lab-sync 47250a8 · research 47250a8 · trader efc9857 · main's code 47250a8

## Cron
- lab_ops: last 10-25 19:45 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 19:45 UTC (1m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-25 19:07 UTC (39m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 19:45 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 744e43999e52 · Lab 744e43999e52 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 19:45 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T19:46:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"47250a8","commit":"f12f3ee","head_moved":"2026-10-25T19:30:31+00:00","last_fetch":"2026-10-25T19:45:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"47250a8","dashboard":"47250a8","lab-api":"47250a8","lab-sync":"47250a8","research":"47250a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":81.3,"restarts":11,"service":"analyzer","state":"running","uptime_s":19810},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":616840},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.8,"restarts":33,"service":"dashboard","state":"running","uptime_s":19815},{"commit":null,"cpu_pct":5.33,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":25.9,"restarts":0,"service":"db","state":"running","uptime_s":616840},{"commit":null,"cpu_pct":6.4,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":420.6,"restarts":90,"service":"harvester","state":"running","uptime_s":1773},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.5,"restarts":11,"service":"lab-api","state":"running","uptime_s":19807},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":127.5,"restarts":11,"service":"lab-sync","state":"running","uptime_s":19857},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":356.6,"restarts":11,"service":"research","state":"running","uptime_s":19841},{"commit":"efc9857b8379","cpu_pct":0.57,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":206.0,"restarts":0,"service":"trader","state":"running","uptime_s":293055}],"cron":{"lab_ops":{"at":"2026-10-25T19:45:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T19:45:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-25T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T19:45:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"744e43999e52","bundle_pending":null,"lab_bundle":"744e43999e52","last_ok":"2026-10-25T19:45:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
