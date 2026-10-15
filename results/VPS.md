# VPS · 2026-10-15 00:37 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1m · restarts 71 · CPU 48.4% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 5h · restarts 0 · CPU 6.7% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 2h 13m · restarts 0 · CPU 0.0% · mem 161 MiB of 1024 MiB (16%)
- **lab-api** running (healthy) · up 10m · restarts 29 · CPU 0.4% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 10m · restarts 35 · CPU 0.0% · mem 72 MiB of 256 MiB (28%)
- **research** running · up 10h 52m · restarts 35 · CPU 0.2% · mem 1866 MiB of 5632 MiB (33%)
- **trader** running (healthy) · up 21h 28m · restarts 0 · CPU 0.3% · mem 104 MiB of 256 MiB (41%)

## Disk
- data/: 5.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ 17a9f74 (code 9d018da) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-15 00:36 UTC (0m ago) · HEAD last moved 10-15 00:26 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 9d018da · dashboard 7d3ab9f · lab-api 9d018da · lab-sync 9d018da · research 7397f8a · trader a21d698 · main's code 9d018da

## Cron
- lab_ops: last 10-15 00:36 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 00:35 UTC (2m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-15 00:07 UTC (29m ago), exit 0, 4.6 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 00:36 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 94e93bd7b5ea · Lab 94e93bd7b5ea · the same

## Research
- ON (default: default on) · queue 355 task(s), about 0.1 h · status 10-15 00:27 UTC (9m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T00:37:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"9d018da","commit":"17a9f74","head_moved":"2026-10-15T00:26:47+00:00","last_fetch":"2026-10-15T00:36:10+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"9d018da","dashboard":"7d3ab9f","lab-api":"9d018da","lab-sync":"9d018da","research":"7397f8a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":48.39,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.9,"restarts":71,"service":"analyzer","state":"running","uptime_s":63},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":364752},{"commit":null,"cpu_pct":6.69,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":28.1,"restarts":0,"service":"db","state":"running","uptime_s":278739},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":161.0,"restarts":0,"service":"harvester","state":"running","uptime_s":8030},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.3,"restarts":29,"service":"lab-api","state":"running","uptime_s":609},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":72.3,"restarts":35,"service":"lab-sync","state":"running","uptime_s":623},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1865.7,"restarts":35,"service":"research","state":"running","uptime_s":39142},{"commit":"a21d6984b525","cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":104.4,"restarts":0,"service":"trader","state":"running","uptime_s":77321}],"cron":{"lab_ops":{"at":"2026-10-15T00:36:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T00:35:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-15T00:07:05+00:00","exit":0,"seconds":4.6}},"disk":{"data_gb":5.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":355,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T00:27:13+00:00"},"trader":{"broker_connected":true,"bundle_applied":"94e93bd7b5ea","bundle_pending":null,"lab_bundle":"94e93bd7b5ea","last_ok":"2026-10-15T00:36:08+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
