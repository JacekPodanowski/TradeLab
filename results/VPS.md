# VPS · 2026-10-21 09:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 49m · restarts 4 · CPU 0.0% · mem 70 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 16h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 49m · restarts 17 · CPU 0.2% · mem 65 MiB of 256 MiB (26%)
- **db** running (healthy) · up 2d 16h · restarts 0 · CPU 0.9% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 25m · restarts 2 · CPU 2.6% · mem 389 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 1h 48m · restarts 4 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 1h 49m · restarts 5 · CPU 0.1% · mem 114 MiB of 256 MiB (45%)
- **research** running · up 1h 49m · restarts 5 · CPU 0.0% · mem 219 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 19h 19m · restarts 0 · CPU 0.4% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 5a440c2 (code d7bf65a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-21 09:04 UTC (0m ago) · HEAD last moved 10-21 08:50 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer d7bf65a · dashboard d7bf65a · lab-api d7bf65a · lab-sync d7bf65a · research d7bf65a · trader a21d698 · main's code d7bf65a

## Cron
- lab_ops: last 10-21 09:04 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 09:05 UTC (0m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-21 08:07 UTC (57m ago), exit 0, 5.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 09:04 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 09:04 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T09:05:05+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"d7bf65a","commit":"5a440c2","head_moved":"2026-10-21T08:50:02+00:00","last_fetch":"2026-10-21T09:04:51+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d7bf65a","dashboard":"d7bf65a","lab-api":"d7bf65a","lab-sync":"d7bf65a","research":"d7bf65a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":70.5,"restarts":4,"service":"analyzer","state":"running","uptime_s":6557},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":232781},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.3,"restarts":17,"service":"dashboard","state":"running","uptime_s":6559},{"commit":null,"cpu_pct":0.87,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":232781},{"commit":null,"cpu_pct":2.62,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":388.7,"restarts":2,"service":"harvester","state":"running","uptime_s":1536},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.8,"restarts":4,"service":"lab-api","state":"running","uptime_s":6514},{"commit":null,"cpu_pct":0.08,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":114.0,"restarts":5,"service":"lab-sync","state":"running","uptime_s":6573},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":219.1,"restarts":5,"service":"research","state":"running","uptime_s":6563},{"commit":"a21d6984b525","cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.4,"restarts":0,"service":"trader","state":"running","uptime_s":69566}],"cron":{"lab_ops":{"at":"2026-10-21T09:04:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T09:05:05+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-21T08:07:06+00:00","exit":0,"seconds":5.3}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T09:04:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T09:04:49+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
