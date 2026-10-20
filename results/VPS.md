# VPS · 2026-10-20 22:41 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 30m · restarts 2 · CPU 0.0% · mem 141 MiB of 1984 MiB (7%)
- **autoheal** running (healthy) · up 2d 6h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 8h 29m · restarts 15 · CPU 0.2% · mem 109 MiB of 256 MiB (43%)
- **db** running (healthy) · up 2d 6h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 18m · restarts 0 · CPU 1.5% · mem 406 MiB of 1024 MiB (40%)
- **lab-api** running (healthy) · up 8h 30m · restarts 2 · CPU 0.3% · mem 67 MiB of 256 MiB (26%)
- **lab-sync** running · up 8h 29m · restarts 3 · CPU 0.0% · mem 119 MiB of 256 MiB (46%)
- **research** running · up 8h 29m · restarts 3 · CPU 0.0% · mem 462 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 8h 55m · restarts 0 · CPU 0.3% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.15 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.4 of 95.8 GB used

## Checkout
- main @ 83a2d1d (code 4ad3e89) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-20 22:40 UTC (0m ago) · HEAD last moved 10-20 22:35 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-20 22:40 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 22:40 UTC (1m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-20 22:07 UTC (34m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 22:40 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader f0f3678eccaa · Lab f0f3678eccaa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 22:40 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T22:41:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"4ad3e89","commit":"83a2d1d","head_moved":"2026-10-20T22:35:05+00:00","last_fetch":"2026-10-20T22:40:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":141.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":30617},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":195339},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":109.0,"restarts":15,"service":"dashboard","state":"running","uptime_s":30595},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":195339},{"commit":null,"cpu_pct":1.47,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":405.6,"restarts":0,"service":"harvester","state":"running","uptime_s":1130},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":30615},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":119.0,"restarts":3,"service":"lab-sync","state":"running","uptime_s":30595},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":461.6,"restarts":3,"service":"research","state":"running","uptime_s":30570},{"commit":"a21d6984b525","cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.8,"restarts":0,"service":"trader","state":"running","uptime_s":32123}],"cron":{"lab_ops":{"at":"2026-10-20T22:40:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T22:40:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-20T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.15,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T22:40:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f0f3678eccaa","bundle_pending":null,"lab_bundle":"f0f3678eccaa","last_ok":"2026-10-20T22:40:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
