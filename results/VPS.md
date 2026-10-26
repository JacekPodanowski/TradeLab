# VPS · 2026-10-26 19:04 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7m · restarts 3 · CPU 0.0% · mem 46 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 2h · restarts 0 · CPU 0.0% · mem 2 MiB of 64 MiB (2%)
- **dashboard** running (healthy) · up 10m · restarts 38 · CPU 0.5% · mem 119 MiB of 192 MiB (62%)
- **db** running (healthy) · up 8d 2h · restarts 0 · CPU 0.0% · mem 28 MiB of 128 MiB (22%)
- **harvester** running · up 35m · restarts 122 · CPU 10.5% · mem 380 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 10m · restarts 3 · CPU 1.2% · mem 66 MiB of 192 MiB (34%)
- **lab-sync** running · up 10m · restarts 3 · CPU 0.0% · mem 82 MiB of 256 MiB (32%)
- **research** running · up 9m · restarts 3 · CPU 123.9% · mem 2080 MiB of 4096 MiB (51%)
- **trader** running (healthy) · up 5h 36m · restarts 0 · CPU 2.5% · mem 187 MiB of 512 MiB (37%)

## Disk
- data/: 6.36 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 30.9 of 95.8 GB used

## Checkout
- main @ f645ef7 (code 7abfec0) · behind main 0 (as of the last fetch) · 67 changed tracked file(s)
- last fetch 10-26 19:03 UTC (0m ago) · HEAD last moved 10-26 18:53 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 7abfec0 · dashboard 7abfec0 · lab-api 7abfec0 · lab-sync 7abfec0 · research 7abfec0 · trader efc9857 · main's code 7abfec0

## Cron
- lab_ops: last 10-26 19:03 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 19:00 UTC (3m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-26 18:07 UTC (56m ago), exit 0, 5.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 19:03 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader dcd009ab6594 · Lab dcd009ab6594 · the same

## Research
- ON (default: default on) · queue 333 task(s), about 0.1 h · status 10-26 19:03 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T19:04:03+00:00","checkout":{"behind":0,"branch":"main","changed":67,"code_commit":"7abfec0","commit":"f645ef7","head_moved":"2026-10-26T18:53:19+00:00","last_fetch":"2026-10-26T19:03:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7abfec0","dashboard":"7abfec0","lab-api":"7abfec0","lab-sync":"7abfec0","research":"7abfec0","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":45.7,"restarts":3,"service":"analyzer","state":"running","uptime_s":475},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":700720},{"commit":null,"cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":119.1,"restarts":38,"service":"dashboard","state":"running","uptime_s":636},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.4,"restarts":0,"service":"db","state":"running","uptime_s":700720},{"commit":null,"cpu_pct":10.5,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":379.9,"restarts":122,"service":"harvester","state":"running","uptime_s":2128},{"commit":null,"cpu_pct":1.2,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.6,"restarts":3,"service":"lab-api","state":"running","uptime_s":642},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":82.5,"restarts":3,"service":"lab-sync","state":"running","uptime_s":653},{"commit":null,"cpu_pct":123.92,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2079.7,"restarts":3,"service":"research","state":"running","uptime_s":591},{"commit":"efc9857b8379","cpu_pct":2.55,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":187.3,"restarts":0,"service":"trader","state":"running","uptime_s":20186}],"cron":{"lab_ops":{"at":"2026-10-26T19:03:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T19:00:04+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-26T18:07:08+00:00","exit":0,"seconds":5.9}},"disk":{"data_gb":6.36,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":30.9},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":333,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T19:03:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"dcd009ab6594","bundle_pending":null,"lab_bundle":"dcd009ab6594","last_ok":"2026-10-26T19:03:49+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
