# VPS · 2026-11-04 04:22 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 11h · restarts 2 · CPU 0.0% · mem 229 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 16d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 11h · restarts 53 · CPU 0.3% · mem 80 MiB of 256 MiB (31%)
- **db** running (healthy) · up 16d 11h · restarts 0 · CPU 13.2% · mem 40 MiB of 128 MiB (31%)
- **harvester** running · up 9h 36m · restarts 23 · CPU 123.0% · mem 580 MiB of 1152 MiB (50%)
- **lab-api** running (healthy) · up 2d 11h · restarts 2 · CPU 0.7% · mem 18 MiB of 192 MiB (9%)
- **lab-sync** running · up 2d 11h · restarts 2 · CPU 0.0% · mem 275 MiB of 512 MiB (54%)
- **research** running · up 2d 11h · restarts 2 · CPU 0.0% · mem 1116 MiB of 4096 MiB (27%)
- **trader** running (healthy) · up 2d 12h · restarts 0 · CPU 10.1% · mem 192 MiB of 512 MiB (37%)

## Disk
- data/: 6.67 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 48.0 of 95.8 GB used

## Checkout
- main @ c092caa (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-04 04:21 UTC (0m ago) · HEAD last moved 11-04 04:16 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 04:21 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 11-04 04:20 UTC (1m ago), exit 0, 3.7 s
- trader_autodeploy: last 11-04 04:07 UTC (15m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 04:21 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader d6ef2f77d3c7 · Lab d6ef2f77d3c7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-04 04:21 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-04T04:22:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"c092caa","head_moved":"2026-11-04T04:16:35+00:00","last_fetch":"2026-11-04T04:21:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":228.9,"restarts":2,"service":"analyzer","state":"running","uptime_s":214857},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1425401},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":80.2,"restarts":53,"service":"dashboard","state":"running","uptime_s":214876},{"commit":null,"cpu_pct":13.21,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.9,"restarts":0,"service":"db","state":"running","uptime_s":1425401},{"commit":null,"cpu_pct":122.99,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":579.6,"restarts":23,"service":"harvester","state":"running","uptime_s":34574},{"commit":null,"cpu_pct":0.67,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":214909},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":275.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":214873},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1116.2,"restarts":2,"service":"research","state":"running","uptime_s":214845},{"commit":"efc9857b8379","cpu_pct":10.06,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.7,"restarts":0,"service":"trader","state":"running","uptime_s":216066}],"cron":{"lab_ops":{"at":"2026-11-04T04:21:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-11-04T04:20:05+00:00","exit":0,"seconds":3.7},"trader_autodeploy":{"at":"2026-11-04T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.67,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":48.0},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T04:21:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d6ef2f77d3c7","bundle_pending":null,"lab_bundle":"d6ef2f77d3c7","last_ok":"2026-11-04T04:21:50+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
