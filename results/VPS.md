# VPS · 2026-10-11 23:36 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 55m · restarts 14 · CPU 0.0% · mem 188 MiB of 768 MiB (25%)
- **autoheal** running (healthy) · up 1d 4h · restarts 0 · CPU 1.7% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4h 24m · restarts 0 · CPU 0.0% · mem 26 MiB of 320 MiB (8%)
- **harvester** running · up 14h 20m · restarts 0 · CPU 88.1% · mem 607 MiB of 1024 MiB (59%)
- **lab-api** running (healthy) · up 1h 58m · restarts 8 · CPU 4.8% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 1h 58m · restarts 14 · CPU 0.0% · mem 86 MiB of 256 MiB (33%)
- **research** running · up 1h 57m · restarts 14 · CPU 0.1% · mem 245 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 5h 27m · restarts 0 · CPU 55.9% · mem 68 MiB of 256 MiB (26%)

## Disk
- data/: 3.53 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 19.8 of 95.8 GB used

## Checkout
- main @ dda5ed0 (code bd73c67) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-11 23:35 UTC (0m ago) · HEAD last moved 10-11 23:35 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer bd73c67 · dashboard 7d3ab9f · lab-api bd73c67 · lab-sync bd73c67 · research bd73c67 · trader b62f120 · main's code bd73c67

## Cron
- lab_ops: last 10-11 23:35 UTC (1m ago), exit 0, 0.4 s
- lab_watchdog: last 10-11 23:35 UTC (1m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-11 23:07 UTC (29m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-11 23:35 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 0de6976d315e · Lab 0de6976d315e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-11 23:35 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-11 19:23:54 UTC (2×): `KeyError: 'min_ratio'`

```json vps-facts
{"at":"2026-10-11T23:36:03+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"bd73c67","commit":"dda5ed0","head_moved":"2026-10-11T23:35:38+00:00","last_fetch":"2026-10-11T23:35:39+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"bd73c67","dashboard":"7d3ab9f","lab-api":"bd73c67","lab-sync":"bd73c67","research":"bd73c67","trader":"b62f120"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":188.2,"restarts":14,"service":"analyzer","state":"running","uptime_s":6917},{"commit":null,"cpu_pct":1.73,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":101893},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":26.2,"restarts":0,"service":"db","state":"running","uptime_s":15880},{"commit":null,"cpu_pct":88.14,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":607.2,"restarts":0,"service":"harvester","state":"running","uptime_s":51622},{"commit":null,"cpu_pct":4.8,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":64.9,"restarts":8,"service":"lab-api","state":"running","uptime_s":7089},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":85.5,"restarts":14,"service":"lab-sync","state":"running","uptime_s":7138},{"commit":null,"cpu_pct":0.15,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":245.3,"restarts":14,"service":"research","state":"running","uptime_s":7075},{"commit":"b62f12030ea2","cpu_pct":55.89,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.5,"restarts":0,"service":"trader","state":"running","uptime_s":19679}],"cron":{"lab_ops":{"at":"2026-10-11T23:35:02+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-10-11T23:35:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-11T23:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":3.53,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":19.8},"errors":{"tradelab-research":{"count":2,"last":"2026-10-11 19:23:54","line":"KeyError: 'min_ratio'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-11T23:35:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"0de6976d315e","bundle_pending":null,"lab_bundle":"0de6976d315e","last_ok":"2026-10-11T23:35:36+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
