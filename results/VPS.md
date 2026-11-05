# VPS · 2026-11-05 12:15 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 19h · restarts 2 · CPU 0.0% · mem 251 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 19h · restarts 0 · CPU 5.4% · mem 7 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 3d 19h · restarts 53 · CPU 0.4% · mem 14 MiB of 256 MiB (5%)
- **db** running (healthy) · up 17d 19h · restarts 0 · CPU 9.3% · mem 40 MiB of 128 MiB (31%)
- **harvester** running · up 16h 31m · restarts 24 · CPU 15.3% · mem 450 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 3d 19h · restarts 2 · CPU 0.5% · mem 14 MiB of 192 MiB (7%)
- **lab-sync** running · up 3d 19h · restarts 2 · CPU 0.0% · mem 297 MiB of 512 MiB (58%)
- **research** running · up 3d 19h · restarts 2 · CPU 106.9% · mem 1492 MiB of 4096 MiB (36%)
- **trader** running (healthy) · up 3d 19h · restarts 0 · CPU 5.0% · mem 216 MiB of 512 MiB (42%)

## Disk
- data/: 6.75 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.4 of 95.8 GB used

## Checkout
- main @ 6c65583 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-05 12:14 UTC (0m ago) · HEAD last moved 11-05 12:02 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 12:14 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-05 12:15 UTC (0m ago), exit 0, 3.6 s
- trader_autodeploy: last 11-05 12:07 UTC (8m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 12:14 UTC (1m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 675a405be03f · Lab 675a405be03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 12:14 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`
- tradelab-lab-sync: 2026-11-05 05:31:08 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-05T12:15:08+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"6c65583","head_moved":"2026-11-05T12:02:26+00:00","last_fetch":"2026-11-05T12:14:11+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":250.9,"restarts":2,"service":"analyzer","state":"running","uptime_s":329641},{"commit":null,"cpu_pct":5.37,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":1540184},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":13.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":329660},{"commit":null,"cpu_pct":9.29,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.0,"restarts":0,"service":"db","state":"running","uptime_s":1540184},{"commit":null,"cpu_pct":15.34,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":450.3,"restarts":24,"service":"harvester","state":"running","uptime_s":59512},{"commit":null,"cpu_pct":0.48,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.1,"restarts":2,"service":"lab-api","state":"running","uptime_s":329693},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":296.6,"restarts":2,"service":"lab-sync","state":"running","uptime_s":329657},{"commit":null,"cpu_pct":106.86,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1492.0,"restarts":2,"service":"research","state":"running","uptime_s":329629},{"commit":"efc9857b8379","cpu_pct":4.96,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":216.5,"restarts":0,"service":"trader","state":"running","uptime_s":330850}],"cron":{"lab_ops":{"at":"2026-11-05T12:14:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-05T12:15:06+00:00","exit":0,"seconds":3.6},"trader_autodeploy":{"at":"2026-11-05T12:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.75,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.4},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-05 05:31:08","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T12:14:24+00:00"},"trader":{"broker_connected":true,"bundle_applied":"675a405be03f","bundle_pending":null,"lab_bundle":"675a405be03f","last_ok":"2026-11-05T12:14:08+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
