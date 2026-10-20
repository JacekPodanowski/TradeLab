# VPS · 2026-10-20 16:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 43m · restarts 2 · CPU 0.0% · mem 77 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 2d 0h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 42m · restarts 15 · CPU 0.3% · mem 118 MiB of 256 MiB (46%)
- **db** running (healthy) · up 2d 0h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 2h 43m · restarts 0 · CPU 46.2% · mem 543 MiB of 1024 MiB (53%)
- **lab-api** running (healthy) · up 2h 43m · restarts 2 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 42m · restarts 3 · CPU 0.0% · mem 109 MiB of 256 MiB (42%)
- **research** running · up 2h 42m · restarts 3 · CPU 101.2% · mem 1189 MiB of 5632 MiB (21%)
- **trader** running (healthy) · up 3h 8m · restarts 0 · CPU 25.0% · mem 188 MiB of 512 MiB (37%)

## Disk
- data/: 6.14 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.2 of 95.8 GB used

## Checkout
- main @ c294c95 (code 4ad3e89) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-20 16:53 UTC (0m ago) · HEAD last moved 10-20 16:48 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-20 16:53 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-20 16:50 UTC (4m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-20 16:07 UTC (47m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 16:53 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 2989664b4920 · Lab 2989664b4920 · the same

## Research
- ON (default: default on) · queue 30 task(s), about 0.0 h · status 10-20 16:53 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T16:54:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"4ad3e89","commit":"c294c95","head_moved":"2026-10-20T16:48:59+00:00","last_fetch":"2026-10-20T16:53:11+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":77.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":9797},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":174519},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":117.9,"restarts":15,"service":"dashboard","state":"running","uptime_s":9774},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.3,"restarts":0,"service":"db","state":"running","uptime_s":174519},{"commit":null,"cpu_pct":46.21,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":543.0,"restarts":0,"service":"harvester","state":"running","uptime_s":9794},{"commit":null,"cpu_pct":0.18,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.9,"restarts":2,"service":"lab-api","state":"running","uptime_s":9795},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.7,"restarts":3,"service":"lab-sync","state":"running","uptime_s":9775},{"commit":null,"cpu_pct":101.2,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1188.9,"restarts":3,"service":"research","state":"running","uptime_s":9749},{"commit":"a21d6984b525","cpu_pct":24.96,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":187.7,"restarts":0,"service":"trader","state":"running","uptime_s":11303}],"cron":{"lab_ops":{"at":"2026-10-20T16:53:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-20T16:50:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-20T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.14,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.2},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":30,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T16:53:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2989664b4920","bundle_pending":null,"lab_bundle":"2989664b4920","last_ok":"2026-10-20T16:53:09+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
