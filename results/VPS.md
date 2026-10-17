# VPS · 2026-10-17 16:06 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 38m · restarts 0 · CPU 0.0% · mem 72 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 20h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 20h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 33m · restarts 7 · CPU 1.5% · mem 382 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 38m · restarts 0 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 38m · restarts 0 · CPU 0.0% · mem 86 MiB of 256 MiB (34%)
- **research** running · up 38m · restarts 0 · CPU 318.4% · mem 2175 MiB of 4608 MiB (47%)
- **trader** running (healthy) · up 38m · restarts 0 · CPU 0.3% · mem 178 MiB of 256 MiB (70%)

## Disk
- data/: 6.06 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.8 of 95.8 GB used

## Checkout
- main @ e48b3c2 (code 93ccc8d) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-17 16:05 UTC (0m ago) · HEAD last moved 10-17 15:59 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 93ccc8d · dashboard 7d3ab9f · lab-api 93ccc8d · lab-sync 93ccc8d · research 93ccc8d · trader a21d698 · main's code 93ccc8d

## Cron
- lab_ops: last 10-17 16:05 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 16:05 UTC (1m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-17 15:07 UTC (59m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 16:05 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader b55e5fb507fb · Lab b55e5fb507fb · the same

## Research
- ON (default: default on) · queue 74 task(s), about 0.0 h · status 10-17 16:06 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T16:06:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"93ccc8d","commit":"e48b3c2","head_moved":"2026-10-17T15:59:08+00:00","last_fetch":"2026-10-17T16:05:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"93ccc8d","dashboard":"7d3ab9f","lab-api":"93ccc8d","lab-sync":"93ccc8d","research":"93ccc8d","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":72.2,"restarts":0,"service":"analyzer","state":"running","uptime_s":2298},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":593291},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.4,"restarts":0,"service":"db","state":"running","uptime_s":507278},{"commit":null,"cpu_pct":1.47,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":381.8,"restarts":7,"service":"harvester","state":"running","uptime_s":5622},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":0,"service":"lab-api","state":"running","uptime_s":2298},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":86.1,"restarts":0,"service":"lab-sync","state":"running","uptime_s":2298},{"commit":null,"cpu_pct":318.45,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2175.0,"restarts":0,"service":"research","state":"running","uptime_s":2298},{"commit":"a21d6984b525","cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":178.2,"restarts":0,"service":"trader","state":"running","uptime_s":2298}],"cron":{"lab_ops":{"at":"2026-10-17T16:05:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T16:05:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-17T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.06,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.8},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":74,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T16:06:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b55e5fb507fb","bundle_pending":null,"lab_bundle":"b55e5fb507fb","last_ok":"2026-10-17T16:05:24+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
