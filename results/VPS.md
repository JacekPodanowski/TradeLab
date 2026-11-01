# VPS · 2026-11-01 00:41 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 34m · restarts 16 · CPU 0.0% · mem 184 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 35m · restarts 51 · CPU 0.2% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 13d 8h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 1h 43m · restarts 11 · CPU 2.7% · mem 513 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 2h 36m · restarts 16 · CPU 0.2% · mem 68 MiB of 192 MiB (35%)
- **lab-sync** running · up 2h 36m · restarts 16 · CPU 0.0% · mem 131 MiB of 384 MiB (34%)
- **research** running · up 2h 35m · restarts 16 · CPU 108.2% · mem 960 MiB of 4096 MiB (23%)
- **trader** running (healthy) · up 5d 11h · restarts 0 · CPU 0.5% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.0 of 95.8 GB used

## Checkout
- main @ 2c306c6 (code 00e5eba) · behind main 0 (as of the last fetch) · 13 changed tracked file(s)
- last fetch 11-01 00:40 UTC (0m ago) · HEAD last moved 11-01 00:27 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 00:40 UTC (0m ago), exit 0, 5.0 s
- lab_watchdog: last 11-01 00:40 UTC (0m ago), exit 0, 4.8 s
- trader_autodeploy: last 11-01 00:07 UTC (34m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 00:40 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 63b3d8d10f2a · Lab 63b3d8d10f2a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 00:38 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T00:41:01+00:00","checkout":{"behind":0,"branch":"main","changed":13,"code_commit":"00e5eba","commit":"2c306c6","head_moved":"2026-11-01T00:27:34+00:00","last_fetch":"2026-11-01T00:40:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":184.1,"restarts":16,"service":"analyzer","state":"running","uptime_s":9287},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1152938},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.9,"restarts":51,"service":"dashboard","state":"running","uptime_s":9331},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.1,"restarts":0,"service":"db","state":"running","uptime_s":1152938},{"commit":null,"cpu_pct":2.74,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":512.6,"restarts":11,"service":"harvester","state":"running","uptime_s":6225},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":67.8,"restarts":16,"service":"lab-api","state":"running","uptime_s":9371},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":130.7,"restarts":16,"service":"lab-sync","state":"running","uptime_s":9383},{"commit":null,"cpu_pct":108.23,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":960.3,"restarts":16,"service":"research","state":"running","uptime_s":9353},{"commit":"efc9857b8379","cpu_pct":0.46,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.3,"restarts":0,"service":"trader","state":"running","uptime_s":472404}],"cron":{"lab_ops":{"at":"2026-11-01T00:40:07+00:00","exit":0,"seconds":5.0},"lab_watchdog":{"at":"2026-11-01T00:40:07+00:00","exit":0,"seconds":4.8},"trader_autodeploy":{"at":"2026-11-01T00:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T00:38:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"63b3d8d10f2a","bundle_pending":null,"lab_bundle":"63b3d8d10f2a","last_ok":"2026-11-01T00:40:14+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
