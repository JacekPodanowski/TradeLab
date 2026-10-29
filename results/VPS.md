# VPS · 2026-10-29 00:48 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 29m · restarts 15 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 10d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 32m · restarts 50 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 10d 8h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 7m · restarts 10 · CPU 2.0% · mem 404 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 2h 33m · restarts 15 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 2h 33m · restarts 15 · CPU 0.0% · mem 122 MiB of 256 MiB (48%)
- **research** running · up 2h 32m · restarts 15 · CPU 13.2% · mem 453 MiB of 4096 MiB (11%)
- **trader** running (healthy) · up 2d 11h · restarts 0 · CPU 2.0% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 37.7 of 95.8 GB used

## Checkout
- main @ 1a5f870 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-29 00:47 UTC (0m ago) · HEAD last moved 10-29 00:35 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 00:47 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-29 00:45 UTC (3m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-29 00:07 UTC (41m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 00:47 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 00:48 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T00:48:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"1a5f870","head_moved":"2026-10-29T00:35:20+00:00","last_fetch":"2026-10-29T00:47:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":75.8,"restarts":15,"service":"analyzer","state":"running","uptime_s":8992},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":894160},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.8,"restarts":50,"service":"dashboard","state":"running","uptime_s":9169},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.4,"restarts":0,"service":"db","state":"running","uptime_s":894160},{"commit":null,"cpu_pct":1.99,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":404.5,"restarts":10,"service":"harvester","state":"running","uptime_s":438},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.4,"restarts":15,"service":"lab-api","state":"running","uptime_s":9207},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":121.7,"restarts":15,"service":"lab-sync","state":"running","uptime_s":9222},{"commit":null,"cpu_pct":13.21,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":453.0,"restarts":15,"service":"research","state":"running","uptime_s":9168},{"commit":"efc9857b8379","cpu_pct":2.01,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.8,"restarts":0,"service":"trader","state":"running","uptime_s":213626}],"cron":{"lab_ops":{"at":"2026-10-29T00:47:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-29T00:45:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-29T00:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":37.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T00:48:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-29T00:47:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
