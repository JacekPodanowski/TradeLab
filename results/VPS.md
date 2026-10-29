# VPS · 2026-10-29 06:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 11m · restarts 15 · CPU 0.0% · mem 83 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 10d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 8h 14m · restarts 50 · CPU 0.4% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 10d 14h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 4m · restarts 0 · CPU 29.0% · mem 858 MiB of 1152 MiB (75%)
- **lab-api** running (healthy) · up 8h 15m · restarts 15 · CPU 0.2% · mem 62 MiB of 192 MiB (33%)
- **lab-sync** running · up 8h 15m · restarts 15 · CPU 0.1% · mem 133 MiB of 320 MiB (42%)
- **research** running · up 8h 14m · restarts 15 · CPU 0.1% · mem 559 MiB of 4096 MiB (14%)
- **trader** running (healthy) · up 2d 17h · restarts 0 · CPU 3.5% · mem 191 MiB of 512 MiB (37%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 38.8 of 95.8 GB used

## Checkout
- main @ 496500e (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-29 06:29 UTC (0m ago) · HEAD last moved 10-29 06:26 UTC (3m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 06:30 UTC (0m ago), exit 0, 0.0 s
- lab_watchdog: last 10-29 06:30 UTC (0m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-29 06:07 UTC (23m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 06:29 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 06:29 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T06:30:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"496500e","head_moved":"2026-10-29T06:26:42+00:00","last_fetch":"2026-10-29T06:29:49+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":83.2,"restarts":15,"service":"analyzer","state":"running","uptime_s":29512},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":914680},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":29689},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.7,"restarts":0,"service":"db","state":"running","uptime_s":914680},{"commit":null,"cpu_pct":28.96,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":858.3,"restarts":0,"service":"harvester","state":"running","uptime_s":290},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.5,"restarts":15,"service":"lab-api","state":"running","uptime_s":29727},{"commit":null,"cpu_pct":0.11,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":133.2,"restarts":15,"service":"lab-sync","state":"running","uptime_s":29742},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":558.8,"restarts":15,"service":"research","state":"running","uptime_s":29688},{"commit":"efc9857b8379","cpu_pct":3.51,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.3,"restarts":0,"service":"trader","state":"running","uptime_s":234146}],"cron":{"lab_ops":{"at":"2026-10-29T06:30:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-29T06:30:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-29T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":38.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T06:29:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-29T06:29:47+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
