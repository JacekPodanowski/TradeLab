# VPS · 2026-10-15 14:08 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 21m · restarts 7 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 4d 18h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 18h · restarts 0 · CPU 0.0% · mem 31 MiB of 320 MiB (10%)
- **harvester** running · up 1h 43m · restarts 1 · CPU 10.7% · mem 421 MiB of 1024 MiB (41%)
- **lab-api** running (healthy) · up 21m · restarts 7 · CPU 0.2% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 21m · restarts 7 · CPU 0.0% · mem 77 MiB of 256 MiB (30%)
- **research** running · up 20m · restarts 7 · CPU 109.4% · mem 1136 MiB of 5632 MiB (20%)
- **trader** running (healthy) · up 2h 49m · restarts 0 · CPU 0.3% · mem 97 MiB of 256 MiB (38%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 7a2098a (code 04bd815) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-15 14:07 UTC (0m ago) · HEAD last moved 10-15 14:07 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer 04bd815 · dashboard 7d3ab9f · lab-api 04bd815 · lab-sync 04bd815 · research 04bd815 · trader a21d698 · main's code 04bd815

## Cron
- lab_ops: last 10-15 14:07 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-15 14:05 UTC (3m ago), exit 0, 0.6 s
- trader_autodeploy: last 10-15 14:07 UTC (1m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 14:07 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader fafa02bb248f · Lab fafa02bb248f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 14:07 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T14:08:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"04bd815","commit":"7a2098a","head_moved":"2026-10-15T14:07:46+00:00","last_fetch":"2026-10-15T14:07:46+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"04bd815","dashboard":"7d3ab9f","lab-api":"04bd815","lab-sync":"04bd815","research":"04bd815","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.7,"restarts":7,"service":"analyzer","state":"running","uptime_s":1275},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":413411},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":31.0,"restarts":0,"service":"db","state":"running","uptime_s":327398},{"commit":null,"cpu_pct":10.72,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":420.9,"restarts":1,"service":"harvester","state":"running","uptime_s":6191},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":7,"service":"lab-api","state":"running","uptime_s":1274},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":77.0,"restarts":7,"service":"lab-sync","state":"running","uptime_s":1278},{"commit":null,"cpu_pct":109.36,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1135.6,"restarts":7,"service":"research","state":"running","uptime_s":1217},{"commit":"a21d6984b525","cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":97.2,"restarts":0,"service":"trader","state":"running","uptime_s":10192}],"cron":{"lab_ops":{"at":"2026-10-15T14:07:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-15T14:05:01+00:00","exit":0,"seconds":0.6},"trader_autodeploy":{"at":"2026-10-15T14:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T14:07:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"fafa02bb248f","bundle_pending":null,"lab_bundle":"fafa02bb248f","last_ok":"2026-10-15T14:07:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
