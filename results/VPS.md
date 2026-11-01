# VPS · 2026-11-01 06:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 19m · restarts 16 · CPU 0.0% · mem 186 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 8h 20m · restarts 51 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 13d 14h · restarts 0 · CPU 5.5% · mem 31 MiB of 128 MiB (25%)
- **harvester** running · up 5m · restarts 12 · CPU 4.8% · mem 403 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 8h 21m · restarts 16 · CPU 0.8% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 8h 21m · restarts 16 · CPU 0.0% · mem 146 MiB of 512 MiB (28%)
- **research** running · up 8h 20m · restarts 16 · CPU 0.0% · mem 738 MiB of 4096 MiB (18%)
- **trader** running (healthy) · up 5d 16h · restarts 0 · CPU 2.1% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.2 of 95.8 GB used

## Checkout
- main @ 7a90f57 (code 00e5eba) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-01 06:25 UTC (0m ago) · HEAD last moved 11-01 06:22 UTC (3m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 06:25 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 06:25 UTC (1m ago), exit 0, 1.8 s
- trader_autodeploy: last 11-01 06:07 UTC (19m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 06:25 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 8f85b031c125 · Lab 8f85b031c125 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 06:25 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T06:26:05+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"00e5eba","commit":"7a90f57","head_moved":"2026-11-01T06:22:36+00:00","last_fetch":"2026-11-01T06:25:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":186.3,"restarts":16,"service":"analyzer","state":"running","uptime_s":29991},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1173642},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.9,"restarts":51,"service":"dashboard","state":"running","uptime_s":30035},{"commit":null,"cpu_pct":5.45,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.4,"restarts":0,"service":"db","state":"running","uptime_s":1173642},{"commit":null,"cpu_pct":4.84,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":403.3,"restarts":12,"service":"harvester","state":"running","uptime_s":312},{"commit":null,"cpu_pct":0.77,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.2,"restarts":16,"service":"lab-api","state":"running","uptime_s":30075},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":145.6,"restarts":16,"service":"lab-sync","state":"running","uptime_s":30087},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":738.0,"restarts":16,"service":"research","state":"running","uptime_s":30057},{"commit":"efc9857b8379","cpu_pct":2.08,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.2,"restarts":0,"service":"trader","state":"running","uptime_s":493108}],"cron":{"lab_ops":{"at":"2026-11-01T06:25:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T06:25:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-11-01T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T06:25:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8f85b031c125","bundle_pending":null,"lab_bundle":"8f85b031c125","last_ok":"2026-11-01T06:25:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
