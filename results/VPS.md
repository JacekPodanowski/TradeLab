# VPS · 2026-10-26 22:27 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 30m · restarts 3 · CPU 0.0% · mem 163 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 8d 6h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3h 33m · restarts 38 · CPU 0.5% · mem 127 MiB of 192 MiB (66%)
- **db** running (healthy) · up 8d 6h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (31%)
- **harvester** running · up 32m · restarts 127 · CPU 4.2% · mem 531 MiB of 1152 MiB (46%)
- **lab-api** running (healthy) · up 3h 33m · restarts 3 · CPU 0.3% · mem 34 MiB of 192 MiB (18%)
- **lab-sync** running · up 3h 33m · restarts 3 · CPU 0.0% · mem 118 MiB of 256 MiB (46%)
- **research** running · up 3h 32m · restarts 3 · CPU 0.0% · mem 928 MiB of 4096 MiB (23%)
- **trader** running (healthy) · up 8h 59m · restarts 0 · CPU 2.5% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.37 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 31.0 of 95.8 GB used

## Checkout
- main @ ed50794 (code 7abfec0) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-26 22:26 UTC (0m ago) · HEAD last moved 10-26 22:19 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 7abfec0 · dashboard 7abfec0 · lab-api 7abfec0 · lab-sync 7abfec0 · research 7abfec0 · trader efc9857 · main's code 7abfec0

## Cron
- lab_ops: last 10-26 22:26 UTC (1m ago), exit 0, 0.4 s
- lab_watchdog: last 10-26 22:25 UTC (1m ago), exit 0, 3.0 s
- trader_autodeploy: last 10-26 22:07 UTC (20m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 22:26 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 22:26 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T22:27:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"7abfec0","commit":"ed50794","head_moved":"2026-10-26T22:19:35+00:00","last_fetch":"2026-10-26T22:26:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7abfec0","dashboard":"7abfec0","lab-api":"7abfec0","lab-sync":"7abfec0","research":"7abfec0","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":163.1,"restarts":3,"service":"analyzer","state":"running","uptime_s":12655},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":712899},{"commit":null,"cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":126.9,"restarts":38,"service":"dashboard","state":"running","uptime_s":12815},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.2,"restarts":0,"service":"db","state":"running","uptime_s":712899},{"commit":null,"cpu_pct":4.15,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":530.8,"restarts":127,"service":"harvester","state":"running","uptime_s":1977},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":33.8,"restarts":3,"service":"lab-api","state":"running","uptime_s":12821},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":118.0,"restarts":3,"service":"lab-sync","state":"running","uptime_s":12833},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":927.6,"restarts":3,"service":"research","state":"running","uptime_s":12771},{"commit":"efc9857b8379","cpu_pct":2.48,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":194.7,"restarts":0,"service":"trader","state":"running","uptime_s":32365}],"cron":{"lab_ops":{"at":"2026-10-26T22:26:02+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-10-26T22:25:04+00:00","exit":0,"seconds":3.0},"trader_autodeploy":{"at":"2026-10-26T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.37,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":31.0},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T22:26:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-26T22:26:50+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
