# VPS · 2026-10-26 21:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 8m · restarts 3 · CPU 0.0% · mem 78 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 8d 4h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 11m · restarts 38 · CPU 0.4% · mem 130 MiB of 192 MiB (68%)
- **db** running (healthy) · up 8d 4h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (31%)
- **harvester** running · up 33m · restarts 125 · CPU 10.2% · mem 375 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 2h 11m · restarts 3 · CPU 0.3% · mem 32 MiB of 192 MiB (17%)
- **lab-sync** running · up 2h 11m · restarts 3 · CPU 0.0% · mem 133 MiB of 256 MiB (52%)
- **research** running · up 2h 10m · restarts 3 · CPU 0.2% · mem 1377 MiB of 4096 MiB (34%)
- **trader** running (healthy) · up 7h 37m · restarts 0 · CPU 54.9% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.37 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 31.0 of 95.8 GB used

## Checkout
- main @ 153dc6c (code 7abfec0) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-26 21:04 UTC (0m ago) · HEAD last moved 10-26 20:59 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 7abfec0 · dashboard 7abfec0 · lab-api 7abfec0 · lab-sync 7abfec0 · research 7abfec0 · trader efc9857 · main's code 7abfec0

## Cron
- lab_ops: last 10-26 21:04 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 21:05 UTC (0m ago), exit 0, 3.2 s
- trader_autodeploy: last 10-26 20:07 UTC (58m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 21:04 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader dcd009ab6594 · Lab dcd009ab6594 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 21:05 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T21:05:04+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"7abfec0","commit":"153dc6c","head_moved":"2026-10-26T20:59:58+00:00","last_fetch":"2026-10-26T21:04:10+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7abfec0","dashboard":"7abfec0","lab-api":"7abfec0","lab-sync":"7abfec0","research":"7abfec0","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":78.1,"restarts":3,"service":"analyzer","state":"running","uptime_s":7736},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":707981},{"commit":null,"cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":129.9,"restarts":38,"service":"dashboard","state":"running","uptime_s":7897},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.1,"restarts":0,"service":"db","state":"running","uptime_s":707981},{"commit":null,"cpu_pct":10.24,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":375.3,"restarts":125,"service":"harvester","state":"running","uptime_s":1990},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":31.8,"restarts":3,"service":"lab-api","state":"running","uptime_s":7903},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":132.8,"restarts":3,"service":"lab-sync","state":"running","uptime_s":7915},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1377.3,"restarts":3,"service":"research","state":"running","uptime_s":7852},{"commit":"efc9857b8379","cpu_pct":54.91,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.8,"restarts":0,"service":"trader","state":"running","uptime_s":27447}],"cron":{"lab_ops":{"at":"2026-10-26T21:04:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T21:05:04+00:00","exit":0,"seconds":3.2},"trader_autodeploy":{"at":"2026-10-26T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.37,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":31.0},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T21:05:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"dcd009ab6594","bundle_pending":null,"lab_bundle":"dcd009ab6594","last_ok":"2026-10-26T21:04:08+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
