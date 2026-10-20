# VPS · 2026-10-20 14:42 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 31m · restarts 2 · CPU 0.0% · mem 48 MiB of 1984 MiB (2%)
- **autoheal** running (healthy) · up 1d 22h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 30m · restarts 15 · CPU 0.5% · mem 118 MiB of 256 MiB (46%)
- **db** running (healthy) · up 1d 22h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 31m · restarts 0 · CPU 44.6% · mem 500 MiB of 1024 MiB (49%)
- **lab-api** running (healthy) · up 31m · restarts 2 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 30m · restarts 3 · CPU 0.0% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 30m · restarts 3 · CPU 0.0% · mem 159 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 56m · restarts 0 · CPU 0.3% · mem 183 MiB of 512 MiB (36%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.9 of 95.8 GB used

## Checkout
- main @ fca1dd7 (code 4ad3e89) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-20 14:41 UTC (0m ago) · HEAD last moved 10-20 14:26 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-20 14:41 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-20 14:40 UTC (2m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-20 14:07 UTC (35m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 14:41 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 093f7e116ac4 · Lab 093f7e116ac4 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 14:41 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T14:42:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"4ad3e89","commit":"fca1dd7","head_moved":"2026-10-20T14:26:50+00:00","last_fetch":"2026-10-20T14:41:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":47.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":1877},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":166599},{"commit":null,"cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":117.8,"restarts":15,"service":"dashboard","state":"running","uptime_s":1855},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.2,"restarts":0,"service":"db","state":"running","uptime_s":166599},{"commit":null,"cpu_pct":44.64,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":500.4,"restarts":0,"service":"harvester","state":"running","uptime_s":1875},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":1876},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.9,"restarts":3,"service":"lab-sync","state":"running","uptime_s":1856},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":159.3,"restarts":3,"service":"research","state":"running","uptime_s":1830},{"commit":"a21d6984b525","cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":183.3,"restarts":0,"service":"trader","state":"running","uptime_s":3384}],"cron":{"lab_ops":{"at":"2026-10-20T14:41:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-20T14:40:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-20T14:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T14:41:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"093f7e116ac4","bundle_pending":null,"lab_bundle":"093f7e116ac4","last_ok":"2026-10-20T14:41:24+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
