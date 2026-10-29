# VPS · 2026-10-29 14:49 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 16h 30m · restarts 15 · CPU 0.0% · mem 91 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 10d 22h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 16h 33m · restarts 50 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 10d 22h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 7m · restarts 5 · CPU 3.3% · mem 421 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 16h 34m · restarts 15 · CPU 0.3% · mem 62 MiB of 192 MiB (33%)
- **lab-sync** running · up 16h 34m · restarts 15 · CPU 0.0% · mem 158 MiB of 320 MiB (49%)
- **research** running · up 16h 33m · restarts 15 · CPU 100.6% · mem 805 MiB of 4096 MiB (20%)
- **trader** running (healthy) · up 3d 1h · restarts 0 · CPU 2.7% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.0 of 95.8 GB used

## Checkout
- main @ 41f6613 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-29 14:48 UTC (0m ago) · HEAD last moved 10-29 14:41 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 14:48 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-29 14:45 UTC (4m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-29 14:07 UTC (42m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 14:48 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader c561ddb608bc · Lab c561ddb608bc · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 14:48 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T14:49:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"41f6613","head_moved":"2026-10-29T14:41:16+00:00","last_fetch":"2026-10-29T14:48:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":90.6,"restarts":15,"service":"analyzer","state":"running","uptime_s":59452},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":944619},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":59628},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.3,"restarts":0,"service":"db","state":"running","uptime_s":944619},{"commit":null,"cpu_pct":3.29,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":421.1,"restarts":5,"service":"harvester","state":"running","uptime_s":447},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.5,"restarts":15,"service":"lab-api","state":"running","uptime_s":59667},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":157.6,"restarts":15,"service":"lab-sync","state":"running","uptime_s":59681},{"commit":null,"cpu_pct":100.59,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":805.3,"restarts":15,"service":"research","state":"running","uptime_s":59627},{"commit":"efc9857b8379","cpu_pct":2.68,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":194.6,"restarts":0,"service":"trader","state":"running","uptime_s":264085}],"cron":{"lab_ops":{"at":"2026-10-29T14:48:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-29T14:45:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-29T14:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T14:48:10+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c561ddb608bc","bundle_pending":null,"lab_bundle":"c561ddb608bc","last_ok":"2026-10-29T14:48:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
