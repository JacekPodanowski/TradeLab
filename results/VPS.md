# VPS · 2026-10-28 10:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 39m · restarts 13 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 9d 17h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 42m · restarts 48 · CPU 0.4% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9d 17h · restarts 0 · CPU 0.0% · mem 49 MiB of 128 MiB (38%)
- **harvester** running · up 5m · restarts 2 · CPU 4.9% · mem 440 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 43m · restarts 13 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 43m · restarts 13 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 40m · restarts 13 · CPU 112.7% · mem 1999 MiB of 4096 MiB (49%)
- **trader** running (healthy) · up 1d 20h · restarts 0 · CPU 95.7% · mem 204 MiB of 512 MiB (40%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 35.1 of 95.8 GB used

## Checkout
- main @ cbc322f (code 83dcee9) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-28 10:04 UTC (0m ago) · HEAD last moved 10-28 09:53 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 83dcee9 · dashboard 83dcee9 · lab-api 83dcee9 · lab-sync 83dcee9 · research 83dcee9 · trader efc9857 · main's code 83dcee9

## Cron
- lab_ops: last 10-28 10:04 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-28 10:05 UTC (0m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-28 09:07 UTC (57m ago), exit 0, 3.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 10:04 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 84b4b781f7dd · Lab 84b4b781f7dd · the same

## Research
- ON (default: default on) · queue 337 task(s), about 0.1 h · status 10-28 10:04 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T10:05:03+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"83dcee9","commit":"cbc322f","head_moved":"2026-10-28T09:53:12+00:00","last_fetch":"2026-10-28T10:04:50+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"83dcee9","dashboard":"83dcee9","lab-api":"83dcee9","lab-sync":"83dcee9","research":"83dcee9","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.1,"restarts":13,"service":"analyzer","state":"running","uptime_s":2340},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":841180},{"commit":null,"cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.7,"restarts":48,"service":"dashboard","state":"running","uptime_s":2571},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":49.1,"restarts":0,"service":"db","state":"running","uptime_s":841180},{"commit":null,"cpu_pct":4.94,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":439.5,"restarts":2,"service":"harvester","state":"running","uptime_s":340},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.4,"restarts":13,"service":"lab-api","state":"running","uptime_s":2620},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":109.5,"restarts":13,"service":"lab-sync","state":"running","uptime_s":2617},{"commit":null,"cpu_pct":112.74,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1998.8,"restarts":13,"service":"research","state":"running","uptime_s":2447},{"commit":"efc9857b8379","cpu_pct":95.72,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":204.5,"restarts":0,"service":"trader","state":"running","uptime_s":160646}],"cron":{"lab_ops":{"at":"2026-10-28T10:04:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-28T10:05:02+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-28T09:07:06+00:00","exit":0,"seconds":3.9}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":35.1},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":337,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T10:04:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"84b4b781f7dd","bundle_pending":null,"lab_bundle":"84b4b781f7dd","last_ok":"2026-10-28T10:04:48+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
