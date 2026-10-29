# VPS · 2026-10-29 02:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 46m · restarts 15 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 10d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3h 49m · restarts 50 · CPU 15.0% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 10d 9h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (32%)
- **harvester** running · up 1h 24m · restarts 10 · CPU 8.9% · mem 388 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 3h 50m · restarts 15 · CPU 1.1% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 3h 50m · restarts 15 · CPU 0.0% · mem 123 MiB of 320 MiB (38%)
- **research** running · up 3h 49m · restarts 15 · CPU 0.0% · mem 458 MiB of 4096 MiB (11%)
- **trader** running (healthy) · up 2d 12h · restarts 0 · CPU 3.9% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 37.7 of 95.8 GB used

## Checkout
- main @ 1c1e7f3 (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-29 02:04 UTC (0m ago) · HEAD last moved 10-29 01:52 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 02:04 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-29 02:05 UTC (0m ago), exit 0, 3.8 s
- trader_autodeploy: last 10-29 01:07 UTC (58m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 02:04 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 02:04 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T02:05:06+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"1c1e7f3","head_moved":"2026-10-29T01:52:45+00:00","last_fetch":"2026-10-29T02:04:23+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":75.8,"restarts":15,"service":"analyzer","state":"running","uptime_s":13615},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":898783},{"commit":null,"cpu_pct":14.98,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.8,"restarts":50,"service":"dashboard","state":"running","uptime_s":13792},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.5,"restarts":0,"service":"db","state":"running","uptime_s":898783},{"commit":null,"cpu_pct":8.88,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":388.5,"restarts":10,"service":"harvester","state":"running","uptime_s":5061},{"commit":null,"cpu_pct":1.11,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.4,"restarts":15,"service":"lab-api","state":"running","uptime_s":13830},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":122.7,"restarts":15,"service":"lab-sync","state":"running","uptime_s":13845},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":458.3,"restarts":15,"service":"research","state":"running","uptime_s":13791},{"commit":"efc9857b8379","cpu_pct":3.87,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.3,"restarts":0,"service":"trader","state":"running","uptime_s":218249}],"cron":{"lab_ops":{"at":"2026-10-29T02:04:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-29T02:05:06+00:00","exit":0,"seconds":3.8},"trader_autodeploy":{"at":"2026-10-29T01:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":37.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T02:04:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-29T02:04:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
