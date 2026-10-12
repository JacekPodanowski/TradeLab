# VPS · 2026-10-12 12:52 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5m · restarts 25 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 17h · restarts 0 · CPU 3.4% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 17h 40m · restarts 0 · CPU 2.8% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 1h 11m · restarts 1 · CPU 0.0% · mem 43 MiB of 1024 MiB (4%)
- **lab-api** running (healthy) · up 9m · restarts 19 · CPU 0.5% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 10m · restarts 25 · CPU 0.0% · mem 70 MiB of 256 MiB (28%)
- **research** running · up 9m · restarts 26 · CPU 365.7% · mem 1039 MiB of 5632 MiB (18%)
- **trader** running (healthy) · up 9h 43m · restarts 0 · CPU 0.5% · mem 67 MiB of 256 MiB (26%)

## Disk
- data/: 5.05 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.9 of 95.8 GB used

## Checkout
- main @ 441c4e6 (code 24ad9d3) · behind main 0 (as of the last fetch) · 12 changed tracked file(s)
- last fetch 10-12 12:51 UTC (0m ago) · HEAD last moved 10-12 12:42 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 24ad9d3 · dashboard 7d3ab9f · lab-api 24ad9d3 · lab-sync 24ad9d3 · research 24ad9d3 · trader 1a80d4c · main's code 24ad9d3

## Cron
- lab_ops: last 10-12 12:51 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-12 12:50 UTC (2m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-12 12:07 UTC (45m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 12:51 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 770722566c8e · Lab 770722566c8e · the same

## Research
- ON (default: default on) · queue 98 task(s), about 0.1 h · status 10-12 12:52 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T12:52:02+00:00","checkout":{"behind":0,"branch":"main","changed":12,"code_commit":"24ad9d3","commit":"441c4e6","head_moved":"2026-10-12T12:42:08+00:00","last_fetch":"2026-10-12T12:51:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"24ad9d3","dashboard":"7d3ab9f","lab-api":"24ad9d3","lab-sync":"24ad9d3","research":"24ad9d3","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.7,"restarts":25,"service":"analyzer","state":"running","uptime_s":357},{"commit":null,"cpu_pct":3.44,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.9,"restarts":0,"service":"autoheal","state":"running","uptime_s":149651},{"commit":null,"cpu_pct":2.77,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.7,"restarts":0,"service":"db","state":"running","uptime_s":63638},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":42.9,"restarts":1,"service":"harvester","state":"running","uptime_s":4270},{"commit":null,"cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.2,"restarts":19,"service":"lab-api","state":"running","uptime_s":582},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":70.5,"restarts":25,"service":"lab-sync","state":"running","uptime_s":601},{"commit":null,"cpu_pct":365.67,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1039.4,"restarts":26,"service":"research","state":"running","uptime_s":598},{"commit":"1a80d4ccc6b8","cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":0,"service":"trader","state":"running","uptime_s":35026}],"cron":{"lab_ops":{"at":"2026-10-12T12:51:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-12T12:50:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-12T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.05,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.9},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":98,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T12:52:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"770722566c8e","bundle_pending":null,"lab_bundle":"770722566c8e","last_ok":"2026-10-12T12:51:26+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
