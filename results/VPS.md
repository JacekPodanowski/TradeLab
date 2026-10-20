# VPS · 2026-10-20 14:53 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 42m · restarts 2 · CPU 0.0% · mem 48 MiB of 1984 MiB (2%)
- **autoheal** running (healthy) · up 1d 22h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 41m · restarts 15 · CPU 0.2% · mem 118 MiB of 256 MiB (46%)
- **db** running (healthy) · up 1d 22h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 42m · restarts 0 · CPU 16.9% · mem 494 MiB of 1024 MiB (48%)
- **lab-api** running (healthy) · up 42m · restarts 2 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 41m · restarts 3 · CPU 0.6% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 41m · restarts 3 · CPU 101.5% · mem 710 MiB of 5632 MiB (13%)
- **trader** running (healthy) · up 1h 7m · restarts 0 · CPU 0.5% · mem 183 MiB of 512 MiB (36%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.9 of 95.8 GB used

## Checkout
- main @ 2cd9d7f (code 4ad3e89) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-20 14:52 UTC (0m ago) · HEAD last moved 10-20 14:42 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-20 14:52 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-20 14:50 UTC (3m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-20 14:07 UTC (46m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 14:52 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 093f7e116ac4 · Lab 093f7e116ac4 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 14:52 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T14:53:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"4ad3e89","commit":"2cd9d7f","head_moved":"2026-10-20T14:42:30+00:00","last_fetch":"2026-10-20T14:52:56+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":47.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":2536},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":167259},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":117.8,"restarts":15,"service":"dashboard","state":"running","uptime_s":2514},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.3,"restarts":0,"service":"db","state":"running","uptime_s":167259},{"commit":null,"cpu_pct":16.94,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":494.5,"restarts":0,"service":"harvester","state":"running","uptime_s":2534},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":2535},{"commit":null,"cpu_pct":0.55,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.1,"restarts":3,"service":"lab-sync","state":"running","uptime_s":2515},{"commit":null,"cpu_pct":101.54,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":710.3,"restarts":3,"service":"research","state":"running","uptime_s":2489},{"commit":"a21d6984b525","cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":183.3,"restarts":0,"service":"trader","state":"running","uptime_s":4043}],"cron":{"lab_ops":{"at":"2026-10-20T14:52:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-20T14:50:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-20T14:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T14:52:27+00:00"},"trader":{"broker_connected":true,"bundle_applied":"093f7e116ac4","bundle_pending":null,"lab_bundle":"093f7e116ac4","last_ok":"2026-10-20T14:52:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
