# VPS · 2026-10-21 03:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 39m · restarts 3 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 10h · restarts 0 · CPU 4.5% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 42m · restarts 16 · CPU 0.6% · mem 65 MiB of 256 MiB (26%)
- **db** running (healthy) · up 2d 10h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 4h 42m · restarts 0 · CPU 36.1% · mem 456 MiB of 1024 MiB (44%)
- **lab-api** running (healthy) · up 42m · restarts 3 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 43m · restarts 4 · CPU 0.0% · mem 96 MiB of 256 MiB (38%)
- **research** running · up 41m · restarts 4 · CPU 303.8% · mem 1082 MiB of 5632 MiB (19%)
- **trader** running (healthy) · up 13h 19m · restarts 0 · CPU 0.3% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.24 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.1 of 95.8 GB used

## Checkout
- main @ c99fd66 (code d1b79a5) · behind main 0 (as of the last fetch) · 8 changed tracked file(s)
- last fetch 10-21 03:04 UTC (0m ago) · HEAD last moved 10-21 02:53 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer d1b79a5 · dashboard d1b79a5 · lab-api d1b79a5 · lab-sync d1b79a5 · research d1b79a5 · trader a21d698 · main's code d1b79a5

## Cron
- lab_ops: last 10-21 03:04 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-21 03:05 UTC (-1m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-21 02:07 UTC (58m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 03:04 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 541ffc6cba46 · Lab 541ffc6cba46 · the same

## Research
- ON (default: default on) · queue 1 task(s), about 0.0 h · status 10-21 03:05 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T03:05:02+00:00","checkout":{"behind":0,"branch":"main","changed":8,"code_commit":"d1b79a5","commit":"c99fd66","head_moved":"2026-10-21T02:53:19+00:00","last_fetch":"2026-10-21T03:04:51+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d1b79a5","dashboard":"d1b79a5","lab-api":"d1b79a5","lab-sync":"d1b79a5","research":"d1b79a5","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.8,"restarts":3,"service":"analyzer","state":"running","uptime_s":2353},{"commit":null,"cpu_pct":4.53,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":8.0,"restarts":0,"service":"autoheal","state":"running","uptime_s":211179},{"commit":null,"cpu_pct":0.58,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.3,"restarts":16,"service":"dashboard","state":"running","uptime_s":2548},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.2,"restarts":0,"service":"db","state":"running","uptime_s":211179},{"commit":null,"cpu_pct":36.13,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":455.6,"restarts":0,"service":"harvester","state":"running","uptime_s":16970},{"commit":null,"cpu_pct":0.18,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.9,"restarts":3,"service":"lab-api","state":"running","uptime_s":2564},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":96.3,"restarts":4,"service":"lab-sync","state":"running","uptime_s":2604},{"commit":null,"cpu_pct":303.83,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1082.4,"restarts":4,"service":"research","state":"running","uptime_s":2502},{"commit":"a21d6984b525","cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.3,"restarts":0,"service":"trader","state":"running","uptime_s":47964}],"cron":{"lab_ops":{"at":"2026-10-21T03:04:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-21T03:05:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-21T02:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.24,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.1},"errors":{},"research":{"cores_in_use":1,"next_change":null,"queue_eta_h":0.0,"queue_tasks":1,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T03:05:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"541ffc6cba46","bundle_pending":null,"lab_bundle":"541ffc6cba46","last_ok":"2026-10-21T03:04:49+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
