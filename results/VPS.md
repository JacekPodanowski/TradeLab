# VPS · 2026-10-11 22:32 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 51m · restarts 14 · CPU 0.0% · mem 194 MiB of 768 MiB (25%)
- **autoheal** running (healthy) · up 1d 3h · restarts 0 · CPU 7.7% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3h 20m · restarts 0 · CPU 0.2% · mem 26 MiB of 320 MiB (8%)
- **harvester** running · up 13h 16m · restarts 0 · CPU 58.2% · mem 600 MiB of 1024 MiB (59%)
- **lab-api** running (healthy) · up 54m · restarts 8 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 54m · restarts 14 · CPU 0.0% · mem 83 MiB of 256 MiB (33%)
- **research** running · up 53m · restarts 14 · CPU 0.2% · mem 240 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 4h 23m · restarts 0 · CPU 0.5% · mem 66 MiB of 256 MiB (26%)

## Disk
- data/: 3.51 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 19.8 of 95.8 GB used

## Checkout
- main @ 1e98b42 (code bd73c67) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-11 22:31 UTC (0m ago) · HEAD last moved 10-11 22:23 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer bd73c67 · dashboard 7d3ab9f · lab-api bd73c67 · lab-sync bd73c67 · research bd73c67 · trader b62f120 · main's code bd73c67

## Cron
- lab_ops: last 10-11 22:31 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-11 22:30 UTC (1m ago), exit 0, 1.8 s
- trader_autodeploy: last 10-11 22:07 UTC (25m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-11 22:31 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader eb8cc9ca573d · Lab eb8cc9ca573d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-11 22:31 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-11 19:23:54 UTC (2×): `KeyError: 'min_ratio'`

```json vps-facts
{"at":"2026-10-11T22:32:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"bd73c67","commit":"1e98b42","head_moved":"2026-10-11T22:23:23+00:00","last_fetch":"2026-10-11T22:31:38+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"bd73c67","dashboard":"7d3ab9f","lab-api":"bd73c67","lab-sync":"bd73c67","research":"bd73c67","trader":"b62f120"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":194.2,"restarts":14,"service":"analyzer","state":"running","uptime_s":3076},{"commit":null,"cpu_pct":7.73,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":98053},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":26.1,"restarts":0,"service":"db","state":"running","uptime_s":12040},{"commit":null,"cpu_pct":58.23,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":599.9,"restarts":0,"service":"harvester","state":"running","uptime_s":47781},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.5,"restarts":8,"service":"lab-api","state":"running","uptime_s":3248},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":83.4,"restarts":14,"service":"lab-sync","state":"running","uptime_s":3298},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":240.5,"restarts":14,"service":"research","state":"running","uptime_s":3234},{"commit":"b62f12030ea2","cpu_pct":0.5,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.3,"restarts":0,"service":"trader","state":"running","uptime_s":15839}],"cron":{"lab_ops":{"at":"2026-10-11T22:31:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-11T22:30:04+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-10-11T22:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":3.51,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":19.8},"errors":{"tradelab-research":{"count":2,"last":"2026-10-11 19:23:54","line":"KeyError: 'min_ratio'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-11T22:31:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"eb8cc9ca573d","bundle_pending":null,"lab_bundle":"eb8cc9ca573d","last_ok":"2026-10-11T22:31:37+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
