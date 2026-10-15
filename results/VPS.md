# VPS · 2026-10-15 13:43 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 16m · restarts 6 · CPU 0.0% · mem 47 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 4d 18h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 18h · restarts 0 · CPU 0.0% · mem 31 MiB of 320 MiB (10%)
- **harvester** running · up 1h 18m · restarts 1 · CPU 1.1% · mem 420 MiB of 1024 MiB (41%)
- **lab-api** running (healthy) · up 17m · restarts 6 · CPU 0.6% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 17m · restarts 6 · CPU 0.0% · mem 80 MiB of 256 MiB (31%)
- **research** running · up 15m · restarts 6 · CPU 105.6% · mem 1151 MiB of 5632 MiB (20%)
- **trader** running (healthy) · up 2h 24m · restarts 0 · CPU 0.3% · mem 96 MiB of 256 MiB (37%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ f738c54 (code b791ad8) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-15 13:42 UTC (0m ago) · HEAD last moved 10-15 13:41 UTC (1m ago)
- lock files: none

## Code each service runs
- analyzer b791ad8 · dashboard 7d3ab9f · lab-api b791ad8 · lab-sync b791ad8 · research b791ad8 · trader a21d698 · main's code b791ad8

## Cron
- lab_ops: last 10-15 13:42 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-15 13:40 UTC (3m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-15 13:07 UTC (36m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 13:42 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader fafa02bb248f · Lab fafa02bb248f · the same

## Research
- ON (default: default on) · queue 376 task(s), about 0.0 h · status 10-15 13:42 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T13:43:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"b791ad8","commit":"f738c54","head_moved":"2026-10-15T13:41:27+00:00","last_fetch":"2026-10-15T13:42:31+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b791ad8","dashboard":"7d3ab9f","lab-api":"b791ad8","lab-sync":"b791ad8","research":"b791ad8","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.4,"restarts":6,"service":"analyzer","state":"running","uptime_s":979},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":411912},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":30.7,"restarts":0,"service":"db","state":"running","uptime_s":325899},{"commit":null,"cpu_pct":1.15,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":420.5,"restarts":1,"service":"harvester","state":"running","uptime_s":4692},{"commit":null,"cpu_pct":0.57,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":6,"service":"lab-api","state":"running","uptime_s":1041},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":80.1,"restarts":6,"service":"lab-sync","state":"running","uptime_s":1052},{"commit":null,"cpu_pct":105.56,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1151.0,"restarts":6,"service":"research","state":"running","uptime_s":957},{"commit":"a21d6984b525","cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":95.8,"restarts":0,"service":"trader","state":"running","uptime_s":8693}],"cron":{"lab_ops":{"at":"2026-10-15T13:42:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-15T13:40:02+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-15T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":376,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T13:42:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"fafa02bb248f","bundle_pending":null,"lab_bundle":"fafa02bb248f","last_ok":"2026-10-15T13:42:29+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
