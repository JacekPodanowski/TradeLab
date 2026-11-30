# VPS · 2026-11-30 23:23 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 1h · restarts 0 · CPU 0.0% · mem 227 MiB of 3072 MiB (7%)
- **autoheal** running (healthy) · up 43d 6h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 29d 6h · restarts 53 · CPU 0.4% · mem 30 MiB of 320 MiB (9%)
- **db** running (healthy) · up 43d 6h · restarts 0 · CPU 5.7% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 20d 5h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 1d 1h · restarts 0 · CPU 0.2% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 1d 1h · restarts 0 · CPU 0.0% · mem 155 MiB of 576 MiB (27%)
- **research** running · up 1d 1h · restarts 0 · CPU 2.3% · mem 1020 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 9.0% · mem 210 MiB of 512 MiB (41%)

## Disk
- data/: 6.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 53.3 of 95.8 GB used

## Checkout
- main @ 29620d8 (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-30 23:22 UTC (0m ago) · HEAD last moved 11-30 23:16 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-30 23:22 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-30 23:20 UTC (2m ago), exit 0, 5.0 s
- trader_autodeploy: last 11-30 23:07 UTC (15m ago), exit 0, 4.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-30 23:22 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader f6baa5889d4c · Lab f6baa5889d4c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-30 23:22 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-11-30 22:18:19 UTC (1×): `ValueError: day is out of range for month`

```json vps-facts
{"at":"2026-11-30T23:23:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"29620d8","head_moved":"2026-11-30T23:16:50+00:00","last_fetch":"2026-11-30T23:22:12+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":227.3,"restarts":0,"service":"analyzer","state":"running","uptime_s":90461},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":3740260},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":29.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":2529735},{"commit":null,"cpu_pct":5.68,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.3,"restarts":0,"service":"db","state":"running","uptime_s":3740260},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":1746319},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.3,"restarts":0,"service":"lab-api","state":"running","uptime_s":90461},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":155.1,"restarts":0,"service":"lab-sync","state":"running","uptime_s":90461},{"commit":null,"cpu_pct":2.28,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1020.0,"restarts":0,"service":"research","state":"running","uptime_s":90461},{"commit":"efc9857b8379","cpu_pct":8.98,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.0,"restarts":0,"service":"trader","state":"running","uptime_s":90461}],"cron":{"lab_ops":{"at":"2026-11-30T23:22:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-30T23:20:06+00:00","exit":0,"seconds":5.0},"trader_autodeploy":{"at":"2026-11-30T23:07:07+00:00","exit":0,"seconds":4.9}},"disk":{"data_gb":6.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":53.3},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-11-30 22:18:19","line":"ValueError: day is out of range for month"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-30T23:22:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f6baa5889d4c","bundle_pending":null,"lab_bundle":"f6baa5889d4c","last_ok":"2026-11-30T23:22:10+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
