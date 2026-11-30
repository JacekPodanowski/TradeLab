# VPS · 2026-11-30 22:28 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 0h · restarts 0 · CPU 0.0% · mem 231 MiB of 3072 MiB (8%)
- **autoheal** running (healthy) · up 43d 6h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 29d 5h · restarts 53 · CPU 0.3% · mem 30 MiB of 320 MiB (9%)
- **db** running (healthy) · up 43d 6h · restarts 0 · CPU 0.0% · mem 48 MiB of 128 MiB (37%)
- **harvester** running · up 20d 4h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 1d 0h · restarts 0 · CPU 0.2% · mem 65 MiB of 192 MiB (34%)
- **lab-sync** running · up 1d 0h · restarts 0 · CPU 0.0% · mem 152 MiB of 576 MiB (26%)
- **research** running · up 1d 0h · restarts 0 · CPU 0.0% · mem 1078 MiB of 4096 MiB (26%)
- **trader** running (healthy) · up 1d 0h · restarts 0 · CPU 1.8% · mem 209 MiB of 512 MiB (41%)

## Disk
- data/: 6.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 53.4 of 95.8 GB used

## Checkout
- main @ 3fcc9ac (code 5dc714a) · behind main 0 (as of the last fetch) · 19 changed tracked file(s)
- last fetch 11-30 22:27 UTC (0m ago) · HEAD last moved 11-30 22:13 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-30 22:27 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 11-30 22:25 UTC (3m ago), exit 0, 2.4 s
- trader_autodeploy: last 11-30 22:07 UTC (21m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-30 22:27 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader f6baa5889d4c · Lab f6baa5889d4c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-30 22:28 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-11-30 22:18:19 UTC (1×): `ValueError: day is out of range for month`

```json vps-facts
{"at":"2026-11-30T22:28:04+00:00","checkout":{"behind":0,"branch":"main","changed":19,"code_commit":"5dc714a","commit":"3fcc9ac","head_moved":"2026-11-30T22:13:28+00:00","last_fetch":"2026-11-30T22:27:15+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":230.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":87161},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":3736961},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":29.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":2526436},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.6,"restarts":0,"service":"db","state":"running","uptime_s":3736961},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":1743020},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.1,"restarts":0,"service":"lab-api","state":"running","uptime_s":87161},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":152.1,"restarts":0,"service":"lab-sync","state":"running","uptime_s":87161},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1078.3,"restarts":0,"service":"research","state":"running","uptime_s":87161},{"commit":"efc9857b8379","cpu_pct":1.84,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":209.1,"restarts":0,"service":"trader","state":"running","uptime_s":87161}],"cron":{"lab_ops":{"at":"2026-11-30T22:27:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-11-30T22:25:03+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-11-30T22:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":53.4},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-11-30 22:18:19","line":"ValueError: day is out of range for month"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-30T22:28:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f6baa5889d4c","bundle_pending":null,"lab_bundle":"f6baa5889d4c","last_ok":"2026-11-30T22:27:13+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
