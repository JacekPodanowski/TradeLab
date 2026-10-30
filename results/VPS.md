# VPS · 2026-10-30 17:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 19h · restarts 15 · CPU 0.0% · mem 180 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 12d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 19h · restarts 50 · CPU 1.4% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 12d 1h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (31%)
- **harvester** running · up 36m · restarts 21 · CPU 22.4% · mem 380 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 1d 19h · restarts 15 · CPU 0.2% · mem 17 MiB of 192 MiB (9%)
- **lab-sync** running · up 1d 19h · restarts 15 · CPU 0.0% · mem 206 MiB of 320 MiB (64%)
- **research** running · up 1d 19h · restarts 15 · CPU 0.0% · mem 842 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 4d 4h · restarts 0 · CPU 126.2% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.5 of 95.8 GB used

## Checkout
- main @ 75112da (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-30 17:44 UTC (0m ago) · HEAD last moved 10-30 17:38 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 17:44 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-30 17:45 UTC (-1m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-30 17:07 UTC (37m ago), exit 0, 5.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 17:44 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 17:45 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T17:45:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"75112da","head_moved":"2026-10-30T17:38:26+00:00","last_fetch":"2026-10-30T17:44:47+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":180.0,"restarts":15,"service":"analyzer","state":"running","uptime_s":156411},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1041579},{"commit":null,"cpu_pct":1.45,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":156587},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.1,"restarts":0,"service":"db","state":"running","uptime_s":1041579},{"commit":null,"cpu_pct":22.45,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":380.4,"restarts":21,"service":"harvester","state":"running","uptime_s":2175},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":17.4,"restarts":15,"service":"lab-api","state":"running","uptime_s":156626},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":206.1,"restarts":15,"service":"lab-sync","state":"running","uptime_s":156640},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":842.2,"restarts":15,"service":"research","state":"running","uptime_s":156586},{"commit":"efc9857b8379","cpu_pct":126.17,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.6,"restarts":0,"service":"trader","state":"running","uptime_s":361045}],"cron":{"lab_ops":{"at":"2026-10-30T17:44:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-30T17:45:04+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-30T17:07:07+00:00","exit":0,"seconds":5.4}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T17:45:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T17:44:45+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
