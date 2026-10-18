# VPS · 2026-10-18 02:36 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 15m · restarts 1 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 7d 7h · restarts 0 · CPU 4.6% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 1h 15m · restarts 1 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5h 48m · restarts 0 · CPU 0.0% · mem 28 MiB of 128 MiB (22%)
- **harvester** running · up 50m · restarts 4 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 1h 16m · restarts 1 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **lab-sync** running · up 1h 16m · restarts 1 · CPU 0.0% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 1h 14m · restarts 1 · CPU 0.0% · mem 505 MiB of 4608 MiB (11%)
- **trader** running (healthy) · up 5h 43m · restarts 0 · CPU 0.3% · mem 196 MiB of 256 MiB (76%)

## Disk
- data/: 6.07 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.9 of 95.8 GB used

## Checkout
- main @ a7f59b2 (code 18b8892) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-18 02:35 UTC (0m ago) · HEAD last moved 10-18 02:22 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 18b8892 · dashboard 18b8892 · lab-api 18b8892 · lab-sync 18b8892 · research 18b8892 · trader a21d698 · main's code 18b8892

## Cron
- lab_ops: last 10-18 02:35 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 02:35 UTC (1m ago), exit 0, 0.6 s
- trader_autodeploy: last 10-18 02:07 UTC (29m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 02:35 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 9e45b58fc829 · Lab 9e45b58fc829 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 02:35 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T02:36:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"18b8892","commit":"a7f59b2","head_moved":"2026-10-18T02:22:42+00:00","last_fetch":"2026-10-18T02:35:13+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"18b8892","dashboard":"18b8892","lab-api":"18b8892","lab-sync":"18b8892","research":"18b8892","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":1,"service":"analyzer","state":"running","uptime_s":4516},{"commit":null,"cpu_pct":4.59,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":631093},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.6,"restarts":1,"service":"dashboard","state":"running","uptime_s":4539},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.2,"restarts":0,"service":"db","state":"running","uptime_s":20886},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":4,"service":"harvester","state":"running","uptime_s":3046},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.7,"restarts":1,"service":"lab-api","state":"running","uptime_s":4564},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.3,"restarts":1,"service":"lab-sync","state":"running","uptime_s":4581},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":504.6,"restarts":1,"service":"research","state":"running","uptime_s":4499},{"commit":"a21d6984b525","cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":195.6,"restarts":0,"service":"trader","state":"running","uptime_s":20597}],"cron":{"lab_ops":{"at":"2026-10-18T02:35:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T02:35:02+00:00","exit":0,"seconds":0.6},"trader_autodeploy":{"at":"2026-10-18T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.07,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T02:35:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9e45b58fc829","bundle_pending":null,"lab_bundle":"9e45b58fc829","last_ok":"2026-10-18T02:35:12+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
