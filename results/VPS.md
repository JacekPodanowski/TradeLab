# VPS · 2026-10-27 04:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 54m · restarts 4 · CPU 0.0% · mem 75 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 11h · restarts 0 · CPU 9.6% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 57m · restarts 39 · CPU 1.1% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 8d 11h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 29m · restarts 134 · CPU 31.2% · mem 407 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 1h 57m · restarts 4 · CPU 0.4% · mem 65 MiB of 192 MiB (34%)
- **lab-sync** running · up 1h 57m · restarts 4 · CPU 0.0% · mem 119 MiB of 256 MiB (46%)
- **research** running · up 1h 56m · restarts 4 · CPU 0.0% · mem 473 MiB of 4096 MiB (12%)
- **trader** running (healthy) · up 14h 42m · restarts 0 · CPU 98.2% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.37 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.6 of 95.8 GB used

## Checkout
- main @ ef66cc8 (code 7b0a69d) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-27 04:09 UTC (0m ago) · HEAD last moved 10-27 04:07 UTC (2m ago)
- lock files: none

## Code each service runs
- analyzer 7b0a69d · dashboard 7b0a69d · lab-api 7b0a69d · lab-sync 7b0a69d · research 7b0a69d · trader efc9857 · main's code 7b0a69d

## Cron
- lab_ops: last 10-27 04:09 UTC (1m ago), exit 0, 0.5 s
- lab_watchdog: last 10-27 04:10 UTC (0m ago), exit 0, 2.3 s
- trader_autodeploy: last 10-27 04:07 UTC (3m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 04:09 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 04:09 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-27T04:10:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"7b0a69d","commit":"ef66cc8","head_moved":"2026-10-27T04:07:50+00:00","last_fetch":"2026-10-27T04:09:54+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7b0a69d","dashboard":"7b0a69d","lab-api":"7b0a69d","lab-sync":"7b0a69d","research":"7b0a69d","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":75.1,"restarts":4,"service":"analyzer","state":"running","uptime_s":6846},{"commit":null,"cpu_pct":9.6,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":733480},{"commit":null,"cpu_pct":1.05,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.0,"restarts":39,"service":"dashboard","state":"running","uptime_s":7032},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.4,"restarts":0,"service":"db","state":"running","uptime_s":733480},{"commit":null,"cpu_pct":31.17,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":407.4,"restarts":134,"service":"harvester","state":"running","uptime_s":1783},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.3,"restarts":4,"service":"lab-api","state":"running","uptime_s":7033},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":118.7,"restarts":4,"service":"lab-sync","state":"running","uptime_s":7039},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":473.2,"restarts":4,"service":"research","state":"running","uptime_s":7015},{"commit":"efc9857b8379","cpu_pct":98.25,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.9,"restarts":0,"service":"trader","state":"running","uptime_s":52946}],"cron":{"lab_ops":{"at":"2026-10-27T04:09:01+00:00","exit":0,"seconds":0.5},"lab_watchdog":{"at":"2026-10-27T04:10:03+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-10-27T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.37,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.6},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T04:09:48+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-27T04:09:52+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
