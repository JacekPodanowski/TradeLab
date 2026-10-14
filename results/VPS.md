# VPS · 2026-10-14 08:33 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 10m · restarts 32 · CPU 0.0% · mem 490 MiB of 768 MiB (64%)
- **autoheal** running (healthy) · up 3d 13h · restarts 0 · CPU 4.5% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 2d 13h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 1h 11m · restarts 3 · CPU 6.2% · mem 418 MiB of 1024 MiB (41%)
- **lab-api** running (healthy) · up 7h 14m · restarts 26 · CPU 1.1% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 7h 14m · restarts 32 · CPU 0.0% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 7h 4m · restarts 33 · CPU 0.0% · mem 377 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 5h 24m · restarts 0 · CPU 0.3% · mem 69 MiB of 256 MiB (27%)

## Disk
- data/: 5.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ 58540c6 (code 197f6ef) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-14 08:32 UTC (0m ago) · HEAD last moved 10-14 08:20 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 197f6ef · dashboard 7d3ab9f · lab-api 197f6ef · lab-sync 197f6ef · research 197f6ef · trader a21d698 · main's code 197f6ef

## Cron
- lab_ops: last 10-14 08:32 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 08:30 UTC (2m ago), exit 0, 2.4 s
- trader_autodeploy: last 10-14 08:07 UTC (26m ago), exit 0, 0.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 08:32 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader bb1f6916b596 · Lab bb1f6916b596 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-14 08:32 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (22×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-14T08:33:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"197f6ef","commit":"58540c6","head_moved":"2026-10-14T08:20:10+00:00","last_fetch":"2026-10-14T08:32:41+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"197f6ef","dashboard":"7d3ab9f","lab-api":"197f6ef","lab-sync":"197f6ef","research":"197f6ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":490.1,"restarts":32,"service":"analyzer","state":"running","uptime_s":25828},{"commit":null,"cpu_pct":4.5,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":306912},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.8,"restarts":0,"service":"db","state":"running","uptime_s":220899},{"commit":null,"cpu_pct":6.16,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":417.7,"restarts":3,"service":"harvester","state":"running","uptime_s":4261},{"commit":null,"cpu_pct":1.11,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":26,"service":"lab-api","state":"running","uptime_s":26062},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":101.6,"restarts":32,"service":"lab-sync","state":"running","uptime_s":26097},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":377.1,"restarts":33,"service":"research","state":"running","uptime_s":25478},{"commit":"a21d6984b525","cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.4,"restarts":0,"service":"trader","state":"running","uptime_s":19481}],"cron":{"lab_ops":{"at":"2026-10-14T08:32:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T08:30:03+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-10-14T08:07:02+00:00","exit":0,"seconds":0.1}},"disk":{"data_gb":5.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{"tradelab-research":{"count":22,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T08:32:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"bb1f6916b596","bundle_pending":null,"lab_bundle":"bb1f6916b596","last_ok":"2026-10-14T08:32:40+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
