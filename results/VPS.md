# VPS · 2026-10-31 22:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 44m · restarts 16 · CPU 0.0% · mem 184 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 6h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 45m · restarts 51 · CPU 0.7% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 13d 6h · restarts 0 · CPU 47.2% · mem 40 MiB of 128 MiB (31%)
- **harvester** running · up 1h 24m · restarts 10 · CPU 12.3% · mem 397 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 46m · restarts 16 · CPU 0.7% · mem 66 MiB of 192 MiB (34%)
- **lab-sync** running · up 46m · restarts 16 · CPU 0.0% · mem 121 MiB of 384 MiB (31%)
- **research** running · up 45m · restarts 16 · CPU 0.0% · mem 376 MiB of 4096 MiB (9%)
- **trader** running (healthy) · up 5d 9h · restarts 0 · CPU 1.7% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.0 of 95.8 GB used

## Checkout
- main @ 8ed87a5 (code 00e5eba) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-31 22:50 UTC (0m ago) · HEAD last moved 10-31 22:36 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 10-31 22:50 UTC (1m ago), exit 0, 1.0 s
- lab_watchdog: last 10-31 22:50 UTC (1m ago), exit 0, 3.3 s
- trader_autodeploy: last 10-31 22:07 UTC (44m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 22:50 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader f25eb650a783 · Lab f25eb650a783 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 22:51 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T22:51:05+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"00e5eba","commit":"8ed87a5","head_moved":"2026-10-31T22:36:47+00:00","last_fetch":"2026-10-31T22:50:31+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":183.9,"restarts":16,"service":"analyzer","state":"running","uptime_s":2692},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1146342},{"commit":null,"cpu_pct":0.69,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.8,"restarts":51,"service":"dashboard","state":"running","uptime_s":2736},{"commit":null,"cpu_pct":47.25,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.0,"restarts":0,"service":"db","state":"running","uptime_s":1146342},{"commit":null,"cpu_pct":12.28,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":396.6,"restarts":10,"service":"harvester","state":"running","uptime_s":5057},{"commit":null,"cpu_pct":0.68,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.6,"restarts":16,"service":"lab-api","state":"running","uptime_s":2776},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":120.9,"restarts":16,"service":"lab-sync","state":"running","uptime_s":2787},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":375.6,"restarts":16,"service":"research","state":"running","uptime_s":2758},{"commit":"efc9857b8379","cpu_pct":1.71,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.5,"restarts":0,"service":"trader","state":"running","uptime_s":465808}],"cron":{"lab_ops":{"at":"2026-10-31T22:50:02+00:00","exit":0,"seconds":1.0},"lab_watchdog":{"at":"2026-10-31T22:50:04+00:00","exit":0,"seconds":3.3},"trader_autodeploy":{"at":"2026-10-31T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T22:51:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f25eb650a783","bundle_pending":null,"lab_bundle":"f25eb650a783","last_ok":"2026-10-31T22:50:29+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
