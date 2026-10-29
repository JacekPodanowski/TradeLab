# VPS · 2026-10-29 17:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 19h 26m · restarts 15 · CPU 0.0% · mem 98 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 11d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 19h 29m · restarts 50 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 11d 1h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (33%)
- **harvester** running · up 3m · restarts 7 · CPU 6.3% · mem 404 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 19h 30m · restarts 15 · CPU 0.8% · mem 69 MiB of 192 MiB (36%)
- **lab-sync** running · up 19h 30m · restarts 15 · CPU 0.0% · mem 161 MiB of 320 MiB (50%)
- **research** running · up 19h 29m · restarts 15 · CPU 0.0% · mem 631 MiB of 4096 MiB (15%)
- **trader** running (healthy) · up 3d 4h · restarts 0 · CPU 11.2% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.0 of 95.8 GB used

## Checkout
- main @ a0c2ec6 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-29 17:44 UTC (0m ago) · HEAD last moved 10-29 17:33 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 17:44 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-29 17:45 UTC (0m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-29 17:07 UTC (37m ago), exit 0, 4.2 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 17:44 UTC (0m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader c561ddb608bc · Lab c561ddb608bc · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 17:45 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T17:45:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"a0c2ec6","head_moved":"2026-10-29T17:33:18+00:00","last_fetch":"2026-10-29T17:44:47+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":97.8,"restarts":15,"service":"analyzer","state":"running","uptime_s":70012},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":955180},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":70188},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.8,"restarts":0,"service":"db","state":"running","uptime_s":955180},{"commit":null,"cpu_pct":6.27,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":404.1,"restarts":7,"service":"harvester","state":"running","uptime_s":180},{"commit":null,"cpu_pct":0.76,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":68.7,"restarts":15,"service":"lab-api","state":"running","uptime_s":70227},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":160.9,"restarts":15,"service":"lab-sync","state":"running","uptime_s":70241},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":630.7,"restarts":15,"service":"research","state":"running","uptime_s":70187},{"commit":"efc9857b8379","cpu_pct":11.23,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.7,"restarts":0,"service":"trader","state":"running","uptime_s":274646}],"cron":{"lab_ops":{"at":"2026-10-29T17:44:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-29T17:45:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-29T17:07:06+00:00","exit":0,"seconds":4.2}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T17:45:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c561ddb608bc","bundle_pending":null,"lab_bundle":"c561ddb608bc","last_ok":"2026-10-29T17:44:45+00:00","mode":"<hidden>","online":true,"orders":0,"positions":16,"role":"primary"}}
```
