# VPS · 2026-10-20 22:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 19m · restarts 2 · CPU 0.0% · mem 141 MiB of 1984 MiB (7%)
- **autoheal** running (healthy) · up 2d 6h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 8h 18m · restarts 15 · CPU 0.2% · mem 109 MiB of 256 MiB (43%)
- **db** running (healthy) · up 2d 6h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 7m · restarts 0 · CPU 18.5% · mem 405 MiB of 1024 MiB (40%)
- **lab-api** running (healthy) · up 8h 19m · restarts 2 · CPU 0.3% · mem 67 MiB of 256 MiB (26%)
- **lab-sync** running · up 8h 18m · restarts 3 · CPU 0.0% · mem 115 MiB of 256 MiB (45%)
- **research** running · up 8h 18m · restarts 3 · CPU 0.0% · mem 459 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 8h 44m · restarts 0 · CPU 6.8% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.15 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.4 of 95.8 GB used

## Checkout
- main @ 5c1240e (code 4ad3e89) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-20 22:29 UTC (0m ago) · HEAD last moved 10-20 22:26 UTC (3m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-20 22:29 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 22:30 UTC (-1m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-20 22:07 UTC (23m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 22:29 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader f0f3678eccaa · Lab f0f3678eccaa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 22:29 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T22:30:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"4ad3e89","commit":"5c1240e","head_moved":"2026-10-20T22:26:45+00:00","last_fetch":"2026-10-20T22:29:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":141.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":29956},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":194679},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":108.9,"restarts":15,"service":"dashboard","state":"running","uptime_s":29934},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":194679},{"commit":null,"cpu_pct":18.52,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":405.4,"restarts":0,"service":"harvester","state":"running","uptime_s":470},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":29955},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":115.1,"restarts":3,"service":"lab-sync","state":"running","uptime_s":29935},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":458.6,"restarts":3,"service":"research","state":"running","uptime_s":29909},{"commit":"a21d6984b525","cpu_pct":6.82,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.8,"restarts":0,"service":"trader","state":"running","uptime_s":31463}],"cron":{"lab_ops":{"at":"2026-10-20T22:29:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T22:30:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-20T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.15,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T22:29:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f0f3678eccaa","bundle_pending":null,"lab_bundle":"f0f3678eccaa","last_ok":"2026-10-20T22:29:50+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
