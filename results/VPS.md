# VPS · 2026-11-04 10:14 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 17h · restarts 2 · CPU 0.0% · mem 228 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 16d 17h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 17h · restarts 53 · CPU 0.7% · mem 80 MiB of 256 MiB (31%)
- **db** running (healthy) · up 16d 17h · restarts 0 · CPU 0.0% · mem 40 MiB of 128 MiB (32%)
- **harvester** running · up 15h 28m · restarts 23 · CPU 3.8% · mem 533 MiB of 1152 MiB (46%)
- **lab-api** running (healthy) · up 2d 17h · restarts 2 · CPU 0.3% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 2d 17h · restarts 2 · CPU 0.0% · mem 253 MiB of 512 MiB (49%)
- **research** running · up 2d 17h · restarts 2 · CPU 105.1% · mem 1076 MiB of 4096 MiB (26%)
- **trader** running (healthy) · up 2d 17h · restarts 0 · CPU 9.3% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 48.2 of 95.8 GB used

## Checkout
- main @ f4b6504 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-04 10:13 UTC (0m ago) · HEAD last moved 11-04 10:02 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 10:13 UTC (0m ago), exit 0, 2.1 s
- lab_watchdog: last 11-04 10:10 UTC (3m ago), exit 0, 1.8 s
- trader_autodeploy: last 11-04 10:07 UTC (6m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 10:13 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 981b8f4cdb1f · Lab 981b8f4cdb1f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-04 10:13 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-04T10:14:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"f4b6504","head_moved":"2026-11-04T10:02:56+00:00","last_fetch":"2026-11-04T10:13:46+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":228.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":235974},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1446518},{"commit":null,"cpu_pct":0.7,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":79.7,"restarts":53,"service":"dashboard","state":"running","uptime_s":235993},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.5,"restarts":0,"service":"db","state":"running","uptime_s":1446518},{"commit":null,"cpu_pct":3.81,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":533.4,"restarts":23,"service":"harvester","state":"running","uptime_s":55691},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":13.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":236027},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":252.6,"restarts":2,"service":"lab-sync","state":"running","uptime_s":235991},{"commit":null,"cpu_pct":105.08,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1076.2,"restarts":2,"service":"research","state":"running","uptime_s":235962},{"commit":"efc9857b8379","cpu_pct":9.33,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.2,"restarts":0,"service":"trader","state":"running","uptime_s":237183}],"cron":{"lab_ops":{"at":"2026-11-04T10:13:03+00:00","exit":0,"seconds":2.1},"lab_watchdog":{"at":"2026-11-04T10:10:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-11-04T10:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":48.2},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T10:13:31+00:00"},"trader":{"broker_connected":true,"bundle_applied":"981b8f4cdb1f","bundle_pending":null,"lab_bundle":"981b8f4cdb1f","last_ok":"2026-11-04T10:13:44+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
