# VPS · 2026-10-29 05:23 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 4m · restarts 15 · CPU 0.0% · mem 83 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 10d 12h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 7h 7m · restarts 50 · CPU 0.2% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 10d 12h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 11m · restarts 13 · CPU 1.8% · mem 405 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 7h 8m · restarts 15 · CPU 0.2% · mem 62 MiB of 192 MiB (33%)
- **lab-sync** running · up 7h 8m · restarts 15 · CPU 0.0% · mem 127 MiB of 320 MiB (40%)
- **research** running · up 7h 7m · restarts 15 · CPU 0.0% · mem 556 MiB of 4096 MiB (14%)
- **trader** running (healthy) · up 2d 15h · restarts 0 · CPU 3.3% · mem 191 MiB of 512 MiB (37%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 38.7 of 95.8 GB used

## Checkout
- main @ db04470 (code 8e000b2) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-29 05:22 UTC (0m ago) · HEAD last moved 10-29 05:16 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 05:22 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-29 05:20 UTC (2m ago), exit 0, 3.3 s
- trader_autodeploy: last 10-29 05:07 UTC (16m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 05:22 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 05:22 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T05:23:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"8e000b2","commit":"db04470","head_moved":"2026-10-29T05:16:32+00:00","last_fetch":"2026-10-29T05:22:48+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":83.2,"restarts":15,"service":"analyzer","state":"running","uptime_s":25492},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":910659},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":25668},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.7,"restarts":0,"service":"db","state":"running","uptime_s":910659},{"commit":null,"cpu_pct":1.83,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":404.7,"restarts":13,"service":"harvester","state":"running","uptime_s":698},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.5,"restarts":15,"service":"lab-api","state":"running","uptime_s":25707},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":126.6,"restarts":15,"service":"lab-sync","state":"running","uptime_s":25721},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":555.9,"restarts":15,"service":"research","state":"running","uptime_s":25667},{"commit":"efc9857b8379","cpu_pct":3.28,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.2,"restarts":0,"service":"trader","state":"running","uptime_s":230125}],"cron":{"lab_ops":{"at":"2026-10-29T05:22:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-29T05:20:05+00:00","exit":0,"seconds":3.3},"trader_autodeploy":{"at":"2026-10-29T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":38.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T05:22:35+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-29T05:22:45+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
