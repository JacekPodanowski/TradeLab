# VPS · 2026-10-27 07:06 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 50m · restarts 4 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 4h 53m · restarts 39 · CPU 1.0% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 8d 14h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 16m · restarts 139 · CPU 0.0% · mem 13 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 4h 53m · restarts 4 · CPU 2.5% · mem 69 MiB of 192 MiB (36%)
- **lab-sync** running · up 4h 53m · restarts 4 · CPU 0.0% · mem 132 MiB of 256 MiB (52%)
- **research** running · up 4h 52m · restarts 4 · CPU 0.0% · mem 514 MiB of 4096 MiB (13%)
- **trader** running (healthy) · up 17h 38m · restarts 0 · CPU 38.3% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.37 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.7 of 95.8 GB used

## Checkout
- main @ 7cedfb6 (code 7b0a69d) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-27 07:05 UTC (0m ago) · HEAD last moved 10-27 06:55 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 7b0a69d · dashboard 7b0a69d · lab-api 7b0a69d · lab-sync 7b0a69d · research 7b0a69d · trader efc9857 · main's code 7b0a69d

## Cron
- lab_ops: last 10-27 07:05 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-27 07:05 UTC (0m ago), exit 0, 2.4 s
- trader_autodeploy: last 10-27 06:07 UTC (59m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 07:05 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 07:06 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-27T07:06:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"7b0a69d","commit":"7cedfb6","head_moved":"2026-10-27T06:55:52+00:00","last_fetch":"2026-10-27T07:05:46+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7b0a69d","dashboard":"7b0a69d","lab-api":"7b0a69d","lab-sync":"7b0a69d","research":"7b0a69d","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.3,"restarts":4,"service":"analyzer","state":"running","uptime_s":17406},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":744040},{"commit":null,"cpu_pct":0.96,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":39,"service":"dashboard","state":"running","uptime_s":17592},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.2,"restarts":0,"service":"db","state":"running","uptime_s":744040},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":12.9,"restarts":139,"service":"harvester","state":"running","uptime_s":979},{"commit":null,"cpu_pct":2.49,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":68.6,"restarts":4,"service":"lab-api","state":"running","uptime_s":17593},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":132.3,"restarts":4,"service":"lab-sync","state":"running","uptime_s":17599},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":514.4,"restarts":4,"service":"research","state":"running","uptime_s":17575},{"commit":"efc9857b8379","cpu_pct":38.29,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.3,"restarts":0,"service":"trader","state":"running","uptime_s":63506}],"cron":{"lab_ops":{"at":"2026-10-27T07:05:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-27T07:05:04+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-10-27T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.37,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.7},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T07:06:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-27T07:05:44+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
