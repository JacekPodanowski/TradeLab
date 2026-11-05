# VPS · 2026-11-05 19:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4d 3h · restarts 2 · CPU 0.0% · mem 252 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 18d 3h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 4d 3h · restarts 53 · CPU 1.4% · mem 21 MiB of 256 MiB (8%)
- **db** running (healthy) · up 18d 3h · restarts 0 · CPU 0.0% · mem 40 MiB of 128 MiB (31%)
- **harvester** running · up 1d 0h · restarts 24 · CPU 2.9% · mem 513 MiB of 1152 MiB (45%)
- **lab-api** running (healthy) · up 4d 3h · restarts 2 · CPU 0.4% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 4d 3h · restarts 2 · CPU 0.0% · mem 324 MiB of 512 MiB (63%)
- **research** running · up 4d 3h · restarts 2 · CPU 0.0% · mem 1490 MiB of 4096 MiB (36%)
- **trader** running (healthy) · up 4d 3h · restarts 0 · CPU 3.3% · mem 214 MiB of 512 MiB (42%)

## Disk
- data/: 6.75 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.7 of 95.8 GB used

## Checkout
- main @ 61046a6 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-05 19:56 UTC (0m ago) · HEAD last moved 11-05 19:50 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 19:56 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-05 19:55 UTC (2m ago), exit 0, 1.6 s
- trader_autodeploy: last 11-05 19:07 UTC (50m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 19:56 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 675a405be03f · Lab 675a405be03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 19:57 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-lab-sync: 2026-11-05 05:31:08 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-05T19:57:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"61046a6","head_moved":"2026-11-05T19:50:09+00:00","last_fetch":"2026-11-05T19:56:31+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":252.3,"restarts":2,"service":"analyzer","state":"running","uptime_s":357357},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1567900},{"commit":null,"cpu_pct":1.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":357376},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.1,"restarts":0,"service":"db","state":"running","uptime_s":1567900},{"commit":null,"cpu_pct":2.91,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":513.0,"restarts":24,"service":"harvester","state":"running","uptime_s":87228},{"commit":null,"cpu_pct":0.44,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.8,"restarts":2,"service":"lab-api","state":"running","uptime_s":357409},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":323.8,"restarts":2,"service":"lab-sync","state":"running","uptime_s":357373},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1489.9,"restarts":2,"service":"research","state":"running","uptime_s":357345},{"commit":"efc9857b8379","cpu_pct":3.33,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":214.3,"restarts":0,"service":"trader","state":"running","uptime_s":358566}],"cron":{"lab_ops":{"at":"2026-11-05T19:56:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-05T19:55:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-11-05T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.75,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.7},"errors":{"tradelab-lab-sync":{"count":1,"last":"2026-11-05 05:31:08","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T19:57:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"675a405be03f","bundle_pending":null,"lab_bundle":"675a405be03f","last_ok":"2026-11-05T19:56:28+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
