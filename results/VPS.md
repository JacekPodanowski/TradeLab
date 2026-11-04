# VPS · 2026-11-04 13:20 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 20h · restarts 2 · CPU 0.0% · mem 230 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 16d 20h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 20h · restarts 53 · CPU 0.4% · mem 76 MiB of 256 MiB (30%)
- **db** running (healthy) · up 16d 20h · restarts 0 · CPU 0.0% · mem 40 MiB of 128 MiB (32%)
- **harvester** running · up 18h 34m · restarts 23 · CPU 388.7% · mem 313 MiB of 1152 MiB (27%)
- **lab-api** running (healthy) · up 2d 20h · restarts 2 · CPU 11.6% · mem 18 MiB of 192 MiB (9%)
- **lab-sync** running · up 2d 20h · restarts 2 · CPU 0.0% · mem 263 MiB of 512 MiB (51%)
- **research** running · up 2d 20h · restarts 2 · CPU 123.3% · mem 1327 MiB of 4096 MiB (32%)
- **trader** running (healthy) · up 2d 20h · restarts 0 · CPU 27.9% · mem 192 MiB of 512 MiB (38%)

## Disk
- data/: 6.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 48.3 of 95.8 GB used

## Checkout
- main @ d2605e0 (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-04 13:19 UTC (0m ago) · HEAD last moved 11-04 13:06 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 13:19 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-04 13:20 UTC (0m ago), exit 0, 3.5 s
- trader_autodeploy: last 11-04 13:07 UTC (13m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 13:19 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 981b8f4cdb1f · Lab 981b8f4cdb1f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-04 13:18 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-04T13:20:05+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"d2605e0","head_moved":"2026-11-04T13:06:45+00:00","last_fetch":"2026-11-04T13:19:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":230.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":247138},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1457681},{"commit":null,"cpu_pct":0.43,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":75.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":247157},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.5,"restarts":0,"service":"db","state":"running","uptime_s":1457681},{"commit":null,"cpu_pct":388.73,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":312.8,"restarts":23,"service":"harvester","state":"running","uptime_s":66855},{"commit":null,"cpu_pct":11.58,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":17.8,"restarts":2,"service":"lab-api","state":"running","uptime_s":247190},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":262.9,"restarts":2,"service":"lab-sync","state":"running","uptime_s":247154},{"commit":null,"cpu_pct":123.26,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1327.1,"restarts":2,"service":"research","state":"running","uptime_s":247126},{"commit":"efc9857b8379","cpu_pct":27.94,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.2,"restarts":0,"service":"trader","state":"running","uptime_s":248347}],"cron":{"lab_ops":{"at":"2026-11-04T13:19:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-04T13:20:05+00:00","exit":0,"seconds":3.5},"trader_autodeploy":{"at":"2026-11-04T13:07:03+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":48.3},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T13:18:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"981b8f4cdb1f","bundle_pending":null,"lab_bundle":"981b8f4cdb1f","last_ok":"2026-11-04T13:19:29+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
