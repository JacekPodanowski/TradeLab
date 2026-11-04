# VPS · 2026-11-04 22:08 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 5h · restarts 2 · CPU 0.0% · mem 230 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3d 5h · restarts 53 · CPU 0.3% · mem 76 MiB of 256 MiB (30%)
- **db** running (healthy) · up 17d 5h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 2h 24m · restarts 24 · CPU 0.0% · mem 24 MiB of 1152 MiB (2%)
- **lab-api** running (healthy) · up 3d 5h · restarts 2 · CPU 0.3% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 3d 5h · restarts 2 · CPU 0.1% · mem 293 MiB of 512 MiB (57%)
- **research** running · up 3d 5h · restarts 2 · CPU 102.7% · mem 1109 MiB of 4096 MiB (27%)
- **trader** running (healthy) · up 3d 5h · restarts 0 · CPU 0.7% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 48.6 of 95.8 GB used

## Checkout
- main @ bd23550 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-04 22:07 UTC (0m ago) · HEAD last moved 11-04 22:02 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 22:07 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-04 22:05 UTC (3m ago), exit 0, 1.2 s
- trader_autodeploy: last 11-04 22:07 UTC (1m ago), exit 0, 0.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 22:07 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 981b8f4cdb1f · Lab 981b8f4cdb1f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-04 22:06 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-04T22:08:05+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"bd23550","head_moved":"2026-11-04T22:02:12+00:00","last_fetch":"2026-11-04T22:07:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":230.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":278818},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1489362},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":76.0,"restarts":53,"service":"dashboard","state":"running","uptime_s":278837},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.0,"restarts":0,"service":"db","state":"running","uptime_s":1489362},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":24.0,"restarts":24,"service":"harvester","state":"running","uptime_s":8689},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":13.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":278871},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":292.7,"restarts":2,"service":"lab-sync","state":"running","uptime_s":278835},{"commit":null,"cpu_pct":102.74,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1109.0,"restarts":2,"service":"research","state":"running","uptime_s":278806},{"commit":"efc9857b8379","cpu_pct":0.7,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.5,"restarts":0,"service":"trader","state":"running","uptime_s":280028}],"cron":{"lab_ops":{"at":"2026-11-04T22:07:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-04T22:05:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-11-04T22:07:02+00:00","exit":0,"seconds":0.1}},"disk":{"data_gb":6.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":48.6},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T22:06:27+00:00"},"trader":{"broker_connected":true,"bundle_applied":"981b8f4cdb1f","bundle_pending":null,"lab_bundle":"981b8f4cdb1f","last_ok":"2026-11-04T22:07:25+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
