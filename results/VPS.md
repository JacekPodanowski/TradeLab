# VPS · 2026-11-04 09:41 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 16h · restarts 2 · CPU 0.0% · mem 228 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 16d 17h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 17h · restarts 53 · CPU 0.3% · mem 80 MiB of 256 MiB (31%)
- **db** running (healthy) · up 16d 17h · restarts 0 · CPU 0.0% · mem 40 MiB of 128 MiB (32%)
- **harvester** running · up 14h 55m · restarts 23 · CPU 4.9% · mem 505 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 2d 17h · restarts 2 · CPU 0.8% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 2d 17h · restarts 2 · CPU 0.1% · mem 256 MiB of 512 MiB (50%)
- **research** running · up 2d 16h · restarts 2 · CPU 0.0% · mem 1075 MiB of 4096 MiB (26%)
- **trader** running (healthy) · up 2d 17h · restarts 0 · CPU 5.6% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 48.2 of 95.8 GB used

## Checkout
- main @ a6ee31a (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-04 09:40 UTC (0m ago) · HEAD last moved 11-04 09:31 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 09:40 UTC (0m ago), exit 0, 6.1 s
- lab_watchdog: last 11-04 09:40 UTC (0m ago), exit 0, 7.0 s
- trader_autodeploy: last 11-04 09:07 UTC (33m ago), exit 0, 5.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 09:40 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 981b8f4cdb1f · Lab 981b8f4cdb1f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-04 09:40 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-04T09:41:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"a6ee31a","head_moved":"2026-11-04T09:31:44+00:00","last_fetch":"2026-11-04T09:40:11+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":228.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":233995},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1444539},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":79.7,"restarts":53,"service":"dashboard","state":"running","uptime_s":234014},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.5,"restarts":0,"service":"db","state":"running","uptime_s":1444539},{"commit":null,"cpu_pct":4.91,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":505.0,"restarts":23,"service":"harvester","state":"running","uptime_s":53712},{"commit":null,"cpu_pct":0.85,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":13.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":234048},{"commit":null,"cpu_pct":0.07,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":255.7,"restarts":2,"service":"lab-sync","state":"running","uptime_s":234012},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1075.2,"restarts":2,"service":"research","state":"running","uptime_s":233984},{"commit":"efc9857b8379","cpu_pct":5.59,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.6,"restarts":0,"service":"trader","state":"running","uptime_s":235205}],"cron":{"lab_ops":{"at":"2026-11-04T09:40:07+00:00","exit":0,"seconds":6.1},"lab_watchdog":{"at":"2026-11-04T09:40:08+00:00","exit":0,"seconds":7.0},"trader_autodeploy":{"at":"2026-11-04T09:07:07+00:00","exit":0,"seconds":5.9}},"disk":{"data_gb":6.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":48.2},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T09:40:37+00:00"},"trader":{"broker_connected":true,"bundle_applied":"981b8f4cdb1f","bundle_pending":null,"lab_bundle":"981b8f4cdb1f","last_ok":"2026-11-04T09:40:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
