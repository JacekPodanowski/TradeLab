# VPS · 2026-10-17 23:25 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 32m · restarts 0 · CPU 0.0% · mem 141 MiB of 1536 MiB (9%)
- **autoheal** running (healthy) · up 7d 4h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 2h 31m · restarts 0 · CPU 0.2% · mem 113 MiB of 256 MiB (44%)
- **db** running (healthy) · up 2h 37m · restarts 0 · CPU 0.0% · mem 28 MiB of 128 MiB (22%)
- **harvester** running · up 43m · restarts 1 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 2h 32m · restarts 0 · CPU 0.7% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 32m · restarts 0 · CPU 0.0% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 2h 32m · restarts 0 · CPU 0.0% · mem 230 MiB of 4608 MiB (5%)
- **trader** running (healthy) · up 2h 32m · restarts 0 · CPU 169.8% · mem 187 MiB of 256 MiB (73%)

## Disk
- data/: 6.07 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.9 of 95.8 GB used

## Checkout
- main @ bc70254 (code 8abf675) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-17 23:24 UTC (0m ago) · HEAD last moved 10-17 23:14 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 8abf675 · dashboard 8abf675 · lab-api 8abf675 · lab-sync 8abf675 · research 8abf675 · trader a21d698 · main's code 8abf675

## Cron
- lab_ops: last 10-17 23:24 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-17 23:25 UTC (0m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-17 23:07 UTC (18m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 23:24 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader b55e5fb507fb · Lab b55e5fb507fb · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-17 23:25 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T23:25:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8abf675","commit":"bc70254","head_moved":"2026-10-17T23:14:06+00:00","last_fetch":"2026-10-17T23:24:34+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8abf675","dashboard":"8abf675","lab-api":"8abf675","lab-sync":"8abf675","research":"8abf675","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":140.9,"restarts":0,"service":"analyzer","state":"running","uptime_s":9136},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":619632},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":112.6,"restarts":0,"service":"dashboard","state":"running","uptime_s":9109},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.5,"restarts":0,"service":"db","state":"running","uptime_s":9425},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":1,"service":"harvester","state":"running","uptime_s":2619},{"commit":null,"cpu_pct":0.69,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":0,"service":"lab-api","state":"running","uptime_s":9136},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.1,"restarts":0,"service":"lab-sync","state":"running","uptime_s":9136},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":229.8,"restarts":0,"service":"research","state":"running","uptime_s":9136},{"commit":"a21d6984b525","cpu_pct":169.84,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":186.9,"restarts":0,"service":"trader","state":"running","uptime_s":9136}],"cron":{"lab_ops":{"at":"2026-10-17T23:24:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-17T23:25:02+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-17T23:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.07,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T23:25:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b55e5fb507fb","bundle_pending":null,"lab_bundle":"b55e5fb507fb","last_ok":"2026-10-17T23:24:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
