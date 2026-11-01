# VPS · 2026-11-01 03:14 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 7m · restarts 16 · CPU 0.0% · mem 183 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 10h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 5h 8m · restarts 51 · CPU 0.6% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 13d 10h · restarts 0 · CPU 0.0% · mem 31 MiB of 128 MiB (24%)
- **harvester** running · up 4h 16m · restarts 11 · CPU 17.1% · mem 465 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 5h 9m · restarts 16 · CPU 0.4% · mem 63 MiB of 192 MiB (33%)
- **lab-sync** running · up 5h 9m · restarts 16 · CPU 0.0% · mem 158 MiB of 512 MiB (31%)
- **research** running · up 5h 8m · restarts 16 · CPU 1.5% · mem 1213 MiB of 4096 MiB (30%)
- **trader** running (healthy) · up 5d 13h · restarts 0 · CPU 1.1% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.55 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.1 of 95.8 GB used

## Checkout
- main @ b761bad (code 00e5eba) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 11-01 03:13 UTC (0m ago) · HEAD last moved 11-01 03:05 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 03:13 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 11-01 03:10 UTC (3m ago), exit 0, 1.5 s
- trader_autodeploy: last 11-01 03:07 UTC (7m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 03:13 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader ba3a5862d19d · Lab ba3a5862d19d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 03:11 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T03:14:02+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"00e5eba","commit":"b761bad","head_moved":"2026-11-01T03:05:35+00:00","last_fetch":"2026-11-01T03:13:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":182.9,"restarts":16,"service":"analyzer","state":"running","uptime_s":18469},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1162119},{"commit":null,"cpu_pct":0.61,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.4,"restarts":51,"service":"dashboard","state":"running","uptime_s":18512},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":30.9,"restarts":0,"service":"db","state":"running","uptime_s":1162119},{"commit":null,"cpu_pct":17.13,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":465.0,"restarts":11,"service":"harvester","state":"running","uptime_s":15406},{"commit":null,"cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.7,"restarts":16,"service":"lab-api","state":"running","uptime_s":18553},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":157.7,"restarts":16,"service":"lab-sync","state":"running","uptime_s":18564},{"commit":null,"cpu_pct":1.48,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1213.4,"restarts":16,"service":"research","state":"running","uptime_s":18535},{"commit":"efc9857b8379","cpu_pct":1.09,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.2,"restarts":0,"service":"trader","state":"running","uptime_s":481585}],"cron":{"lab_ops":{"at":"2026-11-01T03:13:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-11-01T03:10:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-11-01T03:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.55,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T03:11:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ba3a5862d19d","bundle_pending":null,"lab_bundle":"ba3a5862d19d","last_ok":"2026-11-01T03:13:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
