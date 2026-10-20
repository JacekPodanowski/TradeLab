# VPS · 2026-10-20 20:11 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 0m · restarts 2 · CPU 0.0% · mem 83 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 2d 3h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 5h 59m · restarts 15 · CPU 0.3% · mem 112 MiB of 256 MiB (44%)
- **db** running (healthy) · up 2d 3h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 53m · restarts 1 · CPU 6.0% · mem 380 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 6h 0m · restarts 2 · CPU 2.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 5h 59m · restarts 3 · CPU 0.0% · mem 111 MiB of 256 MiB (43%)
- **research** running · up 5h 59m · restarts 3 · CPU 0.0% · mem 442 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 6h 25m · restarts 0 · CPU 0.3% · mem 189 MiB of 512 MiB (37%)

## Disk
- data/: 6.15 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.3 of 95.8 GB used

## Checkout
- main @ 26e81ff (code 4ad3e89) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-20 20:10 UTC (0m ago) · HEAD last moved 10-20 19:57 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-20 20:10 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-20 20:10 UTC (0m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-20 20:07 UTC (4m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 20:10 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader f0f3678eccaa · Lab f0f3678eccaa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 20:10 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T20:11:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"4ad3e89","commit":"26e81ff","head_moved":"2026-10-20T19:57:33+00:00","last_fetch":"2026-10-20T20:10:11+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":82.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":21617},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":186339},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":111.9,"restarts":15,"service":"dashboard","state":"running","uptime_s":21594},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":186339},{"commit":null,"cpu_pct":5.99,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":380.5,"restarts":1,"service":"harvester","state":"running","uptime_s":6828},{"commit":null,"cpu_pct":2.46,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":2,"service":"lab-api","state":"running","uptime_s":21615},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.6,"restarts":3,"service":"lab-sync","state":"running","uptime_s":21595},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":441.9,"restarts":3,"service":"research","state":"running","uptime_s":21570},{"commit":"a21d6984b525","cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":188.8,"restarts":0,"service":"trader","state":"running","uptime_s":23123}],"cron":{"lab_ops":{"at":"2026-10-20T20:10:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-20T20:10:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-20T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.15,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T20:10:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f0f3678eccaa","bundle_pending":null,"lab_bundle":"f0f3678eccaa","last_ok":"2026-10-20T20:10:10+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
