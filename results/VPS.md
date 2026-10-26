# VPS · 2026-10-26 18:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 27m · restarts 1 · CPU 0.0% · mem 77 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 8d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3h 27m · restarts 36 · CPU 0.5% · mem 126 MiB of 192 MiB (66%)
- **db** running (healthy) · up 8d 1h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 22m · restarts 121 · CPU 0.0% · mem 13 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 3h 27m · restarts 1 · CPU 0.3% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 3h 27m · restarts 1 · CPU 0.1% · mem 117 MiB of 256 MiB (46%)
- **research** running · up 3h 27m · restarts 1 · CPU 111.9% · mem 1499 MiB of 4096 MiB (37%)
- **trader** running (healthy) · up 4h 42m · restarts 0 · CPU 4.7% · mem 207 MiB of 512 MiB (40%)

## Disk
- data/: 6.36 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 28.1 of 95.8 GB used

## Checkout
- main @ 7bba003 (code 2cb4fcf) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-26 18:09 UTC (0m ago) · HEAD last moved 10-26 17:54 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 2cb4fcf · dashboard 2cb4fcf · lab-api 2cb4fcf · lab-sync 2cb4fcf · research 2cb4fcf · trader efc9857 · main's code 2cb4fcf

## Cron
- lab_ops: last 10-26 18:09 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 18:10 UTC (0m ago), exit 0, 2.8 s
- trader_autodeploy: last 10-26 18:07 UTC (2m ago), exit 0, 5.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 18:09 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 7e6d0e46ae71 · Lab 7e6d0e46ae71 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 18:09 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T18:10:05+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"2cb4fcf","commit":"7bba003","head_moved":"2026-10-26T17:54:32+00:00","last_fetch":"2026-10-26T18:09:25+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2cb4fcf","dashboard":"2cb4fcf","lab-api":"2cb4fcf","lab-sync":"2cb4fcf","research":"2cb4fcf","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.6,"restarts":1,"service":"analyzer","state":"running","uptime_s":12441},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":697482},{"commit":null,"cpu_pct":0.47,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":126.2,"restarts":36,"service":"dashboard","state":"running","uptime_s":12427},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.6,"restarts":0,"service":"db","state":"running","uptime_s":697482},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":12.9,"restarts":121,"service":"harvester","state":"running","uptime_s":1356},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.1,"restarts":1,"service":"lab-api","state":"running","uptime_s":12436},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":116.8,"restarts":1,"service":"lab-sync","state":"running","uptime_s":12448},{"commit":null,"cpu_pct":111.93,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1499.1,"restarts":1,"service":"research","state":"running","uptime_s":12435},{"commit":"efc9857b8379","cpu_pct":4.69,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":206.9,"restarts":0,"service":"trader","state":"running","uptime_s":16948}],"cron":{"lab_ops":{"at":"2026-10-26T18:09:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T18:10:04+00:00","exit":0,"seconds":2.8},"trader_autodeploy":{"at":"2026-10-26T18:07:08+00:00","exit":0,"seconds":5.9}},"disk":{"data_gb":6.36,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":28.1},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T18:09:23+00:00"},"trader":{"broker_connected":true,"bundle_applied":"7e6d0e46ae71","bundle_pending":null,"lab_bundle":"7e6d0e46ae71","last_ok":"2026-10-26T18:09:22+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
