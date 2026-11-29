# VPS · 2026-11-29 23:13 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 57m · restarts 0 · CPU 0.0% · mem 203 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 42d 6h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 28d 6h · restarts 53 · CPU 0.3% · mem 39 MiB of 320 MiB (12%)
- **db** running (healthy) · up 42d 6h · restarts 0 · CPU 5.6% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 19d 4h · restarts 30 · CPU 0.0% · mem 6 MiB of 1344 MiB (0%)
- **lab-api** running (healthy) · up 57m · restarts 0 · CPU 0.2% · mem 69 MiB of 192 MiB (36%)
- **lab-sync** running · up 57m · restarts 0 · CPU 0.0% · mem 138 MiB of 256 MiB (54%)
- **research** running · up 57m · restarts 0 · CPU 0.0% · mem 498 MiB of 4096 MiB (12%)
- **trader** running (healthy) · up 57m · restarts 0 · CPU 2.1% · mem 188 MiB of 512 MiB (37%)

## Disk
- data/: 6.98 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 52.3 of 95.8 GB used

## Checkout
- main @ 3fc4174 (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-29 23:12 UTC (0m ago) · HEAD last moved 11-29 23:02 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-29 23:12 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-29 23:10 UTC (3m ago), exit 0, 1.3 s
- trader_autodeploy: last 11-29 23:07 UTC (5m ago), exit 0, 4.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-29 23:12 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader f6baa5889d4c · Lab f6baa5889d4c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-29 23:12 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-29T23:13:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"3fc4174","head_moved":"2026-11-29T23:02:58+00:00","last_fetch":"2026-11-29T23:12:30+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":202.9,"restarts":0,"service":"analyzer","state":"running","uptime_s":3461},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":3653260},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":38.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":2442736},{"commit":null,"cpu_pct":5.57,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.0,"restarts":0,"service":"db","state":"running","uptime_s":3653260},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":5.6,"restarts":30,"service":"harvester","state":"running","uptime_s":1659320},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":69.3,"restarts":0,"service":"lab-api","state":"running","uptime_s":3461},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":137.9,"restarts":0,"service":"lab-sync","state":"running","uptime_s":3461},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":497.5,"restarts":0,"service":"research","state":"running","uptime_s":3461},{"commit":"efc9857b8379","cpu_pct":2.15,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":188.0,"restarts":0,"service":"trader","state":"running","uptime_s":3461}],"cron":{"lab_ops":{"at":"2026-11-29T23:12:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-29T23:10:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-11-29T23:07:06+00:00","exit":0,"seconds":4.3}},"disk":{"data_gb":6.98,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":52.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-29T23:12:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f6baa5889d4c","bundle_pending":null,"lab_bundle":"f6baa5889d4c","last_ok":"2026-11-29T23:12:28+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
