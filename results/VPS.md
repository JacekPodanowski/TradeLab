# VPS · 2026-10-20 09:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 24m · restarts 6 · CPU 0.0% · mem 72 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 1d 17h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 26m · restarts 11 · CPU 0.4% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 1d 17h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1d 8h · restarts 10 · CPU 0.0% · mem 114 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 2h 26m · restarts 6 · CPU 19.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 27m · restarts 6 · CPU 0.0% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 2h 26m · restarts 6 · CPU 0.0% · mem 219 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 21h 39m · restarts 0 · CPU 57.4% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.0 of 95.8 GB used

## Checkout
- main @ f00aa49 (code 8c701c9) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-20 09:49 UTC (0m ago) · HEAD last moved 10-20 09:44 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 8c701c9 · dashboard 8c701c9 · lab-api 8c701c9 · lab-sync 8c701c9 · research 8c701c9 · trader a21d698 · main's code 8c701c9

## Cron
- lab_ops: last 10-20 09:49 UTC (0m ago), exit 0, 1.4 s
- lab_watchdog: last 10-20 09:50 UTC (-1m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-20 09:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 09:49 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 093f7e116ac4 · Lab 093f7e116ac4 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 09:49 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T09:50:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"8c701c9","commit":"f00aa49","head_moved":"2026-10-20T09:44:05+00:00","last_fetch":"2026-10-20T09:49:20+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8c701c9","dashboard":"8c701c9","lab-api":"8c701c9","lab-sync":"8c701c9","research":"8c701c9","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":72.0,"restarts":6,"service":"analyzer","state":"running","uptime_s":8654},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":149078},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.3,"restarts":11,"service":"dashboard","state":"running","uptime_s":8776},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.1,"restarts":0,"service":"db","state":"running","uptime_s":149078},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.5,"restarts":10,"service":"harvester","state":"running","uptime_s":116019},{"commit":null,"cpu_pct":19.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":6,"service":"lab-api","state":"running","uptime_s":8790},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.8,"restarts":6,"service":"lab-sync","state":"running","uptime_s":8827},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":219.0,"restarts":6,"service":"research","state":"running","uptime_s":8806},{"commit":"a21d6984b525","cpu_pct":57.38,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.2,"restarts":0,"service":"trader","state":"running","uptime_s":77965}],"cron":{"lab_ops":{"at":"2026-10-20T09:49:02+00:00","exit":0,"seconds":1.4},"lab_watchdog":{"at":"2026-10-20T09:50:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-20T09:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T09:49:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"093f7e116ac4","bundle_pending":null,"lab_bundle":"093f7e116ac4","last_ok":"2026-10-20T09:49:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
