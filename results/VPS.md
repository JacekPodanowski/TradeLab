# VPS · 2026-10-26 14:11 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 43m · restarts 0 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 7d 21h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 3h 41m · restarts 35 · CPU 0.2% · mem 66 MiB of 192 MiB (34%)
- **db** running (healthy) · up 7d 21h · restarts 0 · CPU 0.1% · mem 38 MiB of 128 MiB (29%)
- **harvester** running · up 30m · restarts 115 · CPU 5.8% · mem 383 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 43m · restarts 0 · CPU 0.4% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 43m · restarts 0 · CPU 0.0% · mem 90 MiB of 256 MiB (35%)
- **research** running · up 43m · restarts 0 · CPU 96.3% · mem 187 MiB of 4096 MiB (5%)
- **trader** running (healthy) · up 43m · restarts 0 · CPU 10.7% · mem 188 MiB of 512 MiB (37%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 31.3 of 95.8 GB used

## Checkout
- main @ 06976ec (code b8b04b4) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-26 14:10 UTC (0m ago) · HEAD last moved 10-26 13:59 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer b8b04b4 · dashboard b8b04b4 · lab-api b8b04b4 · lab-sync b8b04b4 · research b8b04b4 · trader efc9857 · main's code b8b04b4

## Cron
- lab_ops: last 10-26 14:10 UTC (1m ago), exit 0, 0.4 s
- lab_watchdog: last 10-26 14:10 UTC (0m ago), exit 0, 4.5 s
- trader_autodeploy: last 10-26 14:07 UTC (4m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 14:10 UTC (0m ago)) · broker connected · 11 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 14:11 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T14:11:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"b8b04b4","commit":"06976ec","head_moved":"2026-10-26T13:59:40+00:00","last_fetch":"2026-10-26T14:10:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b8b04b4","dashboard":"b8b04b4","lab-api":"b8b04b4","lab-sync":"b8b04b4","research":"b8b04b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.9,"restarts":0,"service":"analyzer","state":"running","uptime_s":2605},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":683139},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":66.1,"restarts":35,"service":"dashboard","state":"running","uptime_s":13283},{"commit":null,"cpu_pct":0.09,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.5,"restarts":0,"service":"db","state":"running","uptime_s":683139},{"commit":null,"cpu_pct":5.79,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":382.6,"restarts":115,"service":"harvester","state":"running","uptime_s":1810},{"commit":null,"cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.5,"restarts":0,"service":"lab-api","state":"running","uptime_s":2605},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":90.5,"restarts":0,"service":"lab-sync","state":"running","uptime_s":2605},{"commit":null,"cpu_pct":96.28,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":187.0,"restarts":0,"service":"research","state":"running","uptime_s":2605},{"commit":"efc9857b8379","cpu_pct":10.67,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":188.3,"restarts":0,"service":"trader","state":"running","uptime_s":2605}],"cron":{"lab_ops":{"at":"2026-10-26T14:10:02+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-10-26T14:10:06+00:00","exit":0,"seconds":4.5},"trader_autodeploy":{"at":"2026-10-26T14:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":31.3},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T14:11:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T14:10:21+00:00","mode":"<hidden>","online":true,"orders":0,"positions":11,"role":"primary"}}
```
