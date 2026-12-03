# VPS · 2026-12-03 03:58 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 5h · restarts 0 · CPU 0.0% · mem 247 MiB of 3072 MiB (8%)
- **autoheal** running (healthy) · up 45d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 31d 11h · restarts 53 · CPU 0.3% · mem 26 MiB of 320 MiB (8%)
- **db** running (healthy) · up 45d 11h · restarts 0 · CPU 1.0% · mem 47 MiB of 128 MiB (36%)
- **harvester** running · up 22d 9h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 3d 5h · restarts 0 · CPU 0.3% · mem 47 MiB of 192 MiB (24%)
- **lab-sync** running · up 3d 5h · restarts 0 · CPU 0.0% · mem 236 MiB of 576 MiB (41%)
- **research** running · up 3d 5h · restarts 0 · CPU 0.0% · mem 1025 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 3d 5h · restarts 0 · CPU 4.5% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.5 of 95.8 GB used

## Checkout
- main @ 967c365 (code 5dc714a) · behind main 0 (as of the last fetch) · 14 changed tracked file(s)
- last fetch 12-03 03:57 UTC (0m ago) · HEAD last moved 12-03 03:43 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-03 03:57 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-03 03:55 UTC (3m ago), exit 0, 1.6 s
- trader_autodeploy: last 12-03 03:07 UTC (51m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-03 03:57 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-03 03:57 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-03T03:58:04+00:00","checkout":{"behind":0,"branch":"main","changed":14,"code_commit":"5dc714a","commit":"967c365","head_moved":"2026-12-03T03:43:07+00:00","last_fetch":"2026-12-03T03:57:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":246.9,"restarts":0,"service":"analyzer","state":"running","uptime_s":279761},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":3929561},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":26.1,"restarts":53,"service":"dashboard","state":"running","uptime_s":2719036},{"commit":null,"cpu_pct":0.99,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.6,"restarts":0,"service":"db","state":"running","uptime_s":3929561},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.3,"restarts":30,"service":"harvester","state":"running","uptime_s":1935620},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":47.0,"restarts":0,"service":"lab-api","state":"running","uptime_s":279761},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":235.8,"restarts":0,"service":"lab-sync","state":"running","uptime_s":279761},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1025.0,"restarts":0,"service":"research","state":"running","uptime_s":279761},{"commit":"efc9857b8379","cpu_pct":4.54,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.8,"restarts":0,"service":"trader","state":"running","uptime_s":279761}],"cron":{"lab_ops":{"at":"2026-12-03T03:57:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-03T03:55:04+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-12-03T03:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-03T03:57:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-03T03:57:57+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
