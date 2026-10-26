# VPS · 2026-10-26 20:21 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 24m · restarts 3 · CPU 0.0% · mem 78 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 8d 3h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 27m · restarts 38 · CPU 0.4% · mem 130 MiB of 192 MiB (68%)
- **db** running (healthy) · up 8d 3h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (31%)
- **harvester** running · up 30m · restarts 124 · CPU 6.8% · mem 464 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 1h 27m · restarts 3 · CPU 0.3% · mem 29 MiB of 192 MiB (15%)
- **lab-sync** running · up 1h 27m · restarts 3 · CPU 0.0% · mem 109 MiB of 256 MiB (43%)
- **research** running · up 1h 26m · restarts 3 · CPU 104.8% · mem 1749 MiB of 4096 MiB (43%)
- **trader** running (healthy) · up 6h 53m · restarts 0 · CPU 8.3% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.37 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 31.0 of 95.8 GB used

## Checkout
- main @ d636923 (code 7abfec0) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-26 20:20 UTC (0m ago) · HEAD last moved 10-26 20:12 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 7abfec0 · dashboard 7abfec0 · lab-api 7abfec0 · lab-sync 7abfec0 · research 7abfec0 · trader efc9857 · main's code 7abfec0

## Cron
- lab_ops: last 10-26 20:20 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 20:20 UTC (0m ago), exit 0, 5.4 s
- trader_autodeploy: last 10-26 20:07 UTC (14m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 20:20 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader dcd009ab6594 · Lab dcd009ab6594 · the same

## Research
- ON (default: default on) · queue 24 task(s), about 0.0 h · status 10-26 20:18 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T20:21:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"7abfec0","commit":"d636923","head_moved":"2026-10-26T20:12:25+00:00","last_fetch":"2026-10-26T20:20:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7abfec0","dashboard":"7abfec0","lab-api":"7abfec0","lab-sync":"7abfec0","research":"7abfec0","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":78.2,"restarts":3,"service":"analyzer","state":"running","uptime_s":5095},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":705340},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":129.8,"restarts":38,"service":"dashboard","state":"running","uptime_s":5256},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.1,"restarts":0,"service":"db","state":"running","uptime_s":705340},{"commit":null,"cpu_pct":6.81,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":463.8,"restarts":124,"service":"harvester","state":"running","uptime_s":1816},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":29.3,"restarts":3,"service":"lab-api","state":"running","uptime_s":5262},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":109.0,"restarts":3,"service":"lab-sync","state":"running","uptime_s":5273},{"commit":null,"cpu_pct":104.79,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1749.0,"restarts":3,"service":"research","state":"running","uptime_s":5211},{"commit":"efc9857b8379","cpu_pct":8.32,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":194.9,"restarts":0,"service":"trader","state":"running","uptime_s":24806}],"cron":{"lab_ops":{"at":"2026-10-26T20:20:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T20:20:06+00:00","exit":0,"seconds":5.4},"trader_autodeploy":{"at":"2026-10-26T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.37,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":31.0},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":24,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T20:18:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"dcd009ab6594","bundle_pending":null,"lab_bundle":"dcd009ab6594","last_ok":"2026-10-26T20:20:50+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
