# VPS · 2026-10-17 20:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 22m · restarts 0 · CPU 0.0% · mem 78 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 7d 1h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 2m · restarts 0 · CPU 0.2% · mem 70 MiB of 256 MiB (27%)
- **db** running (healthy) · up 2m · restarts 0 · CPU 0.0% · mem 25 MiB of 128 MiB (20%)
- **harvester** running · up 10m · restarts 12 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 2m · restarts 1 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1m · restarts 1 · CPU 0.0% · mem 70 MiB of 256 MiB (28%)
- **research** running · up 1m · restarts 1 · CPU 103.9% · mem 724 MiB of 4608 MiB (16%)
- **trader** running (healthy) · up 5h 22m · restarts 0 · CPU 1.6% · mem 180 MiB of 256 MiB (70%)

## Disk
- data/: 6.07 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.9 of 95.8 GB used

## Checkout
- main @ ecb2529 (code 608c786) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-17 20:49 UTC (0m ago) · HEAD last moved 10-17 20:48 UTC (1m ago)
- lock files: none

## Code each service runs
- analyzer 93ccc8d · dashboard 608c786 · lab-api 608c786 · lab-sync 608c786 · research 608c786 · trader a21d698 · main's code 608c786

## Cron
- lab_ops: last 10-17 20:49 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 20:50 UTC (0m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-17 20:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 20:49 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader b55e5fb507fb · Lab b55e5fb507fb · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-17 20:48 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T20:50:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"608c786","commit":"ecb2529","head_moved":"2026-10-17T20:48:38+00:00","last_fetch":"2026-10-17T20:49:42+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"93ccc8d","dashboard":"608c786","lab-api":"608c786","lab-sync":"608c786","research":"608c786","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":77.7,"restarts":0,"service":"analyzer","state":"running","uptime_s":19339},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":610333},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.6,"restarts":0,"service":"dashboard","state":"running","uptime_s":126},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":25.1,"restarts":0,"service":"db","state":"running","uptime_s":126},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":12.0,"restarts":12,"service":"harvester","state":"running","uptime_s":640},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.3,"restarts":1,"service":"lab-api","state":"running","uptime_s":125},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":70.4,"restarts":1,"service":"lab-sync","state":"running","uptime_s":93},{"commit":null,"cpu_pct":103.92,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":723.8,"restarts":1,"service":"research","state":"running","uptime_s":78},{"commit":"a21d6984b525","cpu_pct":1.59,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":179.7,"restarts":0,"service":"trader","state":"running","uptime_s":19339}],"cron":{"lab_ops":{"at":"2026-10-17T20:49:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T20:50:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-17T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.07,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T20:48:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b55e5fb507fb","bundle_pending":null,"lab_bundle":"b55e5fb507fb","last_ok":"2026-10-17T20:49:40+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
