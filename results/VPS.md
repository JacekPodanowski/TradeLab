# VPS · 2026-11-04 15:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 22h · restarts 2 · CPU 0.0% · mem 230 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 16d 22h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 22h · restarts 53 · CPU 0.5% · mem 79 MiB of 256 MiB (31%)
- **db** running (healthy) · up 16d 22h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 20h 24m · restarts 23 · CPU 0.0% · mem 115 MiB of 1152 MiB (10%)
- **lab-api** running (healthy) · up 2d 22h · restarts 2 · CPU 0.3% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 22h · restarts 2 · CPU 114.7% · mem 276 MiB of 512 MiB (54%)
- **research** running · up 2d 22h · restarts 2 · CPU 0.0% · mem 1080 MiB of 4096 MiB (26%)
- **trader** running (healthy) · up 2d 22h · restarts 0 · CPU 147.8% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 48.4 of 95.8 GB used

## Checkout
- main @ b9e38f2 (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-04 15:10 UTC (-1m ago) · HEAD last moved 11-04 14:56 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 15:09 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-04 15:10 UTC (0m ago), exit 0, 2.4 s
- trader_autodeploy: last 11-04 15:07 UTC (3m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 15:10 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 981b8f4cdb1f · Lab 981b8f4cdb1f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-04 15:10 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-04T15:10:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"b9e38f2","head_moved":"2026-11-04T14:56:24+00:00","last_fetch":"2026-11-04T15:10:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":230.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":253736},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1464280},{"commit":null,"cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":78.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":253755},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.8,"restarts":0,"service":"db","state":"running","uptime_s":1464280},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":114.7,"restarts":23,"service":"harvester","state":"running","uptime_s":73453},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.8,"restarts":2,"service":"lab-api","state":"running","uptime_s":253788},{"commit":null,"cpu_pct":114.65,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":275.6,"restarts":2,"service":"lab-sync","state":"running","uptime_s":253752},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1080.3,"restarts":2,"service":"research","state":"running","uptime_s":253724},{"commit":"efc9857b8379","cpu_pct":147.76,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.8,"restarts":0,"service":"trader","state":"running","uptime_s":254945}],"cron":{"lab_ops":{"at":"2026-11-04T15:09:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-04T15:10:03+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-11-04T15:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":48.4},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T15:10:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"981b8f4cdb1f","bundle_pending":null,"lab_bundle":"981b8f4cdb1f","last_ok":"2026-11-04T15:10:00+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
