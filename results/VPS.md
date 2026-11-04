# VPS · 2026-11-04 23:25 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 6h · restarts 2 · CPU 0.0% · mem 252 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 6h · restarts 0 · CPU 5.7% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3d 6h · restarts 53 · CPU 0.2% · mem 77 MiB of 256 MiB (30%)
- **db** running (healthy) · up 17d 6h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 3h 41m · restarts 24 · CPU 300.4% · mem 253 MiB of 1152 MiB (22%)
- **lab-api** running (healthy) · up 3d 6h · restarts 2 · CPU 0.4% · mem 16 MiB of 192 MiB (9%)
- **lab-sync** running · up 3d 6h · restarts 2 · CPU 0.0% · mem 298 MiB of 512 MiB (58%)
- **research** running · up 3d 6h · restarts 2 · CPU 0.0% · mem 1112 MiB of 4096 MiB (27%)
- **trader** running (healthy) · up 3d 7h · restarts 0 · CPU 42.0% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 48.6 of 95.8 GB used

## Checkout
- main @ 4a87d75 (code 5dc714a) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 11-04 23:24 UTC (0m ago) · HEAD last moved 11-04 23:19 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 23:24 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-04 23:25 UTC (0m ago), exit 0, 2.0 s
- trader_autodeploy: last 11-04 23:07 UTC (17m ago), exit 0, 8.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 23:23 UTC (1m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 981b8f4cdb1f · Lab 981b8f4cdb1f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-04 23:24 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-04T23:25:04+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"5dc714a","commit":"4a87d75","head_moved":"2026-11-04T23:19:35+00:00","last_fetch":"2026-11-04T23:24:10+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":252.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":283437},{"commit":null,"cpu_pct":5.67,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1493980},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":77.0,"restarts":53,"service":"dashboard","state":"running","uptime_s":283456},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.0,"restarts":0,"service":"db","state":"running","uptime_s":1493980},{"commit":null,"cpu_pct":300.38,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":253.4,"restarts":24,"service":"harvester","state":"running","uptime_s":13308},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":16.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":283489},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":297.9,"restarts":2,"service":"lab-sync","state":"running","uptime_s":283453},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1112.1,"restarts":2,"service":"research","state":"running","uptime_s":283425},{"commit":"efc9857b8379","cpu_pct":42.04,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":194.9,"restarts":0,"service":"trader","state":"running","uptime_s":284646}],"cron":{"lab_ops":{"at":"2026-11-04T23:24:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-04T23:25:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-11-04T23:07:11+00:00","exit":0,"seconds":8.9}},"disk":{"data_gb":6.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":48.6},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T23:24:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"981b8f4cdb1f","bundle_pending":null,"lab_bundle":"981b8f4cdb1f","last_ok":"2026-11-04T23:23:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
