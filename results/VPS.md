# VPS · 2026-10-20 20:22 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 11m · restarts 2 · CPU 0.0% · mem 82 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 2d 3h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 6h 10m · restarts 15 · CPU 0.2% · mem 110 MiB of 256 MiB (43%)
- **db** running (healthy) · up 2d 3h · restarts 0 · CPU 6.6% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 4m · restarts 2 · CPU 3.0% · mem 449 MiB of 1024 MiB (44%)
- **lab-api** running (healthy) · up 6h 11m · restarts 2 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 6h 10m · restarts 3 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 6h 10m · restarts 3 · CPU 118.9% · mem 716 MiB of 5632 MiB (13%)
- **trader** running (healthy) · up 6h 36m · restarts 0 · CPU 0.3% · mem 189 MiB of 512 MiB (37%)

## Disk
- data/: 6.15 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.3 of 95.8 GB used

## Checkout
- main @ 2c2e4e1 (code 4ad3e89) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-20 20:21 UTC (0m ago) · HEAD last moved 10-20 20:13 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-20 20:21 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 20:20 UTC (1m ago), exit 0, 4.2 s
- trader_autodeploy: last 10-20 20:07 UTC (15m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 20:21 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader f0f3678eccaa · Lab f0f3678eccaa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 20:21 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T20:22:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"4ad3e89","commit":"2c2e4e1","head_moved":"2026-10-20T20:13:18+00:00","last_fetch":"2026-10-20T20:21:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":82.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":22277},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":186999},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":109.9,"restarts":15,"service":"dashboard","state":"running","uptime_s":22255},{"commit":null,"cpu_pct":6.6,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.2,"restarts":0,"service":"db","state":"running","uptime_s":186999},{"commit":null,"cpu_pct":3.03,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":449.4,"restarts":2,"service":"harvester","state":"running","uptime_s":282},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.7,"restarts":2,"service":"lab-api","state":"running","uptime_s":22276},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.8,"restarts":3,"service":"lab-sync","state":"running","uptime_s":22256},{"commit":null,"cpu_pct":118.87,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":716.1,"restarts":3,"service":"research","state":"running","uptime_s":22230},{"commit":"a21d6984b525","cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":188.7,"restarts":0,"service":"trader","state":"running","uptime_s":23784}],"cron":{"lab_ops":{"at":"2026-10-20T20:21:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T20:20:06+00:00","exit":0,"seconds":4.2},"trader_autodeploy":{"at":"2026-10-20T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.15,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T20:21:16+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f0f3678eccaa","bundle_pending":null,"lab_bundle":"f0f3678eccaa","last_ok":"2026-10-20T20:21:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
