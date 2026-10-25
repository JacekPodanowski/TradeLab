# VPS · 2026-10-25 15:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 54m · restarts 11 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 6d 22h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 54m · restarts 33 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 6d 22h · restarts 0 · CPU 0.9% · mem 25 MiB of 128 MiB (20%)
- **harvester** running · up 39m · restarts 83 · CPU 1.9% · mem 386 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 54m · restarts 11 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 54m · restarts 11 · CPU 0.0% · mem 115 MiB of 256 MiB (45%)
- **research** running · up 54m · restarts 11 · CPU 0.0% · mem 207 MiB of 6144 MiB (3%)
- **trader** running (healthy) · up 3d 4h · restarts 0 · CPU 2.6% · mem 211 MiB of 512 MiB (41%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.5 of 95.8 GB used

## Checkout
- main @ f5104ef (code 47250a8) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-25 15:09 UTC (0m ago) · HEAD last moved 10-25 15:02 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 47250a8 · dashboard 47250a8 · lab-api 47250a8 · lab-sync 47250a8 · research 47250a8 · trader efc9857 · main's code 47250a8

## Cron
- lab_ops: last 10-25 15:09 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 15:10 UTC (0m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-25 15:07 UTC (3m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 15:09 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 4e5e26714335 · Lab 4e5e26714335 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 15:09 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T15:10:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"47250a8","commit":"f5104ef","head_moved":"2026-10-25T15:02:37+00:00","last_fetch":"2026-10-25T15:09:58+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"47250a8","dashboard":"47250a8","lab-api":"47250a8","lab-sync":"47250a8","research":"47250a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":11,"service":"analyzer","state":"running","uptime_s":3249},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":8.0,"restarts":0,"service":"autoheal","state":"running","uptime_s":600280},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.8,"restarts":33,"service":"dashboard","state":"running","uptime_s":3255},{"commit":null,"cpu_pct":0.86,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":25.1,"restarts":0,"service":"db","state":"running","uptime_s":600280},{"commit":null,"cpu_pct":1.95,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":386.2,"restarts":83,"service":"harvester","state":"running","uptime_s":2388},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":11,"service":"lab-api","state":"running","uptime_s":3247},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":114.7,"restarts":11,"service":"lab-sync","state":"running","uptime_s":3297},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":207.3,"restarts":11,"service":"research","state":"running","uptime_s":3281},{"commit":"efc9857b8379","cpu_pct":2.56,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.7,"restarts":0,"service":"trader","state":"running","uptime_s":276495}],"cron":{"lab_ops":{"at":"2026-10-25T15:09:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T15:10:02+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-25T15:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T15:09:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4e5e26714335","bundle_pending":null,"lab_bundle":"4e5e26714335","last_ok":"2026-10-25T15:09:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
