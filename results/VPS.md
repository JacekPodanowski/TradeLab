# VPS · 2026-10-18 00:09 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 16m · restarts 0 · CPU 0.0% · mem 146 MiB of 1536 MiB (9%)
- **autoheal** running (healthy) · up 7d 4h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 3h 15m · restarts 0 · CPU 0.3% · mem 114 MiB of 256 MiB (45%)
- **db** running (healthy) · up 3h 21m · restarts 0 · CPU 17.1% · mem 28 MiB of 128 MiB (22%)
- **harvester** running · up 26m · restarts 2 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 3h 16m · restarts 0 · CPU 0.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 16m · restarts 0 · CPU 0.0% · mem 118 MiB of 256 MiB (46%)
- **research** running · up 3h 16m · restarts 0 · CPU 97.4% · mem 399 MiB of 4608 MiB (9%)
- **trader** running (healthy) · up 3h 16m · restarts 0 · CPU 1.0% · mem 176 MiB of 256 MiB (69%)

## Disk
- data/: 6.07 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.9 of 95.8 GB used

## Checkout
- main @ 9b9a396 (code 8abf675) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-18 00:08 UTC (0m ago) · HEAD last moved 10-18 00:01 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 8abf675 · dashboard 8abf675 · lab-api 8abf675 · lab-sync 8abf675 · research 8abf675 · trader a21d698 · main's code 8abf675

## Cron
- lab_ops: last 10-18 00:08 UTC (1m ago), exit 0, 1.0 s
- lab_watchdog: last 10-18 00:05 UTC (4m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-18 00:07 UTC (1m ago), exit 0, 3.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 00:08 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader b55e5fb507fb · Lab b55e5fb507fb · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 00:07 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T00:09:02+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"8abf675","commit":"9b9a396","head_moved":"2026-10-18T00:01:09+00:00","last_fetch":"2026-10-18T00:08:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8abf675","dashboard":"8abf675","lab-api":"8abf675","lab-sync":"8abf675","research":"8abf675","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":145.7,"restarts":0,"service":"analyzer","state":"running","uptime_s":11775},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":622271},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":114.0,"restarts":0,"service":"dashboard","state":"running","uptime_s":11748},{"commit":null,"cpu_pct":17.12,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.5,"restarts":0,"service":"db","state":"running","uptime_s":12065},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":12.0,"restarts":2,"service":"harvester","state":"running","uptime_s":1584},{"commit":null,"cpu_pct":0.5,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":0,"service":"lab-api","state":"running","uptime_s":11775},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":117.8,"restarts":0,"service":"lab-sync","state":"running","uptime_s":11775},{"commit":null,"cpu_pct":97.43,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":399.0,"restarts":0,"service":"research","state":"running","uptime_s":11775},{"commit":"a21d6984b525","cpu_pct":0.96,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":176.1,"restarts":0,"service":"trader","state":"running","uptime_s":11775}],"cron":{"lab_ops":{"at":"2026-10-18T00:08:02+00:00","exit":0,"seconds":1.0},"lab_watchdog":{"at":"2026-10-18T00:05:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-18T00:07:05+00:00","exit":0,"seconds":3.4}},"disk":{"data_gb":6.07,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T00:07:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b55e5fb507fb","bundle_pending":null,"lab_bundle":"b55e5fb507fb","last_ok":"2026-10-18T00:08:25+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
