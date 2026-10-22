# VPS · 2026-10-22 10:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 21m · restarts 1 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 18h · restarts 0 · CPU 6.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 25m · restarts 23 · CPU 0.2% · mem 124 MiB of 256 MiB (49%)
- **db** running (healthy) · up 3d 18h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 41m · restarts 10 · CPU 2.8% · mem 392 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 25m · restarts 1 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 26m · restarts 1 · CPU 0.1% · mem 92 MiB of 256 MiB (36%)
- **research** running · up 26m · restarts 1 · CPU 0.1% · mem 242 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 23m · restarts 0 · CPU 4.2% · mem 86 MiB of 512 MiB (17%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ 723b8d0 (code cf78e5d) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-22 10:44 UTC (0m ago) · HEAD last moved 10-22 10:40 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer cf78e5d · dashboard cf78e5d · lab-api cf78e5d · lab-sync cf78e5d · research cf78e5d · trader efc9857 · main's code cf78e5d

## Cron
- lab_ops: last 10-22 10:44 UTC (1m ago), exit 0, 0.4 s
- lab_watchdog: last 10-22 10:45 UTC (0m ago), exit 0, 1.8 s
- trader_autodeploy: last 10-22 10:21 UTC (23m ago), exit 0, 67.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 10:44 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 10:44 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T10:45:05+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"cf78e5d","commit":"723b8d0","head_moved":"2026-10-22T10:40:18+00:00","last_fetch":"2026-10-22T10:44:28+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"cf78e5d","dashboard":"cf78e5d","lab-api":"cf78e5d","lab-sync":"cf78e5d","research":"cf78e5d","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.7,"restarts":1,"service":"analyzer","state":"running","uptime_s":1318},{"commit":null,"cpu_pct":6.03,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":325181},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":124.2,"restarts":23,"service":"dashboard","state":"running","uptime_s":1553},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.6,"restarts":0,"service":"db","state":"running","uptime_s":325181},{"commit":null,"cpu_pct":2.75,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":392.5,"restarts":10,"service":"harvester","state":"running","uptime_s":6110},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.9,"restarts":1,"service":"lab-api","state":"running","uptime_s":1556},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":92.2,"restarts":1,"service":"lab-sync","state":"running","uptime_s":1574},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":241.5,"restarts":1,"service":"research","state":"running","uptime_s":1563},{"commit":"efc9857b8379","cpu_pct":4.15,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":85.9,"restarts":0,"service":"trader","state":"running","uptime_s":1397}],"cron":{"lab_ops":{"at":"2026-10-22T10:44:01+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-10-22T10:45:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-10-22T10:21:48+00:00","exit":0,"seconds":67.0}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T10:44:46+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T10:44:26+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
