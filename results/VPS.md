# VPS · 2026-10-29 15:11 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 16h 52m · restarts 15 · CPU 0.0% · mem 91 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 10d 22h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 16h 55m · restarts 50 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 10d 22h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 29m · restarts 5 · CPU 4.5% · mem 380 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 16h 56m · restarts 15 · CPU 0.5% · mem 62 MiB of 192 MiB (33%)
- **lab-sync** running · up 16h 56m · restarts 15 · CPU 0.0% · mem 161 MiB of 320 MiB (50%)
- **research** running · up 16h 55m · restarts 15 · CPU 94.5% · mem 605 MiB of 4096 MiB (15%)
- **trader** running (healthy) · up 3d 1h · restarts 0 · CPU 6.9% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.0 of 95.8 GB used

## Checkout
- main @ b183d01 (code 8e000b2) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-29 15:10 UTC (0m ago) · HEAD last moved 10-29 14:56 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 15:10 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-29 15:10 UTC (0m ago), exit 0, 2.4 s
- trader_autodeploy: last 10-29 15:07 UTC (4m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 15:10 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader c561ddb608bc · Lab c561ddb608bc · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 15:10 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T15:11:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"8e000b2","commit":"b183d01","head_moved":"2026-10-29T14:56:52+00:00","last_fetch":"2026-10-29T15:10:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":90.6,"restarts":15,"service":"analyzer","state":"running","uptime_s":60772},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":945940},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":60949},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.3,"restarts":0,"service":"db","state":"running","uptime_s":945940},{"commit":null,"cpu_pct":4.53,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":380.0,"restarts":5,"service":"harvester","state":"running","uptime_s":1767},{"commit":null,"cpu_pct":0.48,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.5,"restarts":15,"service":"lab-api","state":"running","uptime_s":60987},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":161.0,"restarts":15,"service":"lab-sync","state":"running","uptime_s":61002},{"commit":null,"cpu_pct":94.5,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":605.3,"restarts":15,"service":"research","state":"running","uptime_s":60948},{"commit":"efc9857b8379","cpu_pct":6.88,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":194.6,"restarts":0,"service":"trader","state":"running","uptime_s":265406}],"cron":{"lab_ops":{"at":"2026-10-29T15:10:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-29T15:10:04+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-10-29T15:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T15:10:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c561ddb608bc","bundle_pending":null,"lab_bundle":"c561ddb608bc","last_ok":"2026-10-29T15:10:48+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
