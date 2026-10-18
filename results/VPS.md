# VPS · 2026-10-18 03:09 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 48m · restarts 1 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 7d 7h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 1h 48m · restarts 1 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 6h 21m · restarts 0 · CPU 1.2% · mem 28 MiB of 128 MiB (22%)
- **harvester** running · up 22m · restarts 5 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 1h 49m · restarts 1 · CPU 0.5% · mem 66 MiB of 256 MiB (26%)
- **lab-sync** running · up 1h 49m · restarts 1 · CPU 0.0% · mem 101 MiB of 256 MiB (40%)
- **research** running · up 1h 48m · restarts 1 · CPU 0.0% · mem 621 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 6h 16m · restarts 0 · CPU 0.3% · mem 196 MiB of 256 MiB (76%)

## Disk
- data/: 6.07 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.9 of 95.8 GB used

## Checkout
- main @ 28d9a97 (code 18b8892) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-18 03:08 UTC (0m ago) · HEAD last moved 10-18 02:54 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 18b8892 · dashboard 18b8892 · lab-api 18b8892 · lab-sync 18b8892 · research 18b8892 · trader a21d698 · main's code 18b8892

## Cron
- lab_ops: last 10-18 03:08 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-18 03:05 UTC (4m ago), exit 0, 0.6 s
- trader_autodeploy: last 10-18 03:07 UTC (1m ago), exit 0, 4.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 03:08 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 9e45b58fc829 · Lab 9e45b58fc829 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 03:08 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T03:09:03+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"18b8892","commit":"28d9a97","head_moved":"2026-10-18T02:54:01+00:00","last_fetch":"2026-10-18T03:08:37+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"18b8892","dashboard":"18b8892","lab-api":"18b8892","lab-sync":"18b8892","research":"18b8892","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":1,"service":"analyzer","state":"running","uptime_s":6496},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":633073},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.6,"restarts":1,"service":"dashboard","state":"running","uptime_s":6519},{"commit":null,"cpu_pct":1.25,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.2,"restarts":0,"service":"db","state":"running","uptime_s":22867},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.9,"restarts":5,"service":"harvester","state":"running","uptime_s":1349},{"commit":null,"cpu_pct":0.46,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.7,"restarts":1,"service":"lab-api","state":"running","uptime_s":6545},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":101.2,"restarts":1,"service":"lab-sync","state":"running","uptime_s":6562},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":621.0,"restarts":1,"service":"research","state":"running","uptime_s":6480},{"commit":"a21d6984b525","cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":195.6,"restarts":0,"service":"trader","state":"running","uptime_s":22577}],"cron":{"lab_ops":{"at":"2026-10-18T03:08:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-18T03:05:02+00:00","exit":0,"seconds":0.6},"trader_autodeploy":{"at":"2026-10-18T03:07:05+00:00","exit":0,"seconds":4.0}},"disk":{"data_gb":6.07,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T03:08:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9e45b58fc829","bundle_pending":null,"lab_bundle":"9e45b58fc829","last_ok":"2026-10-18T03:08:35+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
