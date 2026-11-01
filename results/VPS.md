# VPS · 2026-11-01 13:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 15h 44m · restarts 16 · CPU 0.0% · mem 189 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 21h · restarts 0 · CPU 2.5% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 15h 45m · restarts 51 · CPU 81.8% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 13d 21h · restarts 0 · CPU 0.0% · mem 32 MiB of 128 MiB (25%)
- **harvester** running · up 43m · restarts 17 · CPU 16.3% · mem 391 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 15h 46m · restarts 16 · CPU 62.0% · mem 75 MiB of 192 MiB (39%)
- **lab-sync** running · up 15h 46m · restarts 16 · CPU 0.0% · mem 153 MiB of 512 MiB (30%)
- **research** running · up 15h 45m · restarts 16 · CPU 0.0% · mem 885 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 6d 0h · restarts 0 · CPU 0.8% · mem 214 MiB of 512 MiB (42%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.4 of 95.8 GB used

## Checkout
- main @ 16578d9 (code 00e5eba) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-01 13:50 UTC (0m ago) · HEAD last moved 11-01 13:37 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 13:50 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 13:50 UTC (0m ago), exit 0, 1.0 s
- trader_autodeploy: last 11-01 13:07 UTC (44m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 13:50 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 13:50 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T13:51:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"00e5eba","commit":"16578d9","head_moved":"2026-11-01T13:37:36+00:00","last_fetch":"2026-11-01T13:50:10+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":189.4,"restarts":16,"service":"analyzer","state":"running","uptime_s":56689},{"commit":null,"cpu_pct":2.54,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1200339},{"commit":null,"cpu_pct":81.75,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.0,"restarts":51,"service":"dashboard","state":"running","uptime_s":56733},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.9,"restarts":0,"service":"db","state":"running","uptime_s":1200339},{"commit":null,"cpu_pct":16.34,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":390.6,"restarts":17,"service":"harvester","state":"running","uptime_s":2612},{"commit":null,"cpu_pct":61.99,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":74.9,"restarts":16,"service":"lab-api","state":"running","uptime_s":56773},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":153.2,"restarts":16,"service":"lab-sync","state":"running","uptime_s":56784},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":884.7,"restarts":16,"service":"research","state":"running","uptime_s":56755},{"commit":"efc9857b8379","cpu_pct":0.81,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":214.3,"restarts":0,"service":"trader","state":"running","uptime_s":519805}],"cron":{"lab_ops":{"at":"2026-11-01T13:50:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T13:50:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-11-01T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T13:50:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T13:50:08+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
