# VPS · 2026-10-26 18:43 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 17m · restarts 2 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 21m · restarts 37 · CPU 0.3% · mem 161 MiB of 192 MiB (84%)
- **db** running (healthy) · up 8d 2h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 14m · restarts 122 · CPU 4.3% · mem 386 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 21m · restarts 2 · CPU 0.4% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 21m · restarts 2 · CPU 0.1% · mem 94 MiB of 256 MiB (37%)
- **research** running · up 21m · restarts 2 · CPU 107.2% · mem 408 MiB of 4096 MiB (10%)
- **trader** running (healthy) · up 5h 15m · restarts 0 · CPU 6.6% · mem 207 MiB of 512 MiB (40%)

## Disk
- data/: 6.36 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 28.1 of 95.8 GB used

## Checkout
- main @ ae3d2e9 (code b1c960a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-26 18:42 UTC (0m ago) · HEAD last moved 10-26 18:37 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer b1c960a · dashboard b1c960a · lab-api b1c960a · lab-sync b1c960a · research b1c960a · trader efc9857 · main's code b1c960a

## Cron
- lab_ops: last 10-26 18:42 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 18:40 UTC (2m ago), exit 0, 3.8 s
- trader_autodeploy: last 10-26 18:07 UTC (35m ago), exit 0, 5.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 18:42 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 98b0d9c42438 · Lab 98b0d9c42438 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 18:42 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T18:43:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"b1c960a","commit":"ae3d2e9","head_moved":"2026-10-26T18:37:18+00:00","last_fetch":"2026-10-26T18:42:34+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b1c960a","dashboard":"b1c960a","lab-api":"b1c960a","lab-sync":"b1c960a","research":"b1c960a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":1024},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":699459},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":161.0,"restarts":37,"service":"dashboard","state":"running","uptime_s":1300},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.6,"restarts":0,"service":"db","state":"running","uptime_s":699459},{"commit":null,"cpu_pct":4.35,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":386.3,"restarts":122,"service":"harvester","state":"running","uptime_s":867},{"commit":null,"cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":1307},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":94.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":1311},{"commit":null,"cpu_pct":107.2,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":407.6,"restarts":2,"service":"research","state":"running","uptime_s":1291},{"commit":"efc9857b8379","cpu_pct":6.56,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":207.1,"restarts":0,"service":"trader","state":"running","uptime_s":18925}],"cron":{"lab_ops":{"at":"2026-10-26T18:42:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T18:40:05+00:00","exit":0,"seconds":3.8},"trader_autodeploy":{"at":"2026-10-26T18:07:08+00:00","exit":0,"seconds":5.9}},"disk":{"data_gb":6.36,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":28.1},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T18:42:10+00:00"},"trader":{"broker_connected":true,"bundle_applied":"98b0d9c42438","bundle_pending":null,"lab_bundle":"98b0d9c42438","last_ok":"2026-10-26T18:42:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
