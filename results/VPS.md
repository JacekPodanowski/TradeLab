# VPS · 2026-10-31 08:56 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 10h · restarts 15 · CPU 0.0% · mem 198 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 12d 16h · restarts 0 · CPU 3.8% · mem 3 MiB of 64 MiB (4%)
- **dashboard** running (healthy) · up 2d 10h · restarts 50 · CPU 0.2% · mem 17 MiB of 256 MiB (7%)
- **db** running (healthy) · up 12d 16h · restarts 0 · CPU 0.0% · mem 13 MiB of 128 MiB (10%)
- **harvester** running · up 17m · restarts 2 · CPU 2.0% · mem 502 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 2d 10h · restarts 15 · CPU 0.2% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 10h · restarts 15 · CPU 0.0% · mem 207 MiB of 384 MiB (54%)
- **research** running · up 2d 10h · restarts 15 · CPU 201.9% · mem 3100 MiB of 4096 MiB (76%)
- **trader** running (healthy) · up 4d 19h · restarts 0 · CPU 5.4% · mem 157 MiB of 512 MiB (31%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.7 of 95.8 GB used

## Checkout
- main @ d09cab4 (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-31 08:56 UTC (-1m ago) · HEAD last moved 10-31 08:48 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 08:55 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 08:55 UTC (1m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-31 08:07 UTC (49m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 08:56 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5584407e6909 · Lab 5584407e6909 · the same

## Research
- ON (default: default on) · queue 121 task(s), about 0.0 h · status 10-31 08:55 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T08:56:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"d09cab4","head_moved":"2026-10-31T08:48:46+00:00","last_fetch":"2026-10-31T08:56:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":197.8,"restarts":15,"service":"analyzer","state":"running","uptime_s":211073},{"commit":null,"cpu_pct":3.84,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":2.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":1096240},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":16.9,"restarts":50,"service":"dashboard","state":"running","uptime_s":211249},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":13.4,"restarts":0,"service":"db","state":"running","uptime_s":1096240},{"commit":null,"cpu_pct":1.98,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":501.5,"restarts":2,"service":"harvester","state":"running","uptime_s":1055},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.9,"restarts":15,"service":"lab-api","state":"running","uptime_s":211288},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":206.7,"restarts":15,"service":"lab-sync","state":"running","uptime_s":211302},{"commit":null,"cpu_pct":201.89,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":3099.6,"restarts":15,"service":"research","state":"running","uptime_s":211248},{"commit":"efc9857b8379","cpu_pct":5.38,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":157.2,"restarts":0,"service":"trader","state":"running","uptime_s":415706}],"cron":{"lab_ops":{"at":"2026-10-31T08:55:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T08:55:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-31T08:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":121,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T08:55:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5584407e6909","bundle_pending":null,"lab_bundle":"5584407e6909","last_ok":"2026-10-31T08:56:03+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
