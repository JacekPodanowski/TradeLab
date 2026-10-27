# VPS · 2026-10-27 01:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 37m · restarts 3 · CPU 0.0% · mem 159 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 8d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 6h 40m · restarts 38 · CPU 0.3% · mem 127 MiB of 192 MiB (66%)
- **db** running (healthy) · up 8d 9h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 1h 36m · restarts 130 · CPU 4.5% · mem 527 MiB of 1152 MiB (46%)
- **lab-api** running (healthy) · up 6h 40m · restarts 3 · CPU 0.2% · mem 35 MiB of 192 MiB (18%)
- **lab-sync** running · up 6h 40m · restarts 3 · CPU 0.1% · mem 145 MiB of 256 MiB (57%)
- **research** running · up 6h 39m · restarts 3 · CPU 0.0% · mem 917 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 12h 6m · restarts 0 · CPU 2.0% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.37 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 31.6 of 95.8 GB used

## Checkout
- main @ f504416 (code 7abfec0) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-27 01:33 UTC (0m ago) · HEAD last moved 10-27 01:25 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 7abfec0 · dashboard 7abfec0 · lab-api 7abfec0 · lab-sync 7abfec0 · research 7abfec0 · trader efc9857 · main's code 7abfec0

## Cron
- lab_ops: last 10-27 01:33 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-27 01:30 UTC (4m ago), exit 0, 1.8 s
- trader_autodeploy: last 10-27 01:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 01:33 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 01:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-27T01:34:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"7abfec0","commit":"f504416","head_moved":"2026-10-27T01:25:52+00:00","last_fetch":"2026-10-27T01:33:12+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7abfec0","dashboard":"7abfec0","lab-api":"7abfec0","lab-sync":"7abfec0","research":"7abfec0","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":159.2,"restarts":3,"service":"analyzer","state":"running","uptime_s":23875},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":724120},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":126.9,"restarts":38,"service":"dashboard","state":"running","uptime_s":24036},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.2,"restarts":0,"service":"db","state":"running","uptime_s":724120},{"commit":null,"cpu_pct":4.48,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":527.4,"restarts":130,"service":"harvester","state":"running","uptime_s":5804},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":34.9,"restarts":3,"service":"lab-api","state":"running","uptime_s":24042},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":145.0,"restarts":3,"service":"lab-sync","state":"running","uptime_s":24054},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":917.4,"restarts":3,"service":"research","state":"running","uptime_s":23992},{"commit":"efc9857b8379","cpu_pct":1.98,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.3,"restarts":0,"service":"trader","state":"running","uptime_s":43586}],"cron":{"lab_ops":{"at":"2026-10-27T01:33:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-27T01:30:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-10-27T01:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.37,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":31.6},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T01:33:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-27T01:33:10+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
