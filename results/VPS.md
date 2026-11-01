# VPS · 2026-11-01 08:27 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 20m · restarts 16 · CPU 0.0% · mem 189 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 16h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 10h 21m · restarts 51 · CPU 0.2% · mem 70 MiB of 256 MiB (27%)
- **db** running (healthy) · up 13d 16h · restarts 0 · CPU 0.0% · mem 32 MiB of 128 MiB (25%)
- **harvester** running · up 35m · restarts 13 · CPU 7.9% · mem 422 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 10h 22m · restarts 16 · CPU 0.6% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 10h 22m · restarts 16 · CPU 0.0% · mem 143 MiB of 512 MiB (28%)
- **research** running · up 10h 21m · restarts 16 · CPU 0.0% · mem 738 MiB of 4096 MiB (18%)
- **trader** running (healthy) · up 5d 18h · restarts 0 · CPU 50.8% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.3 of 95.8 GB used

## Checkout
- main @ 01df9c9 (code 00e5eba) · behind main 0 (as of the last fetch) · 11 changed tracked file(s)
- last fetch 11-01 08:27 UTC (0m ago) · HEAD last moved 11-01 08:21 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 08:26 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 08:25 UTC (2m ago), exit 0, 1.4 s
- trader_autodeploy: last 11-01 08:07 UTC (20m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 08:26 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62feeeb368d · Lab b62feeeb368d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 08:26 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T08:27:04+00:00","checkout":{"behind":0,"branch":"main","changed":11,"code_commit":"00e5eba","commit":"01df9c9","head_moved":"2026-11-01T08:21:46+00:00","last_fetch":"2026-11-01T08:27:00+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":188.7,"restarts":16,"service":"analyzer","state":"running","uptime_s":37250},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1180901},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.1,"restarts":51,"service":"dashboard","state":"running","uptime_s":37294},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.9,"restarts":0,"service":"db","state":"running","uptime_s":1180901},{"commit":null,"cpu_pct":7.93,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":422.1,"restarts":13,"service":"harvester","state":"running","uptime_s":2151},{"commit":null,"cpu_pct":0.59,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.2,"restarts":16,"service":"lab-api","state":"running","uptime_s":37334},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":142.6,"restarts":16,"service":"lab-sync","state":"running","uptime_s":37346},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":738.1,"restarts":16,"service":"research","state":"running","uptime_s":37317},{"commit":"efc9857b8379","cpu_pct":50.83,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.3,"restarts":0,"service":"trader","state":"running","uptime_s":500367}],"cron":{"lab_ops":{"at":"2026-11-01T08:26:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T08:25:02+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-11-01T08:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T08:26:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62feeeb368d","bundle_pending":null,"lab_bundle":"b62feeeb368d","last_ok":"2026-11-01T08:26:58+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
