# VPS · 2026-11-03 19:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 2h · restarts 2 · CPU 0.0% · mem 207 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 16d 2h · restarts 0 · CPU 7.1% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 2h · restarts 53 · CPU 30.8% · mem 87 MiB of 256 MiB (34%)
- **db** running (healthy) · up 16d 2h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 26m · restarts 23 · CPU 6.7% · mem 439 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 2d 2h · restarts 2 · CPU 63.9% · mem 28 MiB of 192 MiB (15%)
- **lab-sync** running · up 2d 2h · restarts 2 · CPU 0.0% · mem 221 MiB of 512 MiB (43%)
- **research** running · up 2d 2h · restarts 2 · CPU 131.0% · mem 1005 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 2d 2h · restarts 0 · CPU 3.8% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 46.5 of 95.8 GB used

## Checkout
- main @ cde80e1 (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-03 19:11 UTC (0m ago) · HEAD last moved 11-03 19:06 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-03 19:11 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-03 19:10 UTC (2m ago), exit 0, 1.7 s
- trader_autodeploy: last 11-03 19:07 UTC (5m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-03 19:11 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 2d8957d01014 · Lab 2d8957d01014 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-03 19:11 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`

```json vps-facts
{"at":"2026-11-03T19:12:05+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"cde80e1","head_moved":"2026-11-03T19:06:11+00:00","last_fetch":"2026-11-03T19:11:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":207.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":181858},{"commit":null,"cpu_pct":7.08,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1392401},{"commit":null,"cpu_pct":30.78,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":87.2,"restarts":53,"service":"dashboard","state":"running","uptime_s":181877},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.8,"restarts":0,"service":"db","state":"running","uptime_s":1392401},{"commit":null,"cpu_pct":6.65,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":439.0,"restarts":23,"service":"harvester","state":"running","uptime_s":1575},{"commit":null,"cpu_pct":63.89,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":28.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":181910},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":221.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":181874},{"commit":null,"cpu_pct":130.97,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1005.0,"restarts":2,"service":"research","state":"running","uptime_s":181846},{"commit":"efc9857b8379","cpu_pct":3.76,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.1,"restarts":0,"service":"trader","state":"running","uptime_s":183067}],"cron":{"lab_ops":{"at":"2026-11-03T19:11:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-03T19:10:04+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-11-03T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":46.5},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-03T19:11:32+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2d8957d01014","bundle_pending":null,"lab_bundle":"2d8957d01014","last_ok":"2026-11-03T19:11:23+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
