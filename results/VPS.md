# VPS · 2026-10-31 17:43 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 19h · restarts 15 · CPU 0.0% · mem 204 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 13d 1h · restarts 0 · CPU 14.2% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 19h · restarts 50 · CPU 0.9% · mem 96 MiB of 256 MiB (38%)
- **db** running (healthy) · up 13d 1h · restarts 0 · CPU 0.0% · mem 35 MiB of 128 MiB (28%)
- **harvester** running · up 47m · restarts 7 · CPU 6.3% · mem 459 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 2d 19h · restarts 15 · CPU 0.6% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 19h · restarts 15 · CPU 0.0% · mem 294 MiB of 384 MiB (77%)
- **research** running · up 2d 19h · restarts 15 · CPU 0.0% · mem 966 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 5d 4h · restarts 0 · CPU 1.4% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.9 of 95.8 GB used

## Checkout
- main @ 37df4a2 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-31 17:42 UTC (0m ago) · HEAD last moved 10-31 17:28 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 17:42 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 17:40 UTC (2m ago), exit 0, 4.6 s
- trader_autodeploy: last 10-31 17:07 UTC (35m ago), exit 0, 6.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 17:42 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 39b887a26866 · Lab 39b887a26866 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 17:42 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T17:43:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"37df4a2","head_moved":"2026-10-31T17:28:28+00:00","last_fetch":"2026-10-31T17:42:10+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":204.4,"restarts":15,"service":"analyzer","state":"running","uptime_s":242691},{"commit":null,"cpu_pct":14.25,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1127859},{"commit":null,"cpu_pct":0.93,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":96.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":242868},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.3,"restarts":0,"service":"db","state":"running","uptime_s":1127859},{"commit":null,"cpu_pct":6.35,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":459.3,"restarts":7,"service":"harvester","state":"running","uptime_s":2850},{"commit":null,"cpu_pct":0.57,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.1,"restarts":15,"service":"lab-api","state":"running","uptime_s":242906},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":294.5,"restarts":15,"service":"lab-sync","state":"running","uptime_s":242921},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":966.0,"restarts":15,"service":"research","state":"running","uptime_s":242867},{"commit":"efc9857b8379","cpu_pct":1.36,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.1,"restarts":0,"service":"trader","state":"running","uptime_s":447325}],"cron":{"lab_ops":{"at":"2026-10-31T17:42:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T17:40:06+00:00","exit":0,"seconds":4.6},"trader_autodeploy":{"at":"2026-10-31T17:07:08+00:00","exit":0,"seconds":6.8}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T17:42:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"39b887a26866","bundle_pending":null,"lab_bundle":"39b887a26866","last_ok":"2026-10-31T17:42:08+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
