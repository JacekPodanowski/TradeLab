# VPS · 2026-11-04 00:42 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 8h · restarts 2 · CPU 0.0% · mem 227 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 16d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 8h · restarts 53 · CPU 0.7% · mem 45 MiB of 256 MiB (18%)
- **db** running (healthy) · up 16d 8h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (31%)
- **harvester** running · up 5h 56m · restarts 23 · CPU 3.8% · mem 503 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 2d 8h · restarts 2 · CPU 0.3% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 8h · restarts 2 · CPU 0.0% · mem 239 MiB of 512 MiB (47%)
- **research** running · up 2d 8h · restarts 2 · CPU 0.0% · mem 1269 MiB of 4096 MiB (31%)
- **trader** running (healthy) · up 2d 8h · restarts 0 · CPU 3.6% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.61 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 46.9 of 95.8 GB used

## Checkout
- main @ bbbbdd1 (code 5dc714a) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 11-04 00:41 UTC (0m ago) · HEAD last moved 11-04 00:36 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 00:41 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-04 00:40 UTC (1m ago), exit 0, 2.8 s
- trader_autodeploy: last 11-04 00:07 UTC (35m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 00:41 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 5931e32dee50 · Lab 5931e32dee50 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-04 00:41 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`

```json vps-facts
{"at":"2026-11-04T00:42:04+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"5dc714a","commit":"bbbbdd1","head_moved":"2026-11-04T00:36:28+00:00","last_fetch":"2026-11-04T00:41:42+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":227.3,"restarts":2,"service":"analyzer","state":"running","uptime_s":201657},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1412201},{"commit":null,"cpu_pct":0.72,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":44.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":201676},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.2,"restarts":0,"service":"db","state":"running","uptime_s":1412201},{"commit":null,"cpu_pct":3.8,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":503.4,"restarts":23,"service":"harvester","state":"running","uptime_s":21374},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.8,"restarts":2,"service":"lab-api","state":"running","uptime_s":201709},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":238.9,"restarts":2,"service":"lab-sync","state":"running","uptime_s":201673},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1268.7,"restarts":2,"service":"research","state":"running","uptime_s":201645},{"commit":"efc9857b8379","cpu_pct":3.63,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.1,"restarts":0,"service":"trader","state":"running","uptime_s":202866}],"cron":{"lab_ops":{"at":"2026-11-04T00:41:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-04T00:40:05+00:00","exit":0,"seconds":2.8},"trader_autodeploy":{"at":"2026-11-04T00:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.61,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":46.9},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T00:41:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5931e32dee50","bundle_pending":null,"lab_bundle":"5931e32dee50","last_ok":"2026-11-04T00:41:40+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
