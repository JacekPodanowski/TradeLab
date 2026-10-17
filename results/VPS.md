# VPS · 2026-10-17 07:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 51m · restarts 6 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 6d 11h · restarts 0 · CPU 4.7% · mem 1 MiB of 64 MiB (1%)
- **db** running (healthy) · up 5d 12h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 49m · restarts 3 · CPU 6.2% · mem 386 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 54m · restarts 6 · CPU 0.8% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 54m · restarts 6 · CPU 0.0% · mem 85 MiB of 256 MiB (33%)
- **research** running · up 53m · restarts 6 · CPU 196.6% · mem 1907 MiB of 4608 MiB (41%)
- **trader** running (healthy) · up 19h 38m · restarts 0 · CPU 2.7% · mem 197 MiB of 256 MiB (77%)

## Disk
- data/: 5.88 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.7 of 95.8 GB used

## Checkout
- main @ a3676c5 (code eae3e96) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-17 07:16 UTC (0m ago) · HEAD last moved 10-17 07:09 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer eae3e96 · dashboard 7d3ab9f · lab-api eae3e96 · lab-sync eae3e96 · research eae3e96 · trader a21d698 · main's code eae3e96

## Cron
- lab_ops: last 10-17 07:16 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-17 07:15 UTC (2m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-17 07:07 UTC (10m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 07:16 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 5bea16fd942b · Lab 5bea16fd942b · the same

## Research
- ON (default: default on) · queue 650 task(s), about 0.4 h · status 10-17 07:17 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T07:17:10+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"eae3e96","commit":"a3676c5","head_moved":"2026-10-17T07:09:58+00:00","last_fetch":"2026-10-17T07:16:15+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"eae3e96","dashboard":"7d3ab9f","lab-api":"eae3e96","lab-sync":"eae3e96","research":"eae3e96","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":6,"service":"analyzer","state":"running","uptime_s":3080},{"commit":null,"cpu_pct":4.7,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":0.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":561559},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.4,"restarts":0,"service":"db","state":"running","uptime_s":475546},{"commit":null,"cpu_pct":6.19,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":385.9,"restarts":3,"service":"harvester","state":"running","uptime_s":2948},{"commit":null,"cpu_pct":0.84,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":6,"service":"lab-api","state":"running","uptime_s":3251},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":85.3,"restarts":6,"service":"lab-sync","state":"running","uptime_s":3253},{"commit":null,"cpu_pct":196.63,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1906.7,"restarts":6,"service":"research","state":"running","uptime_s":3180},{"commit":"a21d6984b525","cpu_pct":2.72,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":196.9,"restarts":0,"service":"trader","state":"running","uptime_s":70704}],"cron":{"lab_ops":{"at":"2026-10-17T07:16:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-17T07:15:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-17T07:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.88,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.4,"queue_tasks":650,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T07:17:11+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5bea16fd942b","bundle_pending":null,"lab_bundle":"5bea16fd942b","last_ok":"2026-10-17T07:16:14+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
