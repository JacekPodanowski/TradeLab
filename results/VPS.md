# VPS · 2026-11-04 04:55 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 12h · restarts 2 · CPU 0.0% · mem 229 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 16d 12h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 12h · restarts 53 · CPU 0.5% · mem 79 MiB of 256 MiB (31%)
- **db** running (healthy) · up 16d 12h · restarts 0 · CPU 0.0% · mem 40 MiB of 128 MiB (31%)
- **harvester** running · up 10h 9m · restarts 23 · CPU 3.9% · mem 573 MiB of 1152 MiB (50%)
- **lab-api** running (healthy) · up 2d 12h · restarts 2 · CPU 0.3% · mem 18 MiB of 192 MiB (9%)
- **lab-sync** running · up 2d 12h · restarts 2 · CPU 0.0% · mem 268 MiB of 512 MiB (52%)
- **research** running · up 2d 12h · restarts 2 · CPU 105.0% · mem 1348 MiB of 4096 MiB (33%)
- **trader** running (healthy) · up 2d 12h · restarts 0 · CPU 8.1% · mem 192 MiB of 512 MiB (38%)

## Disk
- data/: 6.68 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 48.1 of 95.8 GB used

## Checkout
- main @ 2f91351 (code 5dc714a) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 11-04 04:54 UTC (0m ago) · HEAD last moved 11-04 04:48 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 04:54 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-04 04:55 UTC (0m ago), exit 0, 1.3 s
- trader_autodeploy: last 11-04 04:07 UTC (48m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 04:54 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 18fb3113769f · Lab 18fb3113769f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-04 04:54 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-04T04:55:04+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"5dc714a","commit":"2f91351","head_moved":"2026-11-04T04:48:16+00:00","last_fetch":"2026-11-04T04:54:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":228.9,"restarts":2,"service":"analyzer","state":"running","uptime_s":216838},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1427381},{"commit":null,"cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":78.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":216856},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.9,"restarts":0,"service":"db","state":"running","uptime_s":1427381},{"commit":null,"cpu_pct":3.88,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":572.6,"restarts":23,"service":"harvester","state":"running","uptime_s":36554},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.1,"restarts":2,"service":"lab-api","state":"running","uptime_s":216890},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":268.1,"restarts":2,"service":"lab-sync","state":"running","uptime_s":216854},{"commit":null,"cpu_pct":104.95,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1347.6,"restarts":2,"service":"research","state":"running","uptime_s":216826},{"commit":"efc9857b8379","cpu_pct":8.11,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.3,"restarts":0,"service":"trader","state":"running","uptime_s":218047}],"cron":{"lab_ops":{"at":"2026-11-04T04:54:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-04T04:55:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-11-04T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.68,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":48.1},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T04:54:10+00:00"},"trader":{"broker_connected":true,"bundle_applied":"18fb3113769f","bundle_pending":null,"lab_bundle":"18fb3113769f","last_ok":"2026-11-04T04:54:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
