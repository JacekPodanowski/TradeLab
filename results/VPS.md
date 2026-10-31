# VPS · 2026-10-31 10:02 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 11h · restarts 15 · CPU 0.0% · mem 41 MiB of 3008 MiB (1%)
- **autoheal** running (healthy) · up 12d 17h · restarts 0 · CPU 4.4% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2d 11h · restarts 50 · CPU 0.5% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 12d 17h · restarts 0 · CPU 0.0% · mem 25 MiB of 128 MiB (19%)
- **harvester** running · up 1h 23m · restarts 2 · CPU 4.1% · mem 537 MiB of 1152 MiB (47%)
- **lab-api** running (healthy) · up 2d 11h · restarts 15 · CPU 0.2% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 11h · restarts 15 · CPU 106.4% · mem 264 MiB of 384 MiB (69%)
- **research** running · up 2d 11h · restarts 15 · CPU 0.0% · mem 1241 MiB of 4096 MiB (30%)
- **trader** running (healthy) · up 4d 20h · restarts 0 · CPU 3.4% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.7 of 95.8 GB used

## Checkout
- main @ 0a2ee34 (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-31 10:01 UTC (0m ago) · HEAD last moved 10-31 09:51 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 10:01 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 10:00 UTC (1m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-31 09:07 UTC (54m ago), exit 0, 3.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 10:02 UTC (-1m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5584407e6909 · Lab 5584407e6909 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 10:01 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T10:02:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"0a2ee34","head_moved":"2026-10-31T09:51:41+00:00","last_fetch":"2026-10-31T10:01:03+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":41.4,"restarts":15,"service":"analyzer","state":"running","uptime_s":215032},{"commit":null,"cpu_pct":4.38,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1100199},{"commit":null,"cpu_pct":0.54,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":215208},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":24.7,"restarts":0,"service":"db","state":"running","uptime_s":1100199},{"commit":null,"cpu_pct":4.09,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":536.9,"restarts":2,"service":"harvester","state":"running","uptime_s":5014},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.9,"restarts":15,"service":"lab-api","state":"running","uptime_s":215247},{"commit":null,"cpu_pct":106.4,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":263.6,"restarts":15,"service":"lab-sync","state":"running","uptime_s":215261},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1241.1,"restarts":15,"service":"research","state":"running","uptime_s":215207},{"commit":"efc9857b8379","cpu_pct":3.35,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.9,"restarts":0,"service":"trader","state":"running","uptime_s":419665}],"cron":{"lab_ops":{"at":"2026-10-31T10:01:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T10:00:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-31T09:07:05+00:00","exit":0,"seconds":3.8}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T10:01:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5584407e6909","bundle_pending":null,"lab_bundle":"5584407e6909","last_ok":"2026-10-31T10:02:03+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
