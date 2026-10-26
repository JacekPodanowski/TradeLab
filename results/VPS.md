# VPS · 2026-10-26 15:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 43m · restarts 1 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 7d 23h · restarts 0 · CPU 12.5% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 43m · restarts 36 · CPU 1.5% · mem 71 MiB of 192 MiB (37%)
- **db** running (healthy) · up 7d 23h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (29%)
- **harvester** running · up 22m · restarts 117 · CPU 0.0% · mem 16 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 43m · restarts 1 · CPU 0.2% · mem 62 MiB of 192 MiB (33%)
- **lab-sync** running · up 43m · restarts 1 · CPU 0.0% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 43m · restarts 1 · CPU 0.0% · mem 212 MiB of 4096 MiB (5%)
- **trader** running (healthy) · up 1h 58m · restarts 0 · CPU 30.4% · mem 204 MiB of 512 MiB (40%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.2 of 95.8 GB used

## Checkout
- main @ 41320eb (code 2cb4fcf) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-26 15:25 UTC (0m ago) · HEAD last moved 10-26 15:14 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 2cb4fcf · dashboard 2cb4fcf · lab-api 2cb4fcf · lab-sync 2cb4fcf · research 2cb4fcf · trader efc9857 · main's code 2cb4fcf

## Cron
- lab_ops: last 10-26 15:25 UTC (0m ago), exit 0, 2.5 s
- lab_watchdog: last 10-26 15:25 UTC (0m ago), exit 0, 1.8 s
- trader_autodeploy: last 10-26 15:07 UTC (19m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 15:25 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 15:24 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T15:26:01+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"2cb4fcf","commit":"41320eb","head_moved":"2026-10-26T15:14:47+00:00","last_fetch":"2026-10-26T15:25:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2cb4fcf","dashboard":"2cb4fcf","lab-api":"2cb4fcf","lab-sync":"2cb4fcf","research":"2cb4fcf","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.8,"restarts":1,"service":"analyzer","state":"running","uptime_s":2597},{"commit":null,"cpu_pct":12.48,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":687638},{"commit":null,"cpu_pct":1.49,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":70.6,"restarts":36,"service":"dashboard","state":"running","uptime_s":2582},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.6,"restarts":0,"service":"db","state":"running","uptime_s":687638},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":15.6,"restarts":117,"service":"harvester","state":"running","uptime_s":1374},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.5,"restarts":1,"service":"lab-api","state":"running","uptime_s":2592},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.0,"restarts":1,"service":"lab-sync","state":"running","uptime_s":2604},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":211.8,"restarts":1,"service":"research","state":"running","uptime_s":2590},{"commit":"efc9857b8379","cpu_pct":30.43,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":204.4,"restarts":0,"service":"trader","state":"running","uptime_s":7104}],"cron":{"lab_ops":{"at":"2026-10-26T15:25:04+00:00","exit":0,"seconds":2.5},"lab_watchdog":{"at":"2026-10-26T15:25:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-10-26T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.2},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T15:24:34+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T15:25:26+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
