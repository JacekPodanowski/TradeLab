# VPS · 2026-10-20 23:36 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9h 25m · restarts 2 · CPU 0.0% · mem 141 MiB of 1984 MiB (7%)
- **autoheal** running (healthy) · up 2d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9h 24m · restarts 15 · CPU 0.3% · mem 111 MiB of 256 MiB (43%)
- **db** running (healthy) · up 2d 7h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 13m · restarts 0 · CPU 3.4% · mem 388 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 9h 25m · restarts 2 · CPU 0.2% · mem 65 MiB of 256 MiB (26%)
- **lab-sync** running · up 9h 24m · restarts 3 · CPU 0.0% · mem 115 MiB of 256 MiB (45%)
- **research** running · up 9h 24m · restarts 3 · CPU 0.0% · mem 471 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 9h 50m · restarts 0 · CPU 0.8% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.15 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.4 of 95.8 GB used

## Checkout
- main @ 73b01c7 (code 4ad3e89) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-20 23:35 UTC (0m ago) · HEAD last moved 10-20 23:21 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-20 23:35 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 23:35 UTC (1m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-20 23:07 UTC (29m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 23:35 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader f0f3678eccaa · Lab f0f3678eccaa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 23:36 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T23:36:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"4ad3e89","commit":"73b01c7","head_moved":"2026-10-20T23:21:59+00:00","last_fetch":"2026-10-20T23:35:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":140.9,"restarts":2,"service":"analyzer","state":"running","uptime_s":33918},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":198640},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":111.0,"restarts":15,"service":"dashboard","state":"running","uptime_s":33895},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":198640},{"commit":null,"cpu_pct":3.36,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":387.5,"restarts":0,"service":"harvester","state":"running","uptime_s":4431},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":33916},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":114.8,"restarts":3,"service":"lab-sync","state":"running","uptime_s":33896},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":470.7,"restarts":3,"service":"research","state":"running","uptime_s":33871},{"commit":"a21d6984b525","cpu_pct":0.84,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.8,"restarts":0,"service":"trader","state":"running","uptime_s":35424}],"cron":{"lab_ops":{"at":"2026-10-20T23:35:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T23:35:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-20T23:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.15,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T23:36:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f0f3678eccaa","bundle_pending":null,"lab_bundle":"f0f3678eccaa","last_ok":"2026-10-20T23:35:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
