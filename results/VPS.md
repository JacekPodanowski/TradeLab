# VPS · 2026-11-04 16:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 23h · restarts 2 · CPU 0.0% · mem 231 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 16d 23h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 23h · restarts 53 · CPU 0.7% · mem 79 MiB of 256 MiB (31%)
- **db** running (healthy) · up 16d 23h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 21h 19m · restarts 23 · CPU 2.3% · mem 478 MiB of 1152 MiB (41%)
- **lab-api** running (healthy) · up 2d 23h · restarts 2 · CPU 0.9% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 23h · restarts 2 · CPU 0.0% · mem 268 MiB of 512 MiB (52%)
- **research** running · up 2d 23h · restarts 2 · CPU 110.2% · mem 1329 MiB of 4096 MiB (32%)
- **trader** running (healthy) · up 2d 23h · restarts 0 · CPU 47.2% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 48.4 of 95.8 GB used

## Checkout
- main @ ca46e62 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-04 16:04 UTC (0m ago) · HEAD last moved 11-04 15:59 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 16:04 UTC (1m ago), exit 0, 0.4 s
- lab_watchdog: last 11-04 16:05 UTC (0m ago), exit 0, 2.2 s
- trader_autodeploy: last 11-04 15:07 UTC (58m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 16:04 UTC (0m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader 981b8f4cdb1f · Lab 981b8f4cdb1f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-04 16:04 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-04T16:05:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"ca46e62","head_moved":"2026-11-04T15:59:14+00:00","last_fetch":"2026-11-04T16:04:46+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":231.1,"restarts":2,"service":"analyzer","state":"running","uptime_s":257037},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1467580},{"commit":null,"cpu_pct":0.74,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":78.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":257056},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.3,"restarts":0,"service":"db","state":"running","uptime_s":1467580},{"commit":null,"cpu_pct":2.33,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":478.0,"restarts":23,"service":"harvester","state":"running","uptime_s":76754},{"commit":null,"cpu_pct":0.89,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.7,"restarts":2,"service":"lab-api","state":"running","uptime_s":257089},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":268.3,"restarts":2,"service":"lab-sync","state":"running","uptime_s":257053},{"commit":null,"cpu_pct":110.22,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1329.2,"restarts":2,"service":"research","state":"running","uptime_s":257025},{"commit":"efc9857b8379","cpu_pct":47.19,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.9,"restarts":0,"service":"trader","state":"running","uptime_s":258246}],"cron":{"lab_ops":{"at":"2026-11-04T16:04:02+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-11-04T16:05:03+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-11-04T15:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":48.4},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T16:04:26+00:00"},"trader":{"broker_connected":true,"bundle_applied":"981b8f4cdb1f","bundle_pending":null,"lab_bundle":"981b8f4cdb1f","last_ok":"2026-11-04T16:04:44+00:00","mode":"<hidden>","online":true,"orders":0,"positions":16,"role":"primary"}}
```
