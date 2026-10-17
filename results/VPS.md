# VPS · 2026-10-17 06:33 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7m · restarts 6 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 6d 11h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 11h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 5m · restarts 3 · CPU 1.7% · mem 392 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 10m · restarts 6 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10m · restarts 6 · CPU 0.0% · mem 81 MiB of 256 MiB (31%)
- **research** running · up 8m · restarts 6 · CPU 101.6% · mem 1814 MiB of 4608 MiB (39%)
- **trader** running (healthy) · up 18h 54m · restarts 0 · CPU 0.3% · mem 200 MiB of 256 MiB (78%)

## Disk
- data/: 5.88 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.7 of 95.8 GB used

## Checkout
- main @ 3629b27 (code eae3e96) · behind main 0 (as of the last fetch) · 12 changed tracked file(s)
- last fetch 10-17 06:32 UTC (0m ago) · HEAD last moved 10-17 06:23 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer eae3e96 · dashboard 7d3ab9f · lab-api eae3e96 · lab-sync eae3e96 · research eae3e96 · trader a21d698 · main's code eae3e96

## Cron
- lab_ops: last 10-17 06:32 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-17 06:30 UTC (3m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-17 06:07 UTC (26m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 06:32 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 5bea16fd942b · Lab 5bea16fd942b · the same

## Research
- ON (default: default on) · queue 734 task(s), about 0.6 h · status 10-17 06:32 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T06:33:02+00:00","checkout":{"behind":0,"branch":"main","changed":12,"code_commit":"eae3e96","commit":"3629b27","head_moved":"2026-10-17T06:23:05+00:00","last_fetch":"2026-10-17T06:32:25+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"eae3e96","dashboard":"7d3ab9f","lab-api":"eae3e96","lab-sync":"eae3e96","research":"eae3e96","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":6,"service":"analyzer","state":"running","uptime_s":433},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":558912},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.4,"restarts":0,"service":"db","state":"running","uptime_s":472899},{"commit":null,"cpu_pct":1.7,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":392.0,"restarts":3,"service":"harvester","state":"running","uptime_s":300},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":6,"service":"lab-api","state":"running","uptime_s":604},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":80.6,"restarts":6,"service":"lab-sync","state":"running","uptime_s":606},{"commit":null,"cpu_pct":101.61,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1814.5,"restarts":6,"service":"research","state":"running","uptime_s":532},{"commit":"a21d6984b525","cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":199.5,"restarts":0,"service":"trader","state":"running","uptime_s":68057}],"cron":{"lab_ops":{"at":"2026-10-17T06:32:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-17T06:30:02+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-17T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.88,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.6,"queue_tasks":734,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T06:32:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5bea16fd942b","bundle_pending":null,"lab_bundle":"5bea16fd942b","last_ok":"2026-10-17T06:32:23+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
