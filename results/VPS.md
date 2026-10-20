# VPS · 2026-10-20 16:32 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 21m · restarts 2 · CPU 0.0% · mem 77 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 2d 0h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 20m · restarts 15 · CPU 0.5% · mem 118 MiB of 256 MiB (46%)
- **db** running (healthy) · up 2d 0h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 2h 21m · restarts 0 · CPU 4.3% · mem 544 MiB of 1024 MiB (53%)
- **lab-api** running (healthy) · up 2h 21m · restarts 2 · CPU 0.3% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 20m · restarts 3 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 2h 20m · restarts 3 · CPU 0.0% · mem 248 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 2h 46m · restarts 0 · CPU 0.5% · mem 188 MiB of 512 MiB (37%)

## Disk
- data/: 6.14 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.2 of 95.8 GB used

## Checkout
- main @ 42743ef (code 4ad3e89) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-20 16:31 UTC (0m ago) · HEAD last moved 10-20 16:17 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-20 16:31 UTC (1m ago), exit 0, 0.8 s
- lab_watchdog: last 10-20 16:30 UTC (1m ago), exit 0, 3.3 s
- trader_autodeploy: last 10-20 16:07 UTC (25m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 16:31 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader bcc5ac582752 · Lab bcc5ac582752 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 16:31 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T16:32:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"4ad3e89","commit":"42743ef","head_moved":"2026-10-20T16:17:32+00:00","last_fetch":"2026-10-20T16:31:11+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":77.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":8478},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":173200},{"commit":null,"cpu_pct":0.48,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":117.9,"restarts":15,"service":"dashboard","state":"running","uptime_s":8456},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.3,"restarts":0,"service":"db","state":"running","uptime_s":173200},{"commit":null,"cpu_pct":4.35,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":543.8,"restarts":0,"service":"harvester","state":"running","uptime_s":8475},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.9,"restarts":2,"service":"lab-api","state":"running","uptime_s":8476},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.1,"restarts":3,"service":"lab-sync","state":"running","uptime_s":8457},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":247.5,"restarts":3,"service":"research","state":"running","uptime_s":8431},{"commit":"a21d6984b525","cpu_pct":0.48,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":187.6,"restarts":0,"service":"trader","state":"running","uptime_s":9985}],"cron":{"lab_ops":{"at":"2026-10-20T16:31:02+00:00","exit":0,"seconds":0.8},"lab_watchdog":{"at":"2026-10-20T16:30:04+00:00","exit":0,"seconds":3.3},"trader_autodeploy":{"at":"2026-10-20T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.14,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T16:31:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"bcc5ac582752","bundle_pending":null,"lab_bundle":"bcc5ac582752","last_ok":"2026-10-20T16:31:09+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
