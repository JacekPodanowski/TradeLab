# VPS · 2026-11-04 11:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 18h · restarts 2 · CPU 0.0% · mem 228 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 16d 19h · restarts 0 · CPU 53.3% · mem 8 MiB of 64 MiB (13%)
- **dashboard** running (healthy) · up 2d 18h · restarts 53 · CPU 0.3% · mem 85 MiB of 256 MiB (33%)
- **db** running (healthy) · up 16d 19h · restarts 0 · CPU 0.0% · mem 40 MiB of 128 MiB (32%)
- **harvester** running · up 16h 44m · restarts 23 · CPU 0.0% · mem 109 MiB of 1152 MiB (9%)
- **lab-api** running (healthy) · up 2d 18h · restarts 2 · CPU 0.7% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 2d 18h · restarts 2 · CPU 0.0% · mem 256 MiB of 512 MiB (50%)
- **research** running · up 2d 18h · restarts 2 · CPU 0.0% · mem 1073 MiB of 4096 MiB (26%)
- **trader** running (healthy) · up 2d 19h · restarts 0 · CPU 87.0% · mem 192 MiB of 512 MiB (38%)

## Disk
- data/: 6.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 48.3 of 95.8 GB used

## Checkout
- main @ e14ed52 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-04 11:29 UTC (0m ago) · HEAD last moved 11-04 11:19 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 11:29 UTC (1m ago), exit 0, 0.7 s
- lab_watchdog: last 11-04 11:30 UTC (0m ago), exit 0, 2.2 s
- trader_autodeploy: last 11-04 11:07 UTC (22m ago), exit 0, 6.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 11:29 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 981b8f4cdb1f · Lab 981b8f4cdb1f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-04 11:29 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-04T11:30:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"e14ed52","head_moved":"2026-11-04T11:19:53+00:00","last_fetch":"2026-11-04T11:29:48+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":228.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":240537},{"commit":null,"cpu_pct":53.34,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":8.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1451081},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":84.7,"restarts":53,"service":"dashboard","state":"running","uptime_s":240556},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.4,"restarts":0,"service":"db","state":"running","uptime_s":1451081},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":108.8,"restarts":23,"service":"harvester","state":"running","uptime_s":60254},{"commit":null,"cpu_pct":0.66,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":13.3,"restarts":2,"service":"lab-api","state":"running","uptime_s":240590},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":255.7,"restarts":2,"service":"lab-sync","state":"running","uptime_s":240554},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1073.2,"restarts":2,"service":"research","state":"running","uptime_s":240526},{"commit":"efc9857b8379","cpu_pct":87.04,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.2,"restarts":0,"service":"trader","state":"running","uptime_s":241747}],"cron":{"lab_ops":{"at":"2026-11-04T11:29:02+00:00","exit":0,"seconds":0.7},"lab_watchdog":{"at":"2026-11-04T11:30:03+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-11-04T11:07:08+00:00","exit":0,"seconds":6.1}},"disk":{"data_gb":6.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":48.3},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T11:29:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"981b8f4cdb1f","bundle_pending":null,"lab_bundle":"981b8f4cdb1f","last_ok":"2026-11-04T11:29:44+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
