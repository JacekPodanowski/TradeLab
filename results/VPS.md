# VPS · 2026-11-06 00:21 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4d 7h · restarts 2 · CPU 0.0% · mem 271 MiB of 3008 MiB (9%)
- **autoheal** running (healthy) · up 18d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4d 7h · restarts 53 · CPU 0.6% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 18d 7h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 4h 4m · restarts 25 · CPU 89.9% · mem 489 MiB of 1152 MiB (42%)
- **lab-api** running (healthy) · up 4d 7h · restarts 2 · CPU 3.5% · mem 18 MiB of 192 MiB (9%)
- **lab-sync** running · up 4d 7h · restarts 2 · CPU 0.0% · mem 332 MiB of 512 MiB (65%)
- **research** running · up 4d 7h · restarts 2 · CPU 0.0% · mem 1483 MiB of 4096 MiB (36%)
- **trader** running (healthy) · up 4d 8h · restarts 0 · CPU 5.2% · mem 210 MiB of 512 MiB (41%)

## Disk
- data/: 6.75 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.7 of 95.8 GB used

## Checkout
- main @ 90c0d69 (code 5dc714a) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 11-06 00:20 UTC (0m ago) · HEAD last moved 11-06 00:14 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-06 00:20 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 11-06 00:20 UTC (0m ago), exit 0, 5.5 s
- trader_autodeploy: last 11-06 00:07 UTC (14m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-06 00:20 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 6e4a9c15fe28 · Lab 6e4a9c15fe28 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-06 00:20 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-05 20:16:36 UTC (1×): `2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so`
- tradelab-lab-sync: 2026-11-05 05:31:08 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-06T00:21:03+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"5dc714a","commit":"90c0d69","head_moved":"2026-11-06T00:14:31+00:00","last_fetch":"2026-11-06T00:20:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":270.7,"restarts":2,"service":"analyzer","state":"running","uptime_s":373197},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1583740},{"commit":null,"cpu_pct":0.59,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":17.6,"restarts":53,"service":"dashboard","state":"running","uptime_s":373215},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.2,"restarts":0,"service":"db","state":"running","uptime_s":1583740},{"commit":null,"cpu_pct":89.91,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":488.7,"restarts":25,"service":"harvester","state":"running","uptime_s":14666},{"commit":null,"cpu_pct":3.55,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.1,"restarts":2,"service":"lab-api","state":"running","uptime_s":373249},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":331.7,"restarts":2,"service":"lab-sync","state":"running","uptime_s":373213},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1482.8,"restarts":2,"service":"research","state":"running","uptime_s":373185},{"commit":"efc9857b8379","cpu_pct":5.22,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.5,"restarts":0,"service":"trader","state":"running","uptime_s":374406}],"cron":{"lab_ops":{"at":"2026-11-06T00:20:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-11-06T00:20:08+00:00","exit":0,"seconds":5.5},"trader_autodeploy":{"at":"2026-11-06T00:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.75,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.7},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-05 20:16:36","line":"2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-05 05:31:08","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-06T00:20:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"6e4a9c15fe28","bundle_pending":null,"lab_bundle":"6e4a9c15fe28","last_ok":"2026-11-06T00:20:49+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
