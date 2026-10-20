# VPS · 2026-10-20 11:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 44m · restarts 6 · CPU 0.0% · mem 72 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 1d 18h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 3h 46m · restarts 11 · CPU 31.3% · mem 78 MiB of 256 MiB (31%)
- **db** running (healthy) · up 1d 18h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1d 9h · restarts 10 · CPU 0.0% · mem 114 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 3h 46m · restarts 6 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 47m · restarts 6 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 3h 46m · restarts 6 · CPU 102.9% · mem 463 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 22h 59m · restarts 0 · CPU 2.2% · mem 202 MiB of 512 MiB (39%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.1 of 95.8 GB used

## Checkout
- main @ 8f29efd (code 8c701c9) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-20 11:10 UTC (0m ago) · HEAD last moved 10-20 11:02 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 8c701c9 · dashboard 8c701c9 · lab-api 8c701c9 · lab-sync 8c701c9 · research 8c701c9 · trader a21d698 · main's code 8c701c9

## Cron
- lab_ops: last 10-20 11:09 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 11:10 UTC (0m ago), exit 0, 2.3 s
- trader_autodeploy: last 10-20 11:07 UTC (3m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 11:10 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 093f7e116ac4 · Lab 093f7e116ac4 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 11:08 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T11:10:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8c701c9","commit":"8f29efd","head_moved":"2026-10-20T11:02:44+00:00","last_fetch":"2026-10-20T11:10:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8c701c9","dashboard":"8c701c9","lab-api":"8c701c9","lab-sync":"8c701c9","research":"8c701c9","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":72.0,"restarts":6,"service":"analyzer","state":"running","uptime_s":13456},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":153880},{"commit":null,"cpu_pct":31.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":78.2,"restarts":11,"service":"dashboard","state":"running","uptime_s":13579},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.0,"restarts":0,"service":"db","state":"running","uptime_s":153880},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.5,"restarts":10,"service":"harvester","state":"running","uptime_s":120821},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":6,"service":"lab-api","state":"running","uptime_s":13592},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":109.9,"restarts":6,"service":"lab-sync","state":"running","uptime_s":13629},{"commit":null,"cpu_pct":102.88,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":462.9,"restarts":6,"service":"research","state":"running","uptime_s":13608},{"commit":"a21d6984b525","cpu_pct":2.21,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.0,"restarts":0,"service":"trader","state":"running","uptime_s":82768}],"cron":{"lab_ops":{"at":"2026-10-20T11:09:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T11:10:03+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-10-20T11:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T11:08:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"093f7e116ac4","bundle_pending":null,"lab_bundle":"093f7e116ac4","last_ok":"2026-10-20T11:10:00+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
