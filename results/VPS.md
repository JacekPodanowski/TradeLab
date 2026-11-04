# VPS · 2026-11-04 08:24 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 15h · restarts 2 · CPU 0.0% · mem 228 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 16d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2d 15h · restarts 53 · CPU 1.1% · mem 78 MiB of 256 MiB (31%)
- **db** running (healthy) · up 16d 15h · restarts 0 · CPU 0.0% · mem 40 MiB of 128 MiB (32%)
- **harvester** running · up 13h 38m · restarts 23 · CPU 3.2% · mem 507 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 2d 15h · restarts 2 · CPU 0.2% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 2d 15h · restarts 2 · CPU 0.2% · mem 249 MiB of 512 MiB (49%)
- **research** running · up 2d 15h · restarts 2 · CPU 107.2% · mem 1074 MiB of 4096 MiB (26%)
- **trader** running (healthy) · up 2d 16h · restarts 0 · CPU 8.9% · mem 192 MiB of 512 MiB (37%)

## Disk
- data/: 6.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 48.2 of 95.8 GB used

## Checkout
- main @ fd620d9 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-04 08:23 UTC (0m ago) · HEAD last moved 11-04 08:12 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 08:23 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-04 08:20 UTC (3m ago), exit 0, 5.2 s
- trader_autodeploy: last 11-04 08:07 UTC (17m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 08:23 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 981b8f4cdb1f · Lab 981b8f4cdb1f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-04 08:23 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-04T08:24:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"fd620d9","head_moved":"2026-11-04T08:12:23+00:00","last_fetch":"2026-11-04T08:23:57+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":228.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":229376},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":1439920},{"commit":null,"cpu_pct":1.08,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":78.4,"restarts":53,"service":"dashboard","state":"running","uptime_s":229395},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.5,"restarts":0,"service":"db","state":"running","uptime_s":1439920},{"commit":null,"cpu_pct":3.21,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":507.3,"restarts":23,"service":"harvester","state":"running","uptime_s":49093},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":13.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":229428},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":249.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":229392},{"commit":null,"cpu_pct":107.19,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1074.2,"restarts":2,"service":"research","state":"running","uptime_s":229364},{"commit":"efc9857b8379","cpu_pct":8.87,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.7,"restarts":0,"service":"trader","state":"running","uptime_s":230585}],"cron":{"lab_ops":{"at":"2026-11-04T08:23:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-04T08:20:06+00:00","exit":0,"seconds":5.2},"trader_autodeploy":{"at":"2026-11-04T08:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":48.2},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T08:23:32+00:00"},"trader":{"broker_connected":true,"bundle_applied":"981b8f4cdb1f","bundle_pending":null,"lab_bundle":"981b8f4cdb1f","last_ok":"2026-11-04T08:23:55+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
