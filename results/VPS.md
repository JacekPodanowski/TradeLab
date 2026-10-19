# VPS · 2026-10-19 22:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 41m · restarts 3 · CPU 0.0% · mem 140 MiB of 1984 MiB (7%)
- **autoheal** running (healthy) · up 1d 6h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 5h 41m · restarts 8 · CPU 0.7% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 1d 6h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 21h 20m · restarts 10 · CPU 0.0% · mem 114 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 5h 42m · restarts 3 · CPU 0.8% · mem 65 MiB of 256 MiB (26%)
- **lab-sync** running · up 5h 42m · restarts 3 · CPU 0.0% · mem 109 MiB of 256 MiB (43%)
- **research** running · up 5h 41m · restarts 3 · CPU 104.0% · mem 453 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 10h 46m · restarts 0 · CPU 0.5% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ e9a2304 (code a13e58e) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-19 22:56 UTC (0m ago) · HEAD last moved 10-19 22:45 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer a13e58e · dashboard a13e58e · lab-api a13e58e · lab-sync a13e58e · research a13e58e · trader a21d698 · main's code a13e58e

## Cron
- lab_ops: last 10-19 22:56 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-19 22:55 UTC (1m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-19 22:07 UTC (50m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 22:56 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader d924c7eaf0f2 · Lab d924c7eaf0f2 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 22:55 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-19T22:57:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"a13e58e","commit":"e9a2304","head_moved":"2026-10-19T22:45:12+00:00","last_fetch":"2026-10-19T22:56:41+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a13e58e","dashboard":"a13e58e","lab-api":"a13e58e","lab-sync":"a13e58e","research":"a13e58e","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":140.2,"restarts":3,"service":"analyzer","state":"running","uptime_s":20475},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":109898},{"commit":null,"cpu_pct":0.65,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":8,"service":"dashboard","state":"running","uptime_s":20506},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.8,"restarts":0,"service":"db","state":"running","uptime_s":109898},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.4,"restarts":10,"service":"harvester","state":"running","uptime_s":76839},{"commit":null,"cpu_pct":0.8,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.3,"restarts":3,"service":"lab-api","state":"running","uptime_s":20528},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":109.0,"restarts":3,"service":"lab-sync","state":"running","uptime_s":20557},{"commit":null,"cpu_pct":104.05,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":452.9,"restarts":3,"service":"research","state":"running","uptime_s":20512},{"commit":"a21d6984b525","cpu_pct":0.53,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.3,"restarts":0,"service":"trader","state":"running","uptime_s":38785}],"cron":{"lab_ops":{"at":"2026-10-19T22:56:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-19T22:55:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-19T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T22:55:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d924c7eaf0f2","bundle_pending":null,"lab_bundle":"d924c7eaf0f2","last_ok":"2026-10-19T22:56:39+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
