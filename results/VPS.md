# VPS · 2026-11-05 18:40 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4d 1h · restarts 2 · CPU 0.0% · mem 249 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 18d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 4d 1h · restarts 53 · CPU 1.4% · mem 14 MiB of 256 MiB (5%)
- **db** running (healthy) · up 18d 2h · restarts 0 · CPU 0.0% · mem 40 MiB of 128 MiB (31%)
- **harvester** running · up 22h 56m · restarts 24 · CPU 28.1% · mem 536 MiB of 1152 MiB (47%)
- **lab-api** running (healthy) · up 4d 1h · restarts 2 · CPU 0.7% · mem 18 MiB of 192 MiB (9%)
- **lab-sync** running · up 4d 1h · restarts 2 · CPU 0.0% · mem 318 MiB of 512 MiB (62%)
- **research** running · up 4d 1h · restarts 2 · CPU 106.8% · mem 1486 MiB of 4096 MiB (36%)
- **trader** running (healthy) · up 4d 2h · restarts 0 · CPU 10.6% · mem 214 MiB of 512 MiB (42%)

## Disk
- data/: 6.75 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.6 of 95.8 GB used

## Checkout
- main @ a4baf54 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-05 18:39 UTC (0m ago) · HEAD last moved 11-05 18:33 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 18:39 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 11-05 18:40 UTC (-1m ago), exit 0, 4.2 s
- trader_autodeploy: last 11-05 18:07 UTC (33m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 18:39 UTC (1m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 675a405be03f · Lab 675a405be03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 18:37 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`
- tradelab-lab-sync: 2026-11-05 05:31:08 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-05T18:40:07+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"a4baf54","head_moved":"2026-11-05T18:33:51+00:00","last_fetch":"2026-11-05T18:39:14+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":249.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":352741},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":1563284},{"commit":null,"cpu_pct":1.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":13.7,"restarts":53,"service":"dashboard","state":"running","uptime_s":352760},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.9,"restarts":0,"service":"db","state":"running","uptime_s":1563284},{"commit":null,"cpu_pct":28.14,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":536.2,"restarts":24,"service":"harvester","state":"running","uptime_s":82612},{"commit":null,"cpu_pct":0.7,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.0,"restarts":2,"service":"lab-api","state":"running","uptime_s":352793},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":318.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":352757},{"commit":null,"cpu_pct":106.85,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1485.8,"restarts":2,"service":"research","state":"running","uptime_s":352729},{"commit":"efc9857b8379","cpu_pct":10.64,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":214.1,"restarts":0,"service":"trader","state":"running","uptime_s":353950}],"cron":{"lab_ops":{"at":"2026-11-05T18:39:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-11-05T18:40:08+00:00","exit":0,"seconds":4.2},"trader_autodeploy":{"at":"2026-11-05T18:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.75,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.6},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-05 05:31:08","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T18:37:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"675a405be03f","bundle_pending":null,"lab_bundle":"675a405be03f","last_ok":"2026-11-05T18:39:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
