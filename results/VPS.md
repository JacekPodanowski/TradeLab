# VPS · 2026-10-17 22:19 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 26m · restarts 0 · CPU 0.0% · mem 141 MiB of 1536 MiB (9%)
- **autoheal** running (healthy) · up 7d 3h · restarts 0 · CPU 2.8% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 1h 26m · restarts 0 · CPU 0.2% · mem 117 MiB of 256 MiB (46%)
- **db** running (healthy) · up 1h 31m · restarts 0 · CPU 0.0% · mem 28 MiB of 128 MiB (22%)
- **harvester** running · up 0m · restarts 0 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 1h 26m · restarts 0 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 26m · restarts 0 · CPU 0.0% · mem 100 MiB of 256 MiB (39%)
- **research** running · up 1h 26m · restarts 0 · CPU 0.0% · mem 210 MiB of 4608 MiB (5%)
- **trader** running (healthy) · up 1h 26m · restarts 0 · CPU 0.3% · mem 173 MiB of 256 MiB (68%)

## Disk
- data/: 6.07 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.9 of 95.8 GB used

## Checkout
- main @ cafeb11 (code 8abf675) · behind main 0 (as of the last fetch) · 19 changed tracked file(s)
- last fetch 10-17 22:19 UTC (0m ago) · HEAD last moved 10-17 22:18 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer 8abf675 · dashboard 8abf675 · lab-api 8abf675 · lab-sync 8abf675 · research 8abf675 · trader a21d698 · main's code 8abf675

## Cron
- lab_ops: last 10-17 22:18 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 22:15 UTC (4m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-17 22:07 UTC (12m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 22:18 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader b55e5fb507fb · Lab b55e5fb507fb · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-17 22:18 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T22:19:14+00:00","checkout":{"behind":0,"branch":"main","changed":19,"code_commit":"8abf675","commit":"cafeb11","head_moved":"2026-10-17T22:18:37+00:00","last_fetch":"2026-10-17T22:19:03+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8abf675","dashboard":"8abf675","lab-api":"8abf675","lab-sync":"8abf675","research":"8abf675","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":140.9,"restarts":0,"service":"analyzer","state":"running","uptime_s":5188},{"commit":null,"cpu_pct":2.83,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":615684},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":117.2,"restarts":0,"service":"dashboard","state":"running","uptime_s":5161},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.5,"restarts":0,"service":"db","state":"running","uptime_s":5477},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.2,"restarts":0,"service":"harvester","state":"running","uptime_s":0},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":0,"service":"lab-api","state":"running","uptime_s":5188},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":99.8,"restarts":0,"service":"lab-sync","state":"running","uptime_s":5188},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":209.5,"restarts":0,"service":"research","state":"running","uptime_s":5188},{"commit":"a21d6984b525","cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":173.3,"restarts":0,"service":"trader","state":"running","uptime_s":5188}],"cron":{"lab_ops":{"at":"2026-10-17T22:18:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T22:15:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-17T22:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.07,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T22:18:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b55e5fb507fb","bundle_pending":null,"lab_bundle":"b55e5fb507fb","last_ok":"2026-10-17T22:18:54+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
