# VPS · 2026-11-03 23:47 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 7h · restarts 2 · CPU 0.0% · mem 229 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 16d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 7h · restarts 53 · CPU 0.2% · mem 70 MiB of 256 MiB (28%)
- **db** running (healthy) · up 16d 7h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 5h 1m · restarts 23 · CPU 2.6% · mem 466 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 2d 7h · restarts 2 · CPU 0.2% · mem 16 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 7h · restarts 2 · CPU 71.6% · mem 236 MiB of 512 MiB (46%)
- **research** running · up 2d 7h · restarts 2 · CPU 0.0% · mem 1017 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 2d 7h · restarts 0 · CPU 2.2% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 46.6 of 95.8 GB used

## Checkout
- main @ dec89d0 (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-03 23:46 UTC (0m ago) · HEAD last moved 11-03 23:33 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-03 23:46 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-03 23:45 UTC (2m ago), exit 0, 1.5 s
- trader_autodeploy: last 11-03 23:07 UTC (39m ago), exit 0, 8.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-03 23:47 UTC (-1m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 2d8957d01014 · Lab 2d8957d01014 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-03 23:45 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`

```json vps-facts
{"at":"2026-11-03T23:47:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"dec89d0","head_moved":"2026-11-03T23:33:32+00:00","last_fetch":"2026-11-03T23:46:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":229.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":198357},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1408900},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.4,"restarts":53,"service":"dashboard","state":"running","uptime_s":198376},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.2,"restarts":0,"service":"db","state":"running","uptime_s":1408900},{"commit":null,"cpu_pct":2.6,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":466.2,"restarts":23,"service":"harvester","state":"running","uptime_s":18073},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.8,"restarts":2,"service":"lab-api","state":"running","uptime_s":198409},{"commit":null,"cpu_pct":71.61,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":235.6,"restarts":2,"service":"lab-sync","state":"running","uptime_s":198373},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1017.0,"restarts":2,"service":"research","state":"running","uptime_s":198345},{"commit":"efc9857b8379","cpu_pct":2.24,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.1,"restarts":0,"service":"trader","state":"running","uptime_s":199566}],"cron":{"lab_ops":{"at":"2026-11-03T23:46:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-03T23:45:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-11-03T23:07:10+00:00","exit":0,"seconds":8.4}},"disk":{"data_gb":6.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":46.6},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-03T23:45:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2d8957d01014","bundle_pending":null,"lab_bundle":"2d8957d01014","last_ok":"2026-11-03T23:47:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
