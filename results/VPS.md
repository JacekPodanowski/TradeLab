# VPS · 2026-12-03 13:08 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 14h · restarts 0 · CPU 0.0% · mem 246 MiB of 3072 MiB (8%)
- **autoheal** running (healthy) · up 45d 20h · restarts 0 · CPU 3.9% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 31d 20h · restarts 53 · CPU 0.4% · mem 16 MiB of 320 MiB (5%)
- **db** running (healthy) · up 45d 20h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (36%)
- **harvester** running · up 22d 18h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 3d 14h · restarts 0 · CPU 0.3% · mem 51 MiB of 192 MiB (27%)
- **lab-sync** running · up 3d 14h · restarts 0 · CPU 0.0% · mem 241 MiB of 576 MiB (42%)
- **research** running · up 3d 14h · restarts 0 · CPU 103.1% · mem 1238 MiB of 4096 MiB (30%)
- **trader** running (healthy) · up 3d 14h · restarts 0 · CPU 5.2% · mem 202 MiB of 512 MiB (39%)

## Disk
- data/: 7.0 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.4 of 95.8 GB used

## Checkout
- main @ 00b8e34 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 12-03 13:07 UTC (0m ago) · HEAD last moved 12-03 12:57 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-03 13:07 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-03 13:05 UTC (2m ago), exit 0, 2.0 s
- trader_autodeploy: last 12-03 13:07 UTC (1m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-03 13:07 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-03 13:06 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-03T13:08:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"00b8e34","head_moved":"2026-12-03T12:57:15+00:00","last_fetch":"2026-12-03T13:07:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":245.7,"restarts":0,"service":"analyzer","state":"running","uptime_s":312761},{"commit":null,"cpu_pct":3.89,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":3962560},{"commit":null,"cpu_pct":0.43,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":16.3,"restarts":53,"service":"dashboard","state":"running","uptime_s":2752036},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.6,"restarts":0,"service":"db","state":"running","uptime_s":3962560},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":1968620},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":51.4,"restarts":0,"service":"lab-api","state":"running","uptime_s":312761},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":241.1,"restarts":0,"service":"lab-sync","state":"running","uptime_s":312761},{"commit":null,"cpu_pct":103.14,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1238.0,"restarts":0,"service":"research","state":"running","uptime_s":312761},{"commit":"efc9857b8379","cpu_pct":5.15,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.8,"restarts":0,"service":"trader","state":"running","uptime_s":312761}],"cron":{"lab_ops":{"at":"2026-12-03T13:07:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-03T13:05:04+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-12-03T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":7.0,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-03T13:06:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-03T13:07:46+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
