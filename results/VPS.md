# VPS · 2026-11-05 03:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 10h · restarts 2 · CPU 0.0% · mem 250 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 10h · restarts 0 · CPU 4.1% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3d 10h · restarts 53 · CPU 0.5% · mem 40 MiB of 256 MiB (16%)
- **db** running (healthy) · up 17d 10h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 7h 21m · restarts 24 · CPU 11.2% · mem 573 MiB of 1152 MiB (50%)
- **lab-api** running (healthy) · up 3d 10h · restarts 2 · CPU 0.3% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 3d 10h · restarts 2 · CPU 0.0% · mem 306 MiB of 512 MiB (60%)
- **research** running · up 3d 10h · restarts 2 · CPU 380.2% · mem 1784 MiB of 4096 MiB (44%)
- **trader** running (healthy) · up 3d 10h · restarts 0 · CPU 99.6% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.7 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.5 of 95.8 GB used

## Checkout
- main @ b60dd54 (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-05 03:04 UTC (0m ago) · HEAD last moved 11-05 02:59 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 03:04 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 11-05 03:05 UTC (0m ago), exit 0, 1.8 s
- trader_autodeploy: last 11-05 02:07 UTC (58m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 03:04 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 958196f06c13 · Lab 958196f06c13 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 03:02 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`

```json vps-facts
{"at":"2026-11-05T03:05:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"b60dd54","head_moved":"2026-11-05T02:59:36+00:00","last_fetch":"2026-11-05T03:04:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":250.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":296637},{"commit":null,"cpu_pct":4.12,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1507180},{"commit":null,"cpu_pct":0.53,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":40.4,"restarts":53,"service":"dashboard","state":"running","uptime_s":296656},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.3,"restarts":0,"service":"db","state":"running","uptime_s":1507180},{"commit":null,"cpu_pct":11.15,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":572.6,"restarts":24,"service":"harvester","state":"running","uptime_s":26508},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":13.0,"restarts":2,"service":"lab-api","state":"running","uptime_s":296689},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":306.5,"restarts":2,"service":"lab-sync","state":"running","uptime_s":296653},{"commit":null,"cpu_pct":380.19,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1783.8,"restarts":2,"service":"research","state":"running","uptime_s":296625},{"commit":"efc9857b8379","cpu_pct":99.61,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.7,"restarts":0,"service":"trader","state":"running","uptime_s":297846}],"cron":{"lab_ops":{"at":"2026-11-05T03:04:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-11-05T03:05:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-11-05T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.7,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.5},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T03:02:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"958196f06c13","bundle_pending":null,"lab_bundle":"958196f06c13","last_ok":"2026-11-05T03:04:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
