# VPS · 2026-10-31 18:16 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 19h · restarts 15 · CPU 0.0% · mem 204 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 13d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 20h · restarts 50 · CPU 1.0% · mem 96 MiB of 256 MiB (38%)
- **db** running (healthy) · up 13d 1h · restarts 0 · CPU 0.0% · mem 35 MiB of 128 MiB (28%)
- **harvester** running · up 1h 20m · restarts 7 · CPU 8.7% · mem 390 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 2d 20h · restarts 15 · CPU 1.0% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 20h · restarts 15 · CPU 0.2% · mem 298 MiB of 384 MiB (78%)
- **research** running · up 2d 20h · restarts 15 · CPU 103.3% · mem 1030 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 5d 4h · restarts 0 · CPU 2.0% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.9 of 95.8 GB used

## Checkout
- main @ f8fc12a (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-31 18:15 UTC (0m ago) · HEAD last moved 10-31 18:00 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 18:15 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 18:15 UTC (0m ago), exit 0, 4.2 s
- trader_autodeploy: last 10-31 18:07 UTC (9m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 18:15 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 39b887a26866 · Lab 39b887a26866 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 18:15 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T18:16:04+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"f8fc12a","head_moved":"2026-10-31T18:00:16+00:00","last_fetch":"2026-10-31T18:15:11+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":204.4,"restarts":15,"service":"analyzer","state":"running","uptime_s":244673},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1129841},{"commit":null,"cpu_pct":1.04,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":96.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":244850},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.3,"restarts":0,"service":"db","state":"running","uptime_s":1129841},{"commit":null,"cpu_pct":8.74,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":390.3,"restarts":7,"service":"harvester","state":"running","uptime_s":4832},{"commit":null,"cpu_pct":1.02,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.1,"restarts":15,"service":"lab-api","state":"running","uptime_s":244888},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":298.3,"restarts":15,"service":"lab-sync","state":"running","uptime_s":244903},{"commit":null,"cpu_pct":103.34,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1030.1,"restarts":15,"service":"research","state":"running","uptime_s":244849},{"commit":"efc9857b8379","cpu_pct":2.0,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.7,"restarts":0,"service":"trader","state":"running","uptime_s":449307}],"cron":{"lab_ops":{"at":"2026-10-31T18:15:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T18:15:08+00:00","exit":0,"seconds":4.2},"trader_autodeploy":{"at":"2026-10-31T18:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T18:15:19+00:00"},"trader":{"broker_connected":true,"bundle_applied":"39b887a26866","bundle_pending":null,"lab_bundle":"39b887a26866","last_ok":"2026-10-31T18:15:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
