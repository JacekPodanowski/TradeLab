# VPS · 2026-10-29 02:49 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 30m · restarts 15 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 10d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4h 33m · restarts 50 · CPU 28.8% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 10d 10h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 38m · restarts 11 · CPU 5.5% · mem 394 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 4h 34m · restarts 15 · CPU 0.4% · mem 64 MiB of 192 MiB (34%)
- **lab-sync** running · up 4h 34m · restarts 15 · CPU 0.7% · mem 121 MiB of 320 MiB (38%)
- **research** running · up 4h 33m · restarts 15 · CPU 0.0% · mem 464 MiB of 4096 MiB (11%)
- **trader** running (healthy) · up 2d 13h · restarts 0 · CPU 45.9% · mem 191 MiB of 512 MiB (37%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 37.7 of 95.8 GB used

## Checkout
- main @ 68e1258 (code 8e000b2) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-29 02:48 UTC (0m ago) · HEAD last moved 10-29 02:40 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 02:48 UTC (0m ago), exit 0, 0.2 s
- lab_watchdog: last 10-29 02:45 UTC (4m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-29 02:07 UTC (42m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 02:48 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 02:48 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T02:49:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"8e000b2","commit":"68e1258","head_moved":"2026-10-29T02:40:09+00:00","last_fetch":"2026-10-29T02:48:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":75.8,"restarts":15,"service":"analyzer","state":"running","uptime_s":16251},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":901419},{"commit":null,"cpu_pct":28.84,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.8,"restarts":50,"service":"dashboard","state":"running","uptime_s":16428},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.4,"restarts":0,"service":"db","state":"running","uptime_s":901419},{"commit":null,"cpu_pct":5.47,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":393.9,"restarts":11,"service":"harvester","state":"running","uptime_s":2286},{"commit":null,"cpu_pct":0.42,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.4,"restarts":15,"service":"lab-api","state":"running","uptime_s":16466},{"commit":null,"cpu_pct":0.7,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":120.9,"restarts":15,"service":"lab-sync","state":"running","uptime_s":16481},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":464.0,"restarts":15,"service":"research","state":"running","uptime_s":16427},{"commit":"efc9857b8379","cpu_pct":45.86,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.4,"restarts":0,"service":"trader","state":"running","uptime_s":220885}],"cron":{"lab_ops":{"at":"2026-10-29T02:48:03+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-29T02:45:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-29T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":37.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T02:48:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-29T02:48:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
