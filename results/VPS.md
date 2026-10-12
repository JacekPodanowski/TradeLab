# VPS · 2026-10-12 12:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10m · restarts 23 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 16h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 16h 49m · restarts 0 · CPU 0.0% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 20m · restarts 1 · CPU 2.5% · mem 512 MiB of 1024 MiB (50%)
- **lab-api** running (healthy) · up 9m · restarts 17 · CPU 0.3% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 10m · restarts 23 · CPU 0.0% · mem 66 MiB of 256 MiB (26%)
- **research** running · up 10m · restarts 24 · CPU 0.0% · mem 174 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 8h 52m · restarts 0 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)

## Disk
- data/: 5.05 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.9 of 95.8 GB used

## Checkout
- main @ 61d6458 (code 5418eef) · behind main 0 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-12 12:00 UTC (0m ago) · HEAD last moved 10-12 11:50 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 5418eef · dashboard 7d3ab9f · lab-api 5418eef · lab-sync 5418eef · research 5418eef · trader 1a80d4c · main's code 5418eef

## Cron
- lab_ops: last 10-12 12:00 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 12:00 UTC (0m ago), exit 0, 2.7 s
- trader_autodeploy: last 10-12 11:07 UTC (54m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 12:00 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader d9073e3ea35f · Lab d9073e3ea35f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 12:01 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T12:01:03+00:00","checkout":{"behind":0,"branch":"main","changed":9,"code_commit":"5418eef","commit":"61d6458","head_moved":"2026-10-12T11:50:21+00:00","last_fetch":"2026-10-12T12:00:38+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5418eef","dashboard":"7d3ab9f","lab-api":"5418eef","lab-sync":"5418eef","research":"5418eef","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.7,"restarts":23,"service":"analyzer","state":"running","uptime_s":605},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":146592},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.8,"restarts":0,"service":"db","state":"running","uptime_s":60579},{"commit":null,"cpu_pct":2.51,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":512.5,"restarts":1,"service":"harvester","state":"running","uptime_s":1211},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.2,"restarts":17,"service":"lab-api","state":"running","uptime_s":592},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":66.1,"restarts":23,"service":"lab-sync","state":"running","uptime_s":647},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":174.0,"restarts":24,"service":"research","state":"running","uptime_s":600},{"commit":"1a80d4ccc6b8","cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.3,"restarts":0,"service":"trader","state":"running","uptime_s":31967}],"cron":{"lab_ops":{"at":"2026-10-12T12:00:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T12:00:04+00:00","exit":0,"seconds":2.7},"trader_autodeploy":{"at":"2026-10-12T11:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.05,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.9},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T12:01:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d9073e3ea35f","bundle_pending":null,"lab_bundle":"d9073e3ea35f","last_ok":"2026-10-12T12:00:35+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
