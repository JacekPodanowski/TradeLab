# VPS · 2026-10-29 08:53 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 34m · restarts 15 · CPU 0.0% · mem 86 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 10d 16h · restarts 0 · CPU 3.1% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 10h 37m · restarts 50 · CPU 0.2% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 10d 16h · restarts 0 · CPU 4.6% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 12m · restarts 1 · CPU 1.6% · mem 407 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 10h 38m · restarts 15 · CPU 0.2% · mem 62 MiB of 192 MiB (33%)
- **lab-sync** running · up 10h 38m · restarts 15 · CPU 0.0% · mem 138 MiB of 320 MiB (43%)
- **research** running · up 10h 37m · restarts 15 · CPU 0.0% · mem 556 MiB of 4096 MiB (14%)
- **trader** running (healthy) · up 2d 19h · restarts 0 · CPU 3.3% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 38.8 of 95.8 GB used

## Checkout
- main @ 993c5de (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-29 08:52 UTC (0m ago) · HEAD last moved 10-29 08:40 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 08:52 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-29 08:50 UTC (3m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-29 08:07 UTC (46m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 08:52 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader c561ddb608bc · Lab c561ddb608bc · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 08:52 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T08:53:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"993c5de","head_moved":"2026-10-29T08:40:46+00:00","last_fetch":"2026-10-29T08:52:14+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":86.5,"restarts":15,"service":"analyzer","state":"running","uptime_s":38091},{"commit":null,"cpu_pct":3.12,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":923259},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":38268},{"commit":null,"cpu_pct":4.61,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.8,"restarts":0,"service":"db","state":"running","uptime_s":923259},{"commit":null,"cpu_pct":1.64,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":407.2,"restarts":1,"service":"harvester","state":"running","uptime_s":749},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.5,"restarts":15,"service":"lab-api","state":"running","uptime_s":38306},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":138.1,"restarts":15,"service":"lab-sync","state":"running","uptime_s":38321},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":556.4,"restarts":15,"service":"research","state":"running","uptime_s":38267},{"commit":"efc9857b8379","cpu_pct":3.26,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.3,"restarts":0,"service":"trader","state":"running","uptime_s":242725}],"cron":{"lab_ops":{"at":"2026-10-29T08:52:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-29T08:50:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-29T08:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":38.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T08:52:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c561ddb608bc","bundle_pending":null,"lab_bundle":"c561ddb608bc","last_ok":"2026-10-29T08:52:11+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
