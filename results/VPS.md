# VPS · 2026-11-04 06:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 13h · restarts 2 · CPU 5.0% · mem 229 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 16d 13h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 13h · restarts 53 · CPU 1.1% · mem 76 MiB of 256 MiB (30%)
- **db** running (healthy) · up 16d 13h · restarts 0 · CPU 0.0% · mem 40 MiB of 128 MiB (31%)
- **harvester** running · up 11h 15m · restarts 23 · CPU 151.7% · mem 592 MiB of 1152 MiB (51%)
- **lab-api** running (healthy) · up 2d 13h · restarts 2 · CPU 0.5% · mem 20 MiB of 192 MiB (10%)
- **lab-sync** running · up 2d 13h · restarts 2 · CPU 101.1% · mem 276 MiB of 512 MiB (54%)
- **research** running · up 2d 13h · restarts 2 · CPU 0.0% · mem 1351 MiB of 4096 MiB (33%)
- **trader** running (healthy) · up 2d 13h · restarts 0 · CPU 4.8% · mem 190 MiB of 512 MiB (37%)

## Disk
- data/: 6.68 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 48.1 of 95.8 GB used

## Checkout
- main @ 22355d5 (code 5dc714a) · behind main 0 (as of the last fetch) · 12 changed tracked file(s)
- last fetch 11-04 06:01 UTC (-1m ago) · HEAD last moved 11-04 05:50 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 06:00 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-04 06:00 UTC (0m ago), exit 0, 3.1 s
- trader_autodeploy: last 11-04 05:07 UTC (54m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 06:01 UTC (-1m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 91b8acb381e7 · Lab 91b8acb381e7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-04 06:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-04T06:01:04+00:00","checkout":{"behind":0,"branch":"main","changed":12,"code_commit":"5dc714a","commit":"22355d5","head_moved":"2026-11-04T05:50:35+00:00","last_fetch":"2026-11-04T06:01:06+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":5.03,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":228.9,"restarts":2,"service":"analyzer","state":"running","uptime_s":220797},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1431340},{"commit":null,"cpu_pct":1.14,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":76.0,"restarts":53,"service":"dashboard","state":"running","uptime_s":220816},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.2,"restarts":0,"service":"db","state":"running","uptime_s":1431340},{"commit":null,"cpu_pct":151.7,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":592.2,"restarts":23,"service":"harvester","state":"running","uptime_s":40514},{"commit":null,"cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.9,"restarts":2,"service":"lab-api","state":"running","uptime_s":220849},{"commit":null,"cpu_pct":101.11,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":275.7,"restarts":2,"service":"lab-sync","state":"running","uptime_s":220813},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1350.7,"restarts":2,"service":"research","state":"running","uptime_s":220785},{"commit":"efc9857b8379","cpu_pct":4.84,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":190.1,"restarts":0,"service":"trader","state":"running","uptime_s":222006}],"cron":{"lab_ops":{"at":"2026-11-04T06:00:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-04T06:00:05+00:00","exit":0,"seconds":3.1},"trader_autodeploy":{"at":"2026-11-04T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.68,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":48.1},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T06:00:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"91b8acb381e7","bundle_pending":null,"lab_bundle":"91b8acb381e7","last_ok":"2026-11-04T06:01:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
