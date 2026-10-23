# VPS · 2026-10-23 13:27 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 23h 11m · restarts 4 · CPU 0.0% · mem 165 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 21h · restarts 0 · CPU 7.2% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 23h 15m · restarts 26 · CPU 0.2% · mem 22 MiB of 256 MiB (8%)
- **db** running (healthy) · up 4d 21h · restarts 0 · CPU 0.0% · mem 34 MiB of 128 MiB (26%)
- **harvester** running · up 1h 7m · restarts 21 · CPU 3.4% · mem 390 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 23h 15m · restarts 4 · CPU 3.7% · mem 57 MiB of 256 MiB (22%)
- **lab-sync** running · up 23h 16m · restarts 4 · CPU 0.0% · mem 128 MiB of 256 MiB (50%)
- **research** running · up 23h 15m · restarts 4 · CPU 106.6% · mem 861 MiB of 6144 MiB (14%)
- **trader** running (healthy) · up 1d 3h · restarts 0 · CPU 15.7% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ 7b2f6db (code ed836c7) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-23 13:26 UTC (0m ago) · HEAD last moved 10-23 13:19 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 13:26 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 13:25 UTC (1m ago), exit 0, 2.9 s
- trader_autodeploy: last 10-23 13:07 UTC (19m ago), exit 0, 4.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 13:26 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 13:26 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T13:27:01+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"ed836c7","commit":"7b2f6db","head_moved":"2026-10-23T13:19:05+00:00","last_fetch":"2026-10-23T13:26:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":165.3,"restarts":4,"service":"analyzer","state":"running","uptime_s":83469},{"commit":null,"cpu_pct":7.16,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":421298},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":21.5,"restarts":26,"service":"dashboard","state":"running","uptime_s":83735},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":33.8,"restarts":0,"service":"db","state":"running","uptime_s":421298},{"commit":null,"cpu_pct":3.37,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":390.2,"restarts":21,"service":"harvester","state":"running","uptime_s":4026},{"commit":null,"cpu_pct":3.66,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":57.0,"restarts":4,"service":"lab-api","state":"running","uptime_s":83734},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":127.5,"restarts":4,"service":"lab-sync","state":"running","uptime_s":83766},{"commit":null,"cpu_pct":106.57,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":861.2,"restarts":4,"service":"research","state":"running","uptime_s":83725},{"commit":"efc9857b8379","cpu_pct":15.65,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.6,"restarts":0,"service":"trader","state":"running","uptime_s":97513}],"cron":{"lab_ops":{"at":"2026-10-23T13:26:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T13:25:04+00:00","exit":0,"seconds":2.9},"trader_autodeploy":{"at":"2026-10-23T13:07:05+00:00","exit":0,"seconds":4.5}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T13:26:08+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T13:26:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
