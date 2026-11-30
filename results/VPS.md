# VPS · 2026-11-30 13:29 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 15h 13m · restarts 0 · CPU 0.0% · mem 200 MiB of 3072 MiB (7%)
- **autoheal** running (healthy) · up 42d 21h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 28d 20h · restarts 53 · CPU 0.3% · mem 32 MiB of 320 MiB (10%)
- **db** running (healthy) · up 42d 21h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 19d 19h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 15h 13m · restarts 0 · CPU 0.3% · mem 63 MiB of 192 MiB (33%)
- **lab-sync** running · up 15h 13m · restarts 0 · CPU 0.0% · mem 144 MiB of 576 MiB (25%)
- **research** running · up 15h 13m · restarts 0 · CPU 102.7% · mem 1390 MiB of 4096 MiB (34%)
- **trader** running (healthy) · up 15h 13m · restarts 0 · CPU 4.9% · mem 210 MiB of 512 MiB (41%)

## Disk
- data/: 6.98 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 53.3 of 95.8 GB used

## Checkout
- main @ 86fcc9c (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-30 13:28 UTC (0m ago) · HEAD last moved 11-30 13:14 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-30 13:28 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 11-30 13:25 UTC (4m ago), exit 0, 1.2 s
- trader_autodeploy: last 11-30 13:07 UTC (22m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-30 13:28 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader f6baa5889d4c · Lab f6baa5889d4c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-30 13:27 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-30T13:29:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"86fcc9c","head_moved":"2026-11-30T13:14:23+00:00","last_fetch":"2026-11-30T13:28:13+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":200.1,"restarts":0,"service":"analyzer","state":"running","uptime_s":54820},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":3704620},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":31.5,"restarts":53,"service":"dashboard","state":"running","uptime_s":2494095},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.2,"restarts":0,"service":"db","state":"running","uptime_s":3704620},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":1710679},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":63.1,"restarts":0,"service":"lab-api","state":"running","uptime_s":54820},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":143.8,"restarts":0,"service":"lab-sync","state":"running","uptime_s":54820},{"commit":null,"cpu_pct":102.66,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1389.6,"restarts":0,"service":"research","state":"running","uptime_s":54820},{"commit":"efc9857b8379","cpu_pct":4.93,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":209.6,"restarts":0,"service":"trader","state":"running","uptime_s":54820}],"cron":{"lab_ops":{"at":"2026-11-30T13:28:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-11-30T13:25:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-11-30T13:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.98,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":53.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-30T13:27:20+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f6baa5889d4c","bundle_pending":null,"lab_bundle":"f6baa5889d4c","last_ok":"2026-11-30T13:28:11+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
