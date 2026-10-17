# VPS · 2026-10-17 01:40 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9m · restarts 5 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 6d 6h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 6h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 1h 24m · restarts 1 · CPU 0.0% · mem 64 MiB of 1024 MiB (6%)
- **lab-api** running (healthy) · up 10m · restarts 5 · CPU 2.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10m · restarts 5 · CPU 0.0% · mem 82 MiB of 256 MiB (32%)
- **research** running · up 9m · restarts 5 · CPU 224.6% · mem 1317 MiB of 4608 MiB (29%)
- **trader** running (healthy) · up 14h 1m · restarts 0 · CPU 17.2% · mem 175 MiB of 256 MiB (68%)

## Disk
- data/: 5.79 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.6 of 95.8 GB used

## Checkout
- main @ 0045d9f (code 3d1c81f) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-17 01:39 UTC (0m ago) · HEAD last moved 10-17 01:29 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 3d1c81f · dashboard 7d3ab9f · lab-api 3d1c81f · lab-sync 3d1c81f · research 3d1c81f · trader a21d698 · main's code 3d1c81f

## Cron
- lab_ops: last 10-17 01:39 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 01:40 UTC (0m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-17 01:07 UTC (32m ago), exit 0, 3.7 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 01:39 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 8fa9ee4525f4 · Lab 8fa9ee4525f4 · the same

## Research
- ON (default: default on) · queue 222 task(s), about 0.1 h · status 10-17 01:40 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T01:40:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"3d1c81f","commit":"0045d9f","head_moved":"2026-10-17T01:29:39+00:00","last_fetch":"2026-10-17T01:39:08+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3d1c81f","dashboard":"7d3ab9f","lab-api":"3d1c81f","lab-sync":"3d1c81f","research":"3d1c81f","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":5,"service":"analyzer","state":"running","uptime_s":552},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":541332},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.5,"restarts":0,"service":"db","state":"running","uptime_s":455319},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":64.1,"restarts":1,"service":"harvester","state":"running","uptime_s":5086},{"commit":null,"cpu_pct":2.4,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":5,"service":"lab-api","state":"running","uptime_s":617},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":81.7,"restarts":5,"service":"lab-sync","state":"running","uptime_s":633},{"commit":null,"cpu_pct":224.55,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1316.9,"restarts":5,"service":"research","state":"running","uptime_s":579},{"commit":"a21d6984b525","cpu_pct":17.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":175.0,"restarts":0,"service":"trader","state":"running","uptime_s":50477}],"cron":{"lab_ops":{"at":"2026-10-17T01:39:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T01:40:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-17T01:07:05+00:00","exit":0,"seconds":3.7}},"disk":{"data_gb":5.79,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.6},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":222,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T01:40:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8fa9ee4525f4","bundle_pending":null,"lab_bundle":"8fa9ee4525f4","last_ok":"2026-10-17T01:39:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
