# VPS · 2026-11-30 00:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 35m · restarts 0 · CPU 0.0% · mem 198 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 42d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 28d 8h · restarts 53 · CPU 0.4% · mem 30 MiB of 320 MiB (9%)
- **db** running (healthy) · up 42d 8h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 19d 6h · restarts 30 · CPU 0.0% · mem 6 MiB of 1344 MiB (0%)
- **lab-api** running (healthy) · up 2h 35m · restarts 0 · CPU 0.3% · mem 65 MiB of 192 MiB (34%)
- **lab-sync** running · up 2h 35m · restarts 0 · CPU 0.0% · mem 138 MiB of 256 MiB (54%)
- **research** running · up 2h 35m · restarts 0 · CPU 0.0% · mem 587 MiB of 4096 MiB (14%)
- **trader** running (healthy) · up 2h 35m · restarts 0 · CPU 3.5% · mem 192 MiB of 512 MiB (37%)

## Disk
- data/: 6.98 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 52.3 of 95.8 GB used

## Checkout
- main @ 8a69185 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-30 00:50 UTC (0m ago) · HEAD last moved 11-30 00:38 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-30 00:50 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-30 00:50 UTC (1m ago), exit 0, 0.9 s
- trader_autodeploy: last 11-30 00:07 UTC (44m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-30 00:50 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader f6baa5889d4c · Lab f6baa5889d4c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-30 00:48 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-30T00:51:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"8a69185","head_moved":"2026-11-30T00:38:05+00:00","last_fetch":"2026-11-30T00:50:42+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":197.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":9340},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":3659140},{"commit":null,"cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":29.7,"restarts":53,"service":"dashboard","state":"running","uptime_s":2448615},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.2,"restarts":0,"service":"db","state":"running","uptime_s":3659140},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":5.6,"restarts":30,"service":"harvester","state":"running","uptime_s":1665199},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.0,"restarts":0,"service":"lab-api","state":"running","uptime_s":9340},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":137.8,"restarts":0,"service":"lab-sync","state":"running","uptime_s":9340},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":587.3,"restarts":0,"service":"research","state":"running","uptime_s":9340},{"commit":"efc9857b8379","cpu_pct":3.45,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.9,"restarts":0,"service":"trader","state":"running","uptime_s":9340}],"cron":{"lab_ops":{"at":"2026-11-30T00:50:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-30T00:50:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-11-30T00:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.98,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":52.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-30T00:48:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f6baa5889d4c","bundle_pending":null,"lab_bundle":"f6baa5889d4c","last_ok":"2026-11-30T00:50:40+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
