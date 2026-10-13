# VPS · 2026-10-13 00:31 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9m · restarts 27 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 2d 5h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 5h · restarts 0 · CPU 0.0% · mem 22 MiB of 320 MiB (7%)
- **harvester** running · up 1h 35m · restarts 5 · CPU 8.7% · mem 561 MiB of 1024 MiB (55%)
- **lab-api** running (healthy) · up 10m · restarts 21 · CPU 0.3% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 10m · restarts 27 · CPU 0.0% · mem 77 MiB of 256 MiB (30%)
- **research** running · up 10m · restarts 28 · CPU 106.0% · mem 935 MiB of 5632 MiB (17%)
- **trader** running (healthy) · up 21h 22m · restarts 0 · CPU 8.0% · mem 35 MiB of 256 MiB (14%)

## Disk
- data/: 5.1 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.1 of 95.8 GB used

## Checkout
- main @ b660670 (code 7d22e14) · behind main 0 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-13 00:30 UTC (0m ago) · HEAD last moved 10-13 00:20 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 7d22e14 · dashboard 7d3ab9f · lab-api 7d22e14 · lab-sync 7d22e14 · research 7d22e14 · trader 1a80d4c · main's code 7d22e14

## Cron
- lab_ops: last 10-13 00:30 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-13 00:30 UTC (0m ago), exit 0, 4.4 s
- trader_autodeploy: last 10-13 00:07 UTC (23m ago), exit 0, 4.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 00:30 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader ca3f4d8a6465 · Lab ca3f4d8a6465 · the same

## Research
- ON (default: default on) · queue 62 task(s), about 0.0 h · status 10-13 00:31 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-13T00:31:03+00:00","checkout":{"behind":0,"branch":"main","changed":9,"code_commit":"7d22e14","commit":"b660670","head_moved":"2026-10-13T00:20:37+00:00","last_fetch":"2026-10-13T00:30:58+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7d22e14","dashboard":"7d3ab9f","lab-api":"7d22e14","lab-sync":"7d22e14","research":"7d22e14","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":27,"service":"analyzer","state":"running","uptime_s":592},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":191593},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.0,"restarts":0,"service":"db","state":"running","uptime_s":105579},{"commit":null,"cpu_pct":8.68,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":561.2,"restarts":5,"service":"harvester","state":"running","uptime_s":5711},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.2,"restarts":21,"service":"lab-api","state":"running","uptime_s":605},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":76.7,"restarts":27,"service":"lab-sync","state":"running","uptime_s":633},{"commit":null,"cpu_pct":106.01,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":935.1,"restarts":28,"service":"research","state":"running","uptime_s":614},{"commit":"1a80d4ccc6b8","cpu_pct":8.0,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":35.1,"restarts":0,"service":"trader","state":"running","uptime_s":76968}],"cron":{"lab_ops":{"at":"2026-10-13T00:30:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-13T00:30:06+00:00","exit":0,"seconds":4.4},"trader_autodeploy":{"at":"2026-10-13T00:07:05+00:00","exit":0,"seconds":4.4}},"disk":{"data_gb":5.1,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.1},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":62,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T00:31:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ca3f4d8a6465","bundle_pending":null,"lab_bundle":"ca3f4d8a6465","last_ok":"2026-10-13T00:30:55+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
