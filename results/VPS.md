# VPS · 2026-10-31 23:46 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 39m · restarts 16 · CPU 0.0% · mem 184 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 7h · restarts 0 · CPU 8.9% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 40m · restarts 51 · CPU 0.4% · mem 70 MiB of 256 MiB (28%)
- **db** running (healthy) · up 13d 7h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (30%)
- **harvester** running · up 48m · restarts 11 · CPU 5.4% · mem 412 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 1h 41m · restarts 16 · CPU 0.2% · mem 65 MiB of 192 MiB (34%)
- **lab-sync** running · up 1h 41m · restarts 16 · CPU 0.0% · mem 124 MiB of 384 MiB (32%)
- **research** running · up 1h 40m · restarts 16 · CPU 0.0% · mem 428 MiB of 4096 MiB (10%)
- **trader** running (healthy) · up 5d 10h · restarts 0 · CPU 1.7% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.0 of 95.8 GB used

## Checkout
- main @ e55d3de (code 00e5eba) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-31 23:45 UTC (0m ago) · HEAD last moved 10-31 23:40 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 10-31 23:45 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 23:45 UTC (0m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-31 23:07 UTC (38m ago), exit 0, 9.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 23:45 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader f25eb650a783 · Lab f25eb650a783 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 23:45 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T23:46:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"00e5eba","commit":"e55d3de","head_moved":"2026-10-31T23:40:10+00:00","last_fetch":"2026-10-31T23:45:25+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":184.2,"restarts":16,"service":"analyzer","state":"running","uptime_s":5988},{"commit":null,"cpu_pct":8.93,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1149639},{"commit":null,"cpu_pct":0.42,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.4,"restarts":51,"service":"dashboard","state":"running","uptime_s":6032},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.0,"restarts":0,"service":"db","state":"running","uptime_s":1149639},{"commit":null,"cpu_pct":5.39,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":411.5,"restarts":11,"service":"harvester","state":"running","uptime_s":2926},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.2,"restarts":16,"service":"lab-api","state":"running","uptime_s":6072},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":124.4,"restarts":16,"service":"lab-sync","state":"running","uptime_s":6084},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":428.0,"restarts":16,"service":"research","state":"running","uptime_s":6054},{"commit":"efc9857b8379","cpu_pct":1.69,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.5,"restarts":0,"service":"trader","state":"running","uptime_s":469105}],"cron":{"lab_ops":{"at":"2026-10-31T23:45:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T23:45:04+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-31T23:07:11+00:00","exit":0,"seconds":9.1}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T23:45:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f25eb650a783","bundle_pending":null,"lab_bundle":"f25eb650a783","last_ok":"2026-10-31T23:45:21+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
