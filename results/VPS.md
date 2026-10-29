# VPS · 2026-10-29 05:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 26m · restarts 15 · CPU 0.0% · mem 83 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 10d 13h · restarts 0 · CPU 5.5% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 7h 29m · restarts 50 · CPU 46.0% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 10d 13h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 33m · restarts 13 · CPU 4.9% · mem 403 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 7h 30m · restarts 15 · CPU 0.6% · mem 62 MiB of 192 MiB (33%)
- **lab-sync** running · up 7h 30m · restarts 15 · CPU 0.0% · mem 128 MiB of 320 MiB (40%)
- **research** running · up 7h 29m · restarts 15 · CPU 111.7% · mem 966 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 2d 16h · restarts 0 · CPU 98.4% · mem 191 MiB of 512 MiB (37%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 38.7 of 95.8 GB used

## Checkout
- main @ ef36b10 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-29 05:44 UTC (0m ago) · HEAD last moved 10-29 05:32 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 05:44 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-29 05:45 UTC (0m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-29 05:07 UTC (38m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 05:44 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 05:44 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T05:45:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"ef36b10","head_moved":"2026-10-29T05:32:17+00:00","last_fetch":"2026-10-29T05:44:46+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":83.2,"restarts":15,"service":"analyzer","state":"running","uptime_s":26812},{"commit":null,"cpu_pct":5.54,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":911980},{"commit":null,"cpu_pct":46.04,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":26989},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.7,"restarts":0,"service":"db","state":"running","uptime_s":911980},{"commit":null,"cpu_pct":4.86,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":402.8,"restarts":13,"service":"harvester","state":"running","uptime_s":2019},{"commit":null,"cpu_pct":0.6,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.5,"restarts":15,"service":"lab-api","state":"running","uptime_s":27027},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":128.4,"restarts":15,"service":"lab-sync","state":"running","uptime_s":27042},{"commit":null,"cpu_pct":111.7,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":966.3,"restarts":15,"service":"research","state":"running","uptime_s":26988},{"commit":"efc9857b8379","cpu_pct":98.36,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.3,"restarts":0,"service":"trader","state":"running","uptime_s":231446}],"cron":{"lab_ops":{"at":"2026-10-29T05:44:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-29T05:45:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-29T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":38.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T05:44:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-29T05:44:44+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
