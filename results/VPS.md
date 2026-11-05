# VPS · 2026-11-05 23:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4d 6h · restarts 2 · CPU 0.0% · mem 269 MiB of 3008 MiB (9%)
- **autoheal** running (healthy) · up 18d 7h · restarts 0 · CPU 2.7% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 4d 6h · restarts 53 · CPU 0.5% · mem 14 MiB of 256 MiB (5%)
- **db** running (healthy) · up 18d 7h · restarts 0 · CPU 0.0% · mem 40 MiB of 128 MiB (31%)
- **harvester** running · up 3h 9m · restarts 25 · CPU 12.3% · mem 512 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 4d 6h · restarts 2 · CPU 0.2% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 4d 6h · restarts 2 · CPU 0.0% · mem 330 MiB of 512 MiB (65%)
- **research** running · up 4d 6h · restarts 2 · CPU 105.3% · mem 1492 MiB of 4096 MiB (36%)
- **trader** running (healthy) · up 4d 7h · restarts 0 · CPU 5.3% · mem 219 MiB of 512 MiB (43%)

## Disk
- data/: 6.75 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.8 of 95.8 GB used

## Checkout
- main @ 54f07a4 (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-05 23:25 UTC (0m ago) · HEAD last moved 11-05 23:12 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 23:25 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-05 23:25 UTC (1m ago), exit 0, 2.1 s
- trader_autodeploy: last 11-05 23:07 UTC (18m ago), exit 0, 4.2 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 23:25 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 675a405be03f · Lab 675a405be03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 23:24 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-05 20:16:36 UTC (1×): `2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so`
- tradelab-lab-sync: 2026-11-05 05:31:08 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-05T23:26:04+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"54f07a4","head_moved":"2026-11-05T23:12:44+00:00","last_fetch":"2026-11-05T23:25:37+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":269.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":369897},{"commit":null,"cpu_pct":2.68,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1580441},{"commit":null,"cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":13.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":369916},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.0,"restarts":0,"service":"db","state":"running","uptime_s":1580441},{"commit":null,"cpu_pct":12.31,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":512.1,"restarts":25,"service":"harvester","state":"running","uptime_s":11367},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":13.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":369950},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":330.5,"restarts":2,"service":"lab-sync","state":"running","uptime_s":369914},{"commit":null,"cpu_pct":105.31,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1492.0,"restarts":2,"service":"research","state":"running","uptime_s":369886},{"commit":"efc9857b8379","cpu_pct":5.33,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":219.3,"restarts":0,"service":"trader","state":"running","uptime_s":371107}],"cron":{"lab_ops":{"at":"2026-11-05T23:25:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-05T23:25:03+00:00","exit":0,"seconds":2.1},"trader_autodeploy":{"at":"2026-11-05T23:07:06+00:00","exit":0,"seconds":4.2}},"disk":{"data_gb":6.75,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.8},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-05 20:16:36","line":"2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-05 05:31:08","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T23:24:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"675a405be03f","bundle_pending":null,"lab_bundle":"675a405be03f","last_ok":"2026-11-05T23:25:34+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
