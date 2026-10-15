# VPS · 2026-10-15 13:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10m · restarts 7 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 4d 18h · restarts 0 · CPU 3.1% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 18h · restarts 0 · CPU 0.0% · mem 31 MiB of 320 MiB (10%)
- **harvester** running · up 1h 32m · restarts 1 · CPU 3.8% · mem 421 MiB of 1024 MiB (41%)
- **lab-api** running (healthy) · up 10m · restarts 7 · CPU 46.2% · mem 74 MiB of 256 MiB (29%)
- **lab-sync** running · up 10m · restarts 7 · CPU 0.0% · mem 75 MiB of 256 MiB (29%)
- **research** running · up 9m · restarts 7 · CPU 221.4% · mem 998 MiB of 5632 MiB (18%)
- **trader** running (healthy) · up 2h 38m · restarts 0 · CPU 0.7% · mem 97 MiB of 256 MiB (38%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 0d3ecdd (code 04bd815) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-15 13:56 UTC (0m ago) · HEAD last moved 10-15 13:46 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 04bd815 · dashboard 7d3ab9f · lab-api 04bd815 · lab-sync 04bd815 · research 04bd815 · trader a21d698 · main's code 04bd815

## Cron
- lab_ops: last 10-15 13:56 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 13:55 UTC (2m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-15 13:07 UTC (50m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 13:56 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader fafa02bb248f · Lab fafa02bb248f · the same

## Research
- ON (default: default on) · queue 170 task(s), about 0.0 h · status 10-15 13:57 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T13:57:03+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"04bd815","commit":"0d3ecdd","head_moved":"2026-10-15T13:46:51+00:00","last_fetch":"2026-10-15T13:56:14+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"04bd815","dashboard":"7d3ab9f","lab-api":"04bd815","lab-sync":"04bd815","research":"04bd815","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.7,"restarts":7,"service":"analyzer","state":"running","uptime_s":616},{"commit":null,"cpu_pct":3.09,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":412752},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":31.0,"restarts":0,"service":"db","state":"running","uptime_s":326739},{"commit":null,"cpu_pct":3.75,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":420.6,"restarts":1,"service":"harvester","state":"running","uptime_s":5533},{"commit":null,"cpu_pct":46.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.0,"restarts":7,"service":"lab-api","state":"running","uptime_s":615},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":74.9,"restarts":7,"service":"lab-sync","state":"running","uptime_s":619},{"commit":null,"cpu_pct":221.4,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":997.7,"restarts":7,"service":"research","state":"running","uptime_s":559},{"commit":"a21d6984b525","cpu_pct":0.68,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":96.6,"restarts":0,"service":"trader","state":"running","uptime_s":9533}],"cron":{"lab_ops":{"at":"2026-10-15T13:56:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T13:55:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-15T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":170,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T13:57:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"fafa02bb248f","bundle_pending":null,"lab_bundle":"fafa02bb248f","last_ok":"2026-10-15T13:56:12+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
