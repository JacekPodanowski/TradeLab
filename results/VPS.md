# VPS · 2026-10-21 07:37 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 21m · restarts 4 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 15h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 21m · restarts 17 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 2d 15h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 9h 14m · restarts 0 · CPU 1.9% · mem 427 MiB of 1024 MiB (42%)
- **lab-api** running (healthy) · up 20m · restarts 4 · CPU 0.3% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 21m · restarts 5 · CPU 0.0% · mem 105 MiB of 256 MiB (41%)
- **research** running · up 21m · restarts 5 · CPU 104.0% · mem 803 MiB of 5632 MiB (14%)
- **trader** running (healthy) · up 17h 51m · restarts 0 · CPU 0.3% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 25e2df0 (code d7bf65a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-21 07:36 UTC (0m ago) · HEAD last moved 10-21 07:31 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer d7bf65a · dashboard d7bf65a · lab-api d7bf65a · lab-sync d7bf65a · research d7bf65a · trader a21d698 · main's code d7bf65a

## Cron
- lab_ops: last 10-21 07:36 UTC (1m ago), exit 0, 0.4 s
- lab_watchdog: last 10-21 07:35 UTC (1m ago), exit 0, 2.8 s
- trader_autodeploy: last 10-21 07:07 UTC (30m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 07:36 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 07:35 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T07:37:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"d7bf65a","commit":"25e2df0","head_moved":"2026-10-21T07:31:25+00:00","last_fetch":"2026-10-21T07:36:41+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d7bf65a","dashboard":"d7bf65a","lab-api":"d7bf65a","lab-sync":"d7bf65a","research":"d7bf65a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":4,"service":"analyzer","state":"running","uptime_s":1275},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":227499},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":17,"service":"dashboard","state":"running","uptime_s":1277},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.2,"restarts":0,"service":"db","state":"running","uptime_s":227499},{"commit":null,"cpu_pct":1.89,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":427.4,"restarts":0,"service":"harvester","state":"running","uptime_s":33290},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":4,"service":"lab-api","state":"running","uptime_s":1232},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":105.0,"restarts":5,"service":"lab-sync","state":"running","uptime_s":1291},{"commit":null,"cpu_pct":104.01,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":803.4,"restarts":5,"service":"research","state":"running","uptime_s":1281},{"commit":"a21d6984b525","cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.4,"restarts":0,"service":"trader","state":"running","uptime_s":64284}],"cron":{"lab_ops":{"at":"2026-10-21T07:36:02+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-10-21T07:35:04+00:00","exit":0,"seconds":2.8},"trader_autodeploy":{"at":"2026-10-21T07:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T07:35:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T07:36:37+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
