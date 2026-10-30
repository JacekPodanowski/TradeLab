# VPS · 2026-10-30 03:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 5h · restarts 15 · CPU 0.0% · mem 18 MiB of 3008 MiB (1%)
- **autoheal** running (healthy) · up 11d 11h · restarts 0 · CPU 3.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 5h · restarts 50 · CPU 0.3% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 11d 11h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (31%)
- **harvester** running · up 2h 18m · restarts 12 · CPU 83.0% · mem 584 MiB of 1152 MiB (51%)
- **lab-api** running (healthy) · up 1d 5h · restarts 15 · CPU 0.7% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 1d 5h · restarts 15 · CPU 0.0% · mem 181 MiB of 320 MiB (56%)
- **research** running · up 1d 5h · restarts 15 · CPU 0.0% · mem 782 MiB of 4096 MiB (19%)
- **trader** running (healthy) · up 3d 14h · restarts 0 · CPU 9.7% · mem 189 MiB of 512 MiB (37%)

## Disk
- data/: 6.49 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.0 of 95.8 GB used

## Checkout
- main @ cbfc389 (code 8e000b2) · behind main 0 (as of the last fetch) · 13 changed tracked file(s)
- last fetch 10-30 03:38 UTC (0m ago) · HEAD last moved 10-30 03:32 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 03:38 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 03:35 UTC (3m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-30 03:07 UTC (32m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 03:38 UTC (0m ago)) · broker connected · 18 position(s), 0 order(s)
- bundle: Trader 354b5a7c9bcb · Lab 354b5a7c9bcb · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 03:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T03:39:02+00:00","checkout":{"behind":0,"branch":"main","changed":13,"code_commit":"8e000b2","commit":"cbfc389","head_moved":"2026-10-30T03:32:07+00:00","last_fetch":"2026-10-30T03:38:34+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":17.6,"restarts":15,"service":"analyzer","state":"running","uptime_s":105651},{"commit":null,"cpu_pct":2.99,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":990819},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":105828},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.3,"restarts":0,"service":"db","state":"running","uptime_s":990819},{"commit":null,"cpu_pct":83.04,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":584.3,"restarts":12,"service":"harvester","state":"running","uptime_s":8303},{"commit":null,"cpu_pct":0.72,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.8,"restarts":15,"service":"lab-api","state":"running","uptime_s":105866},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":180.8,"restarts":15,"service":"lab-sync","state":"running","uptime_s":105881},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":782.2,"restarts":15,"service":"research","state":"running","uptime_s":105827},{"commit":"efc9857b8379","cpu_pct":9.68,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":188.9,"restarts":0,"service":"trader","state":"running","uptime_s":310285}],"cron":{"lab_ops":{"at":"2026-10-30T03:38:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T03:35:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-30T03:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.49,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T03:38:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"354b5a7c9bcb","bundle_pending":null,"lab_bundle":"354b5a7c9bcb","last_ok":"2026-10-30T03:38:32+00:00","mode":"<hidden>","online":true,"orders":0,"positions":18,"role":"primary"}}
```
