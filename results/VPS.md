# VPS · 2026-10-21 02:18 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 12h 7m · restarts 2 · CPU 0.0% · mem 144 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 2d 9h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 12h 6m · restarts 15 · CPU 0.7% · mem 109 MiB of 256 MiB (43%)
- **db** running (healthy) · up 2d 9h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 3h 55m · restarts 0 · CPU 82.5% · mem 448 MiB of 1024 MiB (44%)
- **lab-api** running (healthy) · up 12h 7m · restarts 2 · CPU 0.5% · mem 68 MiB of 256 MiB (26%)
- **lab-sync** running · up 12h 6m · restarts 3 · CPU 0.0% · mem 122 MiB of 256 MiB (48%)
- **research** running · up 12h 6m · restarts 3 · CPU 0.4% · mem 692 MiB of 5632 MiB (12%)
- **trader** running (healthy) · up 12h 32m · restarts 0 · CPU 0.4% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.24 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.5 of 95.8 GB used

## Checkout
- main @ cc0fcd2 (code 4ad3e89) · behind main 1 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-21 02:17 UTC (0m ago) · HEAD last moved 10-21 02:15 UTC (2m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-21 02:17 UTC (1m ago), exit 0, 0.5 s
- lab_watchdog: last 10-21 02:15 UTC (3m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-21 02:07 UTC (11m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 02:17 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 2befb0753fd2 · Lab 2befb0753fd2 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 02:17 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T02:18:03+00:00","checkout":{"behind":1,"branch":"main","changed":2,"code_commit":"4ad3e89","commit":"cc0fcd2","head_moved":"2026-10-21T02:15:15+00:00","last_fetch":"2026-10-21T02:17:24+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":144.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":43638},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":208360},{"commit":null,"cpu_pct":0.68,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":108.9,"restarts":15,"service":"dashboard","state":"running","uptime_s":43616},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":208360},{"commit":null,"cpu_pct":82.49,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":447.9,"restarts":0,"service":"harvester","state":"running","uptime_s":14151},{"commit":null,"cpu_pct":0.5,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.6,"restarts":2,"service":"lab-api","state":"running","uptime_s":43636},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":122.2,"restarts":3,"service":"lab-sync","state":"running","uptime_s":43617},{"commit":null,"cpu_pct":0.37,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":691.7,"restarts":3,"service":"research","state":"running","uptime_s":43591},{"commit":"a21d6984b525","cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.1,"restarts":0,"service":"trader","state":"running","uptime_s":45145}],"cron":{"lab_ops":{"at":"2026-10-21T02:17:02+00:00","exit":0,"seconds":0.5},"lab_watchdog":{"at":"2026-10-21T02:15:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-21T02:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.24,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T02:17:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2befb0753fd2","bundle_pending":null,"lab_bundle":"2befb0753fd2","last_ok":"2026-10-21T02:17:21+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
