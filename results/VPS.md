# VPS · 2026-10-20 14:20 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9m · restarts 2 · CPU 0.0% · mem 48 MiB of 1984 MiB (2%)
- **autoheal** running (healthy) · up 1d 21h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 8m · restarts 15 · CPU 0.5% · mem 118 MiB of 256 MiB (46%)
- **db** running (healthy) · up 1d 21h · restarts 0 · CPU 0.9% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 9m · restarts 0 · CPU 57.0% · mem 532 MiB of 1024 MiB (52%)
- **lab-api** running (healthy) · up 9m · restarts 2 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 8m · restarts 3 · CPU 0.0% · mem 94 MiB of 256 MiB (37%)
- **research** running · up 8m · restarts 3 · CPU 0.0% · mem 157 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 34m · restarts 0 · CPU 0.8% · mem 183 MiB of 512 MiB (36%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.9 of 95.8 GB used

## Checkout
- main @ bc8aa4b (code 4ad3e89) · behind main 0 (as of the last fetch) · 8 changed tracked file(s)
- last fetch 10-20 14:19 UTC (0m ago) · HEAD last moved 10-20 14:11 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-20 14:19 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 14:20 UTC (0m ago), exit 0, 3.6 s
- trader_autodeploy: last 10-20 14:07 UTC (13m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 14:19 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 093f7e116ac4 · Lab 093f7e116ac4 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 14:19 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T14:20:05+00:00","checkout":{"behind":0,"branch":"main","changed":8,"code_commit":"4ad3e89","commit":"bc8aa4b","head_moved":"2026-10-20T14:11:13+00:00","last_fetch":"2026-10-20T14:19:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":47.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":560},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":165282},{"commit":null,"cpu_pct":0.47,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":117.7,"restarts":15,"service":"dashboard","state":"running","uptime_s":538},{"commit":null,"cpu_pct":0.89,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.2,"restarts":0,"service":"db","state":"running","uptime_s":165282},{"commit":null,"cpu_pct":56.95,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":532.1,"restarts":0,"service":"harvester","state":"running","uptime_s":557},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":558},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":93.8,"restarts":3,"service":"lab-sync","state":"running","uptime_s":538},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":157.1,"restarts":3,"service":"research","state":"running","uptime_s":513},{"commit":"a21d6984b525","cpu_pct":0.8,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":183.3,"restarts":0,"service":"trader","state":"running","uptime_s":2066}],"cron":{"lab_ops":{"at":"2026-10-20T14:19:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T14:20:05+00:00","exit":0,"seconds":3.6},"trader_autodeploy":{"at":"2026-10-20T14:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T14:19:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"093f7e116ac4","bundle_pending":null,"lab_bundle":"093f7e116ac4","last_ok":"2026-10-20T14:19:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
