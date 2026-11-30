# VPS · 2026-11-30 01:24 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 8m · restarts 0 · CPU 0.0% · mem 198 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 42d 8h · restarts 0 · CPU 3.1% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 28d 8h · restarts 53 · CPU 0.4% · mem 32 MiB of 320 MiB (10%)
- **db** running (healthy) · up 42d 8h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 19d 7h · restarts 30 · CPU 0.0% · mem 6 MiB of 1344 MiB (0%)
- **lab-api** running (healthy) · up 3h 8m · restarts 0 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 3h 8m · restarts 0 · CPU 0.0% · mem 130 MiB of 256 MiB (51%)
- **research** running · up 3h 8m · restarts 0 · CPU 0.0% · mem 594 MiB of 4096 MiB (15%)
- **trader** running (healthy) · up 3h 8m · restarts 0 · CPU 3.9% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.98 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 52.3 of 95.8 GB used

## Checkout
- main @ b17113d (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-30 01:23 UTC (0m ago) · HEAD last moved 11-30 01:08 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-30 01:23 UTC (1m ago), exit 0, 0.7 s
- lab_watchdog: last 11-30 01:20 UTC (3m ago), exit 0, 5.6 s
- trader_autodeploy: last 11-30 01:07 UTC (17m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-30 01:23 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader f6baa5889d4c · Lab f6baa5889d4c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-30 01:23 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-30T01:24:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"b17113d","head_moved":"2026-11-30T01:08:53+00:00","last_fetch":"2026-11-30T01:23:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":197.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":11320},{"commit":null,"cpu_pct":3.13,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":3661120},{"commit":null,"cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.4,"restarts":53,"service":"dashboard","state":"running","uptime_s":2450595},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.2,"restarts":0,"service":"db","state":"running","uptime_s":3661120},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":5.6,"restarts":30,"service":"harvester","state":"running","uptime_s":1667179},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.3,"restarts":0,"service":"lab-api","state":"running","uptime_s":11320},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":130.1,"restarts":0,"service":"lab-sync","state":"running","uptime_s":11320},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":594.0,"restarts":0,"service":"research","state":"running","uptime_s":11320},{"commit":"efc9857b8379","cpu_pct":3.86,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.9,"restarts":0,"service":"trader","state":"running","uptime_s":11320}],"cron":{"lab_ops":{"at":"2026-11-30T01:23:02+00:00","exit":0,"seconds":0.7},"lab_watchdog":{"at":"2026-11-30T01:20:07+00:00","exit":0,"seconds":5.6},"trader_autodeploy":{"at":"2026-11-30T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.98,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":52.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-30T01:23:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f6baa5889d4c","bundle_pending":null,"lab_bundle":"f6baa5889d4c","last_ok":"2026-11-30T01:23:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
