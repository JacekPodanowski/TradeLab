# VPS · 2026-10-27 09:08 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 52m · restarts 4 · CPU 0.0% · mem 80 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 8d 16h · restarts 0 · CPU 43.4% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 6h 55m · restarts 39 · CPU 0.8% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 8d 16h · restarts 0 · CPU 0.0% · mem 49 MiB of 128 MiB (38%)
- **harvester** running · up 13m · restarts 142 · CPU 214.8% · mem 406 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 6h 55m · restarts 4 · CPU 0.5% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 6h 55m · restarts 4 · CPU 0.0% · mem 140 MiB of 256 MiB (55%)
- **research** running · up 6h 55m · restarts 4 · CPU 213.0% · mem 1510 MiB of 4096 MiB (37%)
- **trader** running (healthy) · up 19h 40m · restarts 0 · CPU 43.6% · mem 214 MiB of 512 MiB (42%)

## Disk
- data/: 6.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.8 of 95.8 GB used

## Checkout
- main @ 22abb4a (code 7b0a69d) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-27 09:07 UTC (0m ago) · HEAD last moved 10-27 09:00 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 7b0a69d · dashboard 7b0a69d · lab-api 7b0a69d · lab-sync 7b0a69d · research 7b0a69d · trader efc9857 · main's code 7b0a69d

## Cron
- lab_ops: last 10-27 09:07 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-27 09:05 UTC (3m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-27 09:07 UTC (1m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 09:07 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 09:07 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-27T09:08:08+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"7b0a69d","commit":"22abb4a","head_moved":"2026-10-27T09:00:02+00:00","last_fetch":"2026-10-27T09:07:30+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7b0a69d","dashboard":"7b0a69d","lab-api":"7b0a69d","lab-sync":"7b0a69d","research":"7b0a69d","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":80.3,"restarts":4,"service":"analyzer","state":"running","uptime_s":24730},{"commit":null,"cpu_pct":43.36,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":751364},{"commit":null,"cpu_pct":0.84,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.9,"restarts":39,"service":"dashboard","state":"running","uptime_s":24916},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.8,"restarts":0,"service":"db","state":"running","uptime_s":751364},{"commit":null,"cpu_pct":214.76,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":406.0,"restarts":142,"service":"harvester","state":"running","uptime_s":839},{"commit":null,"cpu_pct":0.54,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.1,"restarts":4,"service":"lab-api","state":"running","uptime_s":24917},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":140.3,"restarts":4,"service":"lab-sync","state":"running","uptime_s":24923},{"commit":null,"cpu_pct":213.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1510.4,"restarts":4,"service":"research","state":"running","uptime_s":24900},{"commit":"efc9857b8379","cpu_pct":43.59,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":214.0,"restarts":0,"service":"trader","state":"running","uptime_s":70830}],"cron":{"lab_ops":{"at":"2026-10-27T09:07:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-27T09:05:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-27T09:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.8},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T09:07:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-27T09:07:27+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
