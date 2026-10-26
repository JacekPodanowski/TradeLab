# VPS · 2026-10-26 17:37 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 54m · restarts 1 · CPU 0.0% · mem 77 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 8d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 54m · restarts 36 · CPU 0.2% · mem 66 MiB of 192 MiB (34%)
- **db** running (healthy) · up 8d 1h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 30m · restarts 120 · CPU 7.5% · mem 388 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 2h 54m · restarts 1 · CPU 1.4% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 2h 54m · restarts 1 · CPU 0.0% · mem 109 MiB of 256 MiB (42%)
- **research** running · up 2h 54m · restarts 1 · CPU 0.2% · mem 877 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 4h 9m · restarts 0 · CPU 6.9% · mem 207 MiB of 512 MiB (40%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.6 of 95.8 GB used

## Checkout
- main @ 675a3f8 (code 2cb4fcf) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-26 17:36 UTC (0m ago) · HEAD last moved 10-26 17:22 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 2cb4fcf · dashboard 2cb4fcf · lab-api 2cb4fcf · lab-sync 2cb4fcf · research 2cb4fcf · trader efc9857 · main's code 2cb4fcf

## Cron
- lab_ops: last 10-26 17:36 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 17:35 UTC (1m ago), exit 0, 3.1 s
- trader_autodeploy: last 10-26 17:07 UTC (30m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 17:36 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 7e6d0e46ae71 · Lab 7e6d0e46ae71 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 17:36 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T17:37:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"2cb4fcf","commit":"675a3f8","head_moved":"2026-10-26T17:22:32+00:00","last_fetch":"2026-10-26T17:36:18+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2cb4fcf","dashboard":"2cb4fcf","lab-api":"2cb4fcf","lab-sync":"2cb4fcf","research":"2cb4fcf","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.6,"restarts":1,"service":"analyzer","state":"running","uptime_s":10459},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":695500},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.9,"restarts":36,"service":"dashboard","state":"running","uptime_s":10445},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.6,"restarts":0,"service":"db","state":"running","uptime_s":695500},{"commit":null,"cpu_pct":7.52,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":388.4,"restarts":120,"service":"harvester","state":"running","uptime_s":1840},{"commit":null,"cpu_pct":1.43,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.1,"restarts":1,"service":"lab-api","state":"running","uptime_s":10454},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.8,"restarts":1,"service":"lab-sync","state":"running","uptime_s":10466},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":877.1,"restarts":1,"service":"research","state":"running","uptime_s":10453},{"commit":"efc9857b8379","cpu_pct":6.91,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":206.8,"restarts":0,"service":"trader","state":"running","uptime_s":14966}],"cron":{"lab_ops":{"at":"2026-10-26T17:36:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T17:35:05+00:00","exit":0,"seconds":3.1},"trader_autodeploy":{"at":"2026-10-26T17:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.6},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T17:36:32+00:00"},"trader":{"broker_connected":true,"bundle_applied":"7e6d0e46ae71","bundle_pending":null,"lab_bundle":"7e6d0e46ae71","last_ok":"2026-10-26T17:36:15+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
