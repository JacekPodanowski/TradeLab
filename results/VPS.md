# VPS · 2026-10-23 02:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 12h 22m · restarts 4 · CPU 0.0% · mem 15 MiB of 3008 MiB (1%)
- **autoheal** running (healthy) · up 4d 10h · restarts 0 · CPU 5.4% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 12h 26m · restarts 26 · CPU 0.2% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 4d 10h · restarts 0 · CPU 0.0% · mem 22 MiB of 128 MiB (17%)
- **harvester** running · up 18m · restarts 17 · CPU 7.2% · mem 405 MiB of 1024 MiB (40%)
- **lab-api** running (healthy) · up 12h 26m · restarts 4 · CPU 0.7% · mem 16 MiB of 256 MiB (6%)
- **lab-sync** running · up 12h 27m · restarts 4 · CPU 0.0% · mem 120 MiB of 256 MiB (47%)
- **research** running · up 12h 26m · restarts 4 · CPU 0.0% · mem 452 MiB of 6144 MiB (7%)
- **trader** running (healthy) · up 16h 16m · restarts 0 · CPU 4.2% · mem 188 MiB of 512 MiB (37%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.3 of 95.8 GB used

## Checkout
- main @ 2762169 (code ed836c7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-23 02:37 UTC (0m ago) · HEAD last moved 10-23 02:33 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 02:37 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 02:35 UTC (2m ago), exit 0, 3.6 s
- trader_autodeploy: last 10-23 02:07 UTC (31m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 02:37 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 02:37 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T02:38:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"ed836c7","commit":"2762169","head_moved":"2026-10-23T02:33:06+00:00","last_fetch":"2026-10-23T02:37:19+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":15.2,"restarts":4,"service":"analyzer","state":"running","uptime_s":44529},{"commit":null,"cpu_pct":5.42,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":382358},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.1,"restarts":26,"service":"dashboard","state":"running","uptime_s":44795},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":21.6,"restarts":0,"service":"db","state":"running","uptime_s":382358},{"commit":null,"cpu_pct":7.15,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":405.4,"restarts":17,"service":"harvester","state":"running","uptime_s":1106},{"commit":null,"cpu_pct":0.66,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.6,"restarts":4,"service":"lab-api","state":"running","uptime_s":44794},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":120.4,"restarts":4,"service":"lab-sync","state":"running","uptime_s":44826},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":451.8,"restarts":4,"service":"research","state":"running","uptime_s":44785},{"commit":"efc9857b8379","cpu_pct":4.23,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":187.7,"restarts":0,"service":"trader","state":"running","uptime_s":58573}],"cron":{"lab_ops":{"at":"2026-10-23T02:37:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T02:35:05+00:00","exit":0,"seconds":3.6},"trader_autodeploy":{"at":"2026-10-23T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T02:37:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T02:37:17+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
