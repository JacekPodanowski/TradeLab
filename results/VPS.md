# VPS · 2026-11-01 00:52 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 45m · restarts 16 · CPU 0.0% · mem 184 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 46m · restarts 51 · CPU 0.6% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 13d 8h · restarts 0 · CPU 0.2% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 1h 54m · restarts 11 · CPU 7.0% · mem 513 MiB of 1152 MiB (45%)
- **lab-api** running (healthy) · up 2h 47m · restarts 16 · CPU 0.3% · mem 68 MiB of 192 MiB (35%)
- **lab-sync** running · up 2h 47m · restarts 16 · CPU 0.1% · mem 132 MiB of 384 MiB (34%)
- **research** running · up 2h 46m · restarts 16 · CPU 0.1% · mem 483 MiB of 4096 MiB (12%)
- **trader** running (healthy) · up 5d 11h · restarts 0 · CPU 3.1% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.0 of 95.8 GB used

## Checkout
- main @ 5e95981 (code 00e5eba) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-01 00:51 UTC (0m ago) · HEAD last moved 11-01 00:43 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 00:51 UTC (0m ago), exit 0, 1.7 s
- lab_watchdog: last 11-01 00:50 UTC (1m ago), exit 0, 2.2 s
- trader_autodeploy: last 11-01 00:07 UTC (45m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 00:51 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 63b3d8d10f2a · Lab 63b3d8d10f2a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 00:51 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T00:52:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"00e5eba","commit":"5e95981","head_moved":"2026-11-01T00:43:27+00:00","last_fetch":"2026-11-01T00:51:50+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":184.1,"restarts":16,"service":"analyzer","state":"running","uptime_s":9948},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1153598},{"commit":null,"cpu_pct":0.57,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.9,"restarts":51,"service":"dashboard","state":"running","uptime_s":9992},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.1,"restarts":0,"service":"db","state":"running","uptime_s":1153598},{"commit":null,"cpu_pct":7.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":512.7,"restarts":11,"service":"harvester","state":"running","uptime_s":6885},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":67.8,"restarts":16,"service":"lab-api","state":"running","uptime_s":10032},{"commit":null,"cpu_pct":0.07,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":132.2,"restarts":16,"service":"lab-sync","state":"running","uptime_s":10043},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":482.7,"restarts":16,"service":"research","state":"running","uptime_s":10014},{"commit":"efc9857b8379","cpu_pct":3.1,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.3,"restarts":0,"service":"trader","state":"running","uptime_s":473064}],"cron":{"lab_ops":{"at":"2026-11-01T00:51:03+00:00","exit":0,"seconds":1.7},"lab_watchdog":{"at":"2026-11-01T00:50:04+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-11-01T00:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T00:51:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"63b3d8d10f2a","bundle_pending":null,"lab_bundle":"63b3d8d10f2a","last_ok":"2026-11-01T00:51:48+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
