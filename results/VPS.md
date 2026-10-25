# VPS · 2026-10-25 17:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 44m · restarts 11 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 0h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 44m · restarts 33 · CPU 2.0% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 7d 0h · restarts 0 · CPU 0.0% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 26m · restarts 86 · CPU 43.8% · mem 390 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 2h 44m · restarts 11 · CPU 0.3% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 44m · restarts 11 · CPU 0.0% · mem 118 MiB of 256 MiB (46%)
- **research** running · up 2h 44m · restarts 11 · CPU 157.4% · mem 846 MiB of 6144 MiB (14%)
- **trader** running (healthy) · up 3d 6h · restarts 0 · CPU 115.7% · mem 211 MiB of 512 MiB (41%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.6 of 95.8 GB used

## Checkout
- main @ 2d0d915 (code 47250a8) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-25 16:59 UTC (0m ago) · HEAD last moved 10-25 16:52 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 47250a8 · dashboard 47250a8 · lab-api 47250a8 · lab-sync 47250a8 · research 47250a8 · trader efc9857 · main's code 47250a8

## Cron
- lab_ops: last 10-25 16:59 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 17:00 UTC (-1m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-25 16:07 UTC (53m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 16:59 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 4e5e26714335 · Lab 4e5e26714335 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 16:58 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T17:00:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"47250a8","commit":"2d0d915","head_moved":"2026-10-25T16:52:51+00:00","last_fetch":"2026-10-25T16:59:10+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"47250a8","dashboard":"47250a8","lab-api":"47250a8","lab-sync":"47250a8","research":"47250a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.0,"restarts":11,"service":"analyzer","state":"running","uptime_s":9849},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":606879},{"commit":null,"cpu_pct":2.01,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.8,"restarts":33,"service":"dashboard","state":"running","uptime_s":9854},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":25.7,"restarts":0,"service":"db","state":"running","uptime_s":606879},{"commit":null,"cpu_pct":43.77,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":390.4,"restarts":86,"service":"harvester","state":"running","uptime_s":1601},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":11,"service":"lab-api","state":"running","uptime_s":9847},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":117.9,"restarts":11,"service":"lab-sync","state":"running","uptime_s":9896},{"commit":null,"cpu_pct":157.42,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":846.2,"restarts":11,"service":"research","state":"running","uptime_s":9880},{"commit":"efc9857b8379","cpu_pct":115.7,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.7,"restarts":0,"service":"trader","state":"running","uptime_s":283095}],"cron":{"lab_ops":{"at":"2026-10-25T16:59:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T17:00:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-25T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T16:58:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4e5e26714335","bundle_pending":null,"lab_bundle":"4e5e26714335","last_ok":"2026-10-25T16:59:08+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
