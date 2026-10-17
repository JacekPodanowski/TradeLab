# VPS · 2026-10-17 15:33 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5m · restarts 0 · CPU 0.0% · mem 49 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 6d 20h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 20h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 0m · restarts 7 · CPU 0.0% · mem 16 MiB of 1024 MiB (2%)
- **lab-api** running (healthy) · up 5m · restarts 0 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 5m · restarts 0 · CPU 59.7% · mem 77 MiB of 256 MiB (30%)
- **research** running · up 5m · restarts 0 · CPU 203.0% · mem 2138 MiB of 4608 MiB (46%)
- **trader** running (healthy) · up 5m · restarts 0 · CPU 1.1% · mem 78 MiB of 256 MiB (30%)

## Disk
- data/: 6.06 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.8 of 95.8 GB used

## Checkout
- main @ 6ae196e (code 93ccc8d) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-17 15:33 UTC (-1m ago) · HEAD last moved 10-17 15:27 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 93ccc8d · dashboard 7d3ab9f · lab-api 93ccc8d · lab-sync 93ccc8d · research 93ccc8d · trader a21d698 · main's code 93ccc8d

## Cron
- lab_ops: last 10-17 15:32 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 15:30 UTC (2m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-17 15:07 UTC (26m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 15:33 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader b7a4f5884e09 · Lab b7a4f5884e09 · the same

## Research
- ON (default: default on) · queue 154 task(s), about 0.1 h · status 10-17 15:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T15:33:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"93ccc8d","commit":"6ae196e","head_moved":"2026-10-17T15:27:50+00:00","last_fetch":"2026-10-17T15:33:04+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"93ccc8d","dashboard":"7d3ab9f","lab-api":"93ccc8d","lab-sync":"93ccc8d","research":"93ccc8d","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":48.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":318},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":591311},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.9,"restarts":0,"service":"db","state":"running","uptime_s":505298},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":15.8,"restarts":7,"service":"harvester","state":"running","uptime_s":3642},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.9,"restarts":0,"service":"lab-api","state":"running","uptime_s":318},{"commit":null,"cpu_pct":59.74,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":76.7,"restarts":0,"service":"lab-sync","state":"running","uptime_s":318},{"commit":null,"cpu_pct":203.04,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2138.1,"restarts":0,"service":"research","state":"running","uptime_s":318},{"commit":"a21d6984b525","cpu_pct":1.09,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":77.5,"restarts":0,"service":"trader","state":"running","uptime_s":318}],"cron":{"lab_ops":{"at":"2026-10-17T15:32:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T15:30:03+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-17T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.06,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.8},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":154,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T15:33:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b7a4f5884e09","bundle_pending":null,"lab_bundle":"b7a4f5884e09","last_ok":"2026-10-17T15:33:00+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
