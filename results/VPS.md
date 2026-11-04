# VPS · 2026-11-04 02:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 9h · restarts 2 · CPU 0.0% · mem 227 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 16d 9h · restarts 0 · CPU 6.9% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 9h · restarts 53 · CPU 0.8% · mem 92 MiB of 256 MiB (36%)
- **db** running (healthy) · up 16d 9h · restarts 0 · CPU 0.1% · mem 39 MiB of 128 MiB (31%)
- **harvester** running · up 7h 24m · restarts 23 · CPU 4.3% · mem 463 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 2d 9h · restarts 2 · CPU 0.8% · mem 19 MiB of 192 MiB (10%)
- **lab-sync** running · up 2d 9h · restarts 2 · CPU 0.1% · mem 265 MiB of 512 MiB (52%)
- **research** running · up 2d 9h · restarts 2 · CPU 111.9% · mem 1847 MiB of 4096 MiB (45%)
- **trader** running (healthy) · up 2d 9h · restarts 0 · CPU 24.1% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.61 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 46.9 of 95.8 GB used

## Checkout
- main @ 6cabbd9 (code 5dc714a) · behind main 0 (as of the last fetch) · 12 changed tracked file(s)
- last fetch 11-04 02:09 UTC (0m ago) · HEAD last moved 11-04 01:55 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 02:09 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-04 02:10 UTC (0m ago), exit 0, 3.3 s
- trader_autodeploy: last 11-04 02:07 UTC (3m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 02:09 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 566703d4a595 · Lab 566703d4a595 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-04 02:09 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`

```json vps-facts
{"at":"2026-11-04T02:10:05+00:00","checkout":{"behind":0,"branch":"main","changed":12,"code_commit":"5dc714a","commit":"6cabbd9","head_moved":"2026-11-04T01:55:09+00:00","last_fetch":"2026-11-04T02:09:51+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":227.3,"restarts":2,"service":"analyzer","state":"running","uptime_s":206939},{"commit":null,"cpu_pct":6.9,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1417482},{"commit":null,"cpu_pct":0.79,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":92.0,"restarts":53,"service":"dashboard","state":"running","uptime_s":206958},{"commit":null,"cpu_pct":0.11,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.1,"restarts":0,"service":"db","state":"running","uptime_s":1417482},{"commit":null,"cpu_pct":4.33,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":463.2,"restarts":23,"service":"harvester","state":"running","uptime_s":26655},{"commit":null,"cpu_pct":0.82,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.1,"restarts":2,"service":"lab-api","state":"running","uptime_s":206991},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":265.0,"restarts":2,"service":"lab-sync","state":"running","uptime_s":206955},{"commit":null,"cpu_pct":111.86,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1847.3,"restarts":2,"service":"research","state":"running","uptime_s":206927},{"commit":"efc9857b8379","cpu_pct":24.15,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.7,"restarts":0,"service":"trader","state":"running","uptime_s":208148}],"cron":{"lab_ops":{"at":"2026-11-04T02:09:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-04T02:10:05+00:00","exit":0,"seconds":3.3},"trader_autodeploy":{"at":"2026-11-04T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.61,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":46.9},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T02:09:08+00:00"},"trader":{"broker_connected":true,"bundle_applied":"566703d4a595","bundle_pending":null,"lab_bundle":"566703d4a595","last_ok":"2026-11-04T02:09:49+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
