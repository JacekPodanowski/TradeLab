# VPS · 2026-10-25 21:47 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 31m · restarts 11 · CPU 0.0% · mem 81 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 5h · restarts 0 · CPU 2.7% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 7h 31m · restarts 33 · CPU 0.2% · mem 71 MiB of 256 MiB (28%)
- **db** running (healthy) · up 7d 5h · restarts 0 · CPU 0.0% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 27m · restarts 93 · CPU 1.6% · mem 389 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 7h 31m · restarts 11 · CPU 0.2% · mem 63 MiB of 256 MiB (24%)
- **lab-sync** running · up 7h 31m · restarts 11 · CPU 0.1% · mem 134 MiB of 256 MiB (52%)
- **research** running · up 7h 31m · restarts 11 · CPU 0.0% · mem 368 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 3d 11h · restarts 0 · CPU 1.5% · mem 206 MiB of 512 MiB (40%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.6 of 95.8 GB used

## Checkout
- main @ 62a6d53 (code 47250a8) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-25 21:46 UTC (0m ago) · HEAD last moved 10-25 21:36 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 47250a8 · dashboard 47250a8 · lab-api 47250a8 · lab-sync 47250a8 · research 47250a8 · trader efc9857 · main's code 47250a8

## Cron
- lab_ops: last 10-25 21:46 UTC (0m ago), exit 0, 1.7 s
- lab_watchdog: last 10-25 21:45 UTC (1m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-25 21:07 UTC (40m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 21:46 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 744e43999e52 · Lab 744e43999e52 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 21:47 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T21:47:01+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"47250a8","commit":"62a6d53","head_moved":"2026-10-25T21:36:03+00:00","last_fetch":"2026-10-25T21:46:29+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"47250a8","dashboard":"47250a8","lab-api":"47250a8","lab-sync":"47250a8","research":"47250a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":81.1,"restarts":11,"service":"analyzer","state":"running","uptime_s":27067},{"commit":null,"cpu_pct":2.73,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":624098},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.9,"restarts":33,"service":"dashboard","state":"running","uptime_s":27073},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":25.8,"restarts":0,"service":"db","state":"running","uptime_s":624098},{"commit":null,"cpu_pct":1.63,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":389.2,"restarts":93,"service":"harvester","state":"running","uptime_s":1644},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.7,"restarts":11,"service":"lab-api","state":"running","uptime_s":27065},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":134.2,"restarts":11,"service":"lab-sync","state":"running","uptime_s":27115},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":367.9,"restarts":11,"service":"research","state":"running","uptime_s":27099},{"commit":"efc9857b8379","cpu_pct":1.52,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":205.8,"restarts":0,"service":"trader","state":"running","uptime_s":300313}],"cron":{"lab_ops":{"at":"2026-10-25T21:46:03+00:00","exit":0,"seconds":1.7},"lab_watchdog":{"at":"2026-10-25T21:45:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-25T21:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T21:47:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"744e43999e52","bundle_pending":null,"lab_bundle":"744e43999e52","last_ok":"2026-10-25T21:46:25+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
