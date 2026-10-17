# VPS · 2026-10-17 07:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 24m · restarts 6 · CPU 0.0% · mem 73 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 12h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 12h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 22m · restarts 3 · CPU 6.1% · mem 398 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 1h 27m · restarts 6 · CPU 1.7% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 1h 27m · restarts 6 · CPU 0.5% · mem 99 MiB of 256 MiB (39%)
- **research** running · up 1h 25m · restarts 6 · CPU 174.6% · mem 2482 MiB of 4608 MiB (54%)
- **trader** running (healthy) · up 20h 11m · restarts 0 · CPU 19.1% · mem 197 MiB of 256 MiB (77%)

## Disk
- data/: 5.89 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.7 of 95.8 GB used

## Checkout
- main @ 53d0d64 (code eae3e96) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-17 07:49 UTC (0m ago) · HEAD last moved 10-17 07:41 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer eae3e96 · dashboard 7d3ab9f · lab-api eae3e96 · lab-sync eae3e96 · research eae3e96 · trader a21d698 · main's code eae3e96

## Cron
- lab_ops: last 10-17 07:49 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 07:50 UTC (0m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-17 07:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 07:49 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 5bea16fd942b · Lab 5bea16fd942b · the same

## Research
- ON (default: default on) · queue 509 task(s), about 0.3 h · status 10-17 07:50 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T07:50:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"eae3e96","commit":"53d0d64","head_moved":"2026-10-17T07:41:28+00:00","last_fetch":"2026-10-17T07:49:50+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"eae3e96","dashboard":"7d3ab9f","lab-api":"eae3e96","lab-sync":"eae3e96","research":"eae3e96","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":72.9,"restarts":6,"service":"analyzer","state":"running","uptime_s":5054},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":563533},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.1,"restarts":0,"service":"db","state":"running","uptime_s":477519},{"commit":null,"cpu_pct":6.12,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":398.3,"restarts":3,"service":"harvester","state":"running","uptime_s":4921},{"commit":null,"cpu_pct":1.67,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":6,"service":"lab-api","state":"running","uptime_s":5224},{"commit":null,"cpu_pct":0.45,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":99.3,"restarts":6,"service":"lab-sync","state":"running","uptime_s":5226},{"commit":null,"cpu_pct":174.57,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2482.2,"restarts":6,"service":"research","state":"running","uptime_s":5153},{"commit":"a21d6984b525","cpu_pct":19.08,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":196.7,"restarts":0,"service":"trader","state":"running","uptime_s":72677}],"cron":{"lab_ops":{"at":"2026-10-17T07:49:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T07:50:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-17T07:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.89,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.3,"queue_tasks":509,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T07:50:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5bea16fd942b","bundle_pending":null,"lab_bundle":"5bea16fd942b","last_ok":"2026-10-17T07:49:47+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
