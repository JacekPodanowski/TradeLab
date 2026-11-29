# VPS · 2026-11-29 22:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 28d 5h · restarts 2 · CPU 0.0% · mem 429 MiB of 3072 MiB (14%)
- **autoheal** running (healthy) · up 42d 5h · restarts 0 · CPU 4.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 28d 5h · restarts 53 · CPU 13.0% · mem 37 MiB of 320 MiB (12%)
- **db** running (healthy) · up 42d 5h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (29%)
- **harvester** running · up 19d 3h · restarts 30 · CPU 0.0% · mem 6 MiB of 1344 MiB (0%)
- **lab-api** running (healthy) · up 28d 5h · restarts 2 · CPU 50.9% · mem 17 MiB of 192 MiB (9%)
- **lab-sync** running · up 28d 5h · restarts 2 · CPU 0.0% · mem 242 MiB of 640 MiB (38%)
- **research** running · up 28d 5h · restarts 2 · CPU 96.1% · mem 2026 MiB of 4096 MiB (49%)
- **trader** running (healthy) · up 28d 5h · restarts 0 · CPU 1.6% · mem 181 MiB of 512 MiB (35%)

## Disk
- data/: 6.98 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.2 of 95.8 GB used

## Checkout
- main @ abbf9af (code 5dc714a) · behind main 0 (as of the last fetch) · 204 changed tracked file(s)
- last fetch 11-29 22:06 UTC (0m ago) · HEAD last moved 11-06 22:12 UTC (22d 23h ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-29 22:06 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-29 22:05 UTC (2m ago), exit 0, 1.6 s
- trader_autodeploy: last 11-29 22:07 UTC (0m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-29 22:06 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader f6baa5889d4c · Lab f6baa5889d4c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-29 22:05 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-lab-sync: 2026-11-29 21:42:36 UTC (52×): `BlockingIOError: [Errno 11] Resource temporarily unavailable`

```json vps-facts
{"at":"2026-11-29T22:07:03+00:00","checkout":{"behind":0,"branch":"main","changed":204,"code_commit":"5dc714a","commit":"abbf9af","head_moved":"2026-11-06T22:12:25+00:00","last_fetch":"2026-11-29T22:06:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":429.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":2438756},{"commit":null,"cpu_pct":4.04,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":3649300},{"commit":null,"cpu_pct":13.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":37.1,"restarts":53,"service":"dashboard","state":"running","uptime_s":2438775},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.6,"restarts":0,"service":"db","state":"running","uptime_s":3649300},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":5.6,"restarts":30,"service":"harvester","state":"running","uptime_s":1655359},{"commit":null,"cpu_pct":50.88,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":17.0,"restarts":2,"service":"lab-api","state":"running","uptime_s":2438809},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":640,"mem_mib":241.9,"restarts":2,"service":"lab-sync","state":"running","uptime_s":2438773},{"commit":null,"cpu_pct":96.07,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2026.5,"restarts":2,"service":"research","state":"running","uptime_s":2438744},{"commit":"efc9857b8379","cpu_pct":1.57,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":180.9,"restarts":0,"service":"trader","state":"running","uptime_s":2439965}],"cron":{"lab_ops":{"at":"2026-11-29T22:06:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-29T22:05:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-11-29T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.98,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.2},"errors":{"tradelab-lab-sync":{"count":52,"last":"2026-11-29 21:42:36","line":"BlockingIOError: [Errno 11] Resource temporarily unavailable"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-29T22:05:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f6baa5889d4c","bundle_pending":null,"lab_bundle":"f6baa5889d4c","last_ok":"2026-11-29T22:06:28+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
