# VPS · 2026-11-30 14:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 16h 41m · restarts 0 · CPU 0.0% · mem 200 MiB of 3072 MiB (7%)
- **autoheal** running (healthy) · up 42d 22h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 28d 22h · restarts 53 · CPU 0.3% · mem 30 MiB of 320 MiB (9%)
- **db** running (healthy) · up 42d 22h · restarts 0 · CPU 0.2% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 19d 20h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 16h 41m · restarts 0 · CPU 0.3% · mem 62 MiB of 192 MiB (33%)
- **lab-sync** running · up 16h 41m · restarts 0 · CPU 0.1% · mem 150 MiB of 576 MiB (26%)
- **research** running · up 16h 41m · restarts 0 · CPU 0.0% · mem 1409 MiB of 4096 MiB (34%)
- **trader** running (healthy) · up 16h 41m · restarts 0 · CPU 6.1% · mem 212 MiB of 512 MiB (41%)

## Disk
- data/: 6.98 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 53.3 of 95.8 GB used

## Checkout
- main @ 99ebf34 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-30 14:57 UTC (-1m ago) · HEAD last moved 11-30 14:49 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-30 14:56 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-30 14:55 UTC (1m ago), exit 0, 2.1 s
- trader_autodeploy: last 11-30 14:07 UTC (50m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-30 14:57 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader f6baa5889d4c · Lab f6baa5889d4c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-30 14:56 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-30T14:57:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"99ebf34","head_moved":"2026-11-30T14:49:40+00:00","last_fetch":"2026-11-30T14:57:03+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":200.1,"restarts":0,"service":"analyzer","state":"running","uptime_s":60099},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":3709899},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":29.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":2499374},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.1,"restarts":0,"service":"db","state":"running","uptime_s":3709899},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":1715958},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.5,"restarts":0,"service":"lab-api","state":"running","uptime_s":60099},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":150.2,"restarts":0,"service":"lab-sync","state":"running","uptime_s":60099},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1409.0,"restarts":0,"service":"research","state":"running","uptime_s":60099},{"commit":"efc9857b8379","cpu_pct":6.13,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":212.4,"restarts":0,"service":"trader","state":"running","uptime_s":60099}],"cron":{"lab_ops":{"at":"2026-11-30T14:56:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-30T14:55:03+00:00","exit":0,"seconds":2.1},"trader_autodeploy":{"at":"2026-11-30T14:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.98,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":53.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-30T14:56:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f6baa5889d4c","bundle_pending":null,"lab_bundle":"f6baa5889d4c","last_ok":"2026-11-30T14:57:00+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
