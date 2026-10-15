# VPS · 2026-10-15 01:21 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1m · restarts 85 · CPU 41.1% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 6h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 6h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 2h 57m · restarts 0 · CPU 0.0% · mem 21 MiB of 1024 MiB (2%)
- **lab-api** running (healthy) · up 54m · restarts 29 · CPU 0.2% · mem 15 MiB of 256 MiB (6%)
- **lab-sync** running · up 54m · restarts 35 · CPU 0.0% · mem 53 MiB of 256 MiB (21%)
- **research** running · up 43m · restarts 36 · CPU 212.7% · mem 2158 MiB of 5632 MiB (38%)
- **trader** running (healthy) · up 22h 12m · restarts 0 · CPU 0.3% · mem 60 MiB of 256 MiB (23%)

## Disk
- data/: 5.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ b44d33a (code 9d018da) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-15 01:20 UTC (0m ago) · HEAD last moved 10-15 01:14 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 9d018da · dashboard 7d3ab9f · lab-api 9d018da · lab-sync 9d018da · research 9d018da · trader a21d698 · main's code 9d018da

## Cron
- lab_ops: last 10-15 01:20 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 01:20 UTC (0m ago), exit 0, 7.7 s
- trader_autodeploy: last 10-15 01:07 UTC (13m ago), exit 0, 5.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 01:20 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 84ec0b7859ce · Lab 84ec0b7859ce · the same

## Research
- ON (default: default on) · queue 71 task(s), about 0.0 h · status 10-15 01:21 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T01:21:02+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"9d018da","commit":"b44d33a","head_moved":"2026-10-15T01:14:05+00:00","last_fetch":"2026-10-15T01:20:34+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"9d018da","dashboard":"7d3ab9f","lab-api":"9d018da","lab-sync":"9d018da","research":"9d018da","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":41.09,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":768.0,"restarts":85,"service":"analyzer","state":"running","uptime_s":91},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":367392},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":28.3,"restarts":0,"service":"db","state":"running","uptime_s":281379},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":20.9,"restarts":0,"service":"harvester","state":"running","uptime_s":10670},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":14.6,"restarts":29,"service":"lab-api","state":"running","uptime_s":3249},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":53.2,"restarts":35,"service":"lab-sync","state":"running","uptime_s":3263},{"commit":null,"cpu_pct":212.7,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":2157.6,"restarts":36,"service":"research","state":"running","uptime_s":2626},{"commit":"a21d6984b525","cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":60.0,"restarts":0,"service":"trader","state":"running","uptime_s":79961}],"cron":{"lab_ops":{"at":"2026-10-15T01:20:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T01:20:09+00:00","exit":0,"seconds":7.7},"trader_autodeploy":{"at":"2026-10-15T01:07:07+00:00","exit":0,"seconds":5.1}},"disk":{"data_gb":5.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":71,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T01:21:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"84ec0b7859ce","bundle_pending":null,"lab_bundle":"84ec0b7859ce","last_ok":"2026-10-15T01:20:32+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
