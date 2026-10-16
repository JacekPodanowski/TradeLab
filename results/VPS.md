# VPS · 2026-10-16 04:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 55m · restarts 9 · CPU 0.0% · mem 410 MiB of 1536 MiB (27%)
- **autoheal** running (healthy) · up 5d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 4d 9h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 4h 47m · restarts 1 · CPU 9.4% · mem 565 MiB of 1024 MiB (55%)
- **lab-api** running (healthy) · up 2h 55m · restarts 9 · CPU 4.2% · mem 56 MiB of 256 MiB (22%)
- **lab-sync** running · up 2h 55m · restarts 9 · CPU 0.0% · mem 103 MiB of 256 MiB (40%)
- **research** running · up 2h 53m · restarts 9 · CPU 0.0% · mem 541 MiB of 5632 MiB (10%)
- **trader** running (healthy) · up 16h 53m · restarts 0 · CPU 0.5% · mem 86 MiB of 256 MiB (33%)

## Disk
- data/: 5.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ 81757da (code 06bbd01) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-16 04:12 UTC (-1m ago) · HEAD last moved 10-16 04:10 UTC (1m ago)
- lock files: none

## Code each service runs
- analyzer 06bbd01 · dashboard 7d3ab9f · lab-api 06bbd01 · lab-sync 06bbd01 · research 06bbd01 · trader a21d698 · main's code 06bbd01

## Cron
- lab_ops: last 10-16 04:11 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 04:10 UTC (1m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-16 04:07 UTC (5m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 04:12 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader c49a63923721 · Lab c49a63923721 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 04:11 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T04:12:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"06bbd01","commit":"81757da","head_moved":"2026-10-16T04:10:58+00:00","last_fetch":"2026-10-16T04:12:04+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"06bbd01","dashboard":"7d3ab9f","lab-api":"06bbd01","lab-sync":"06bbd01","research":"06bbd01","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":409.5,"restarts":9,"service":"analyzer","state":"running","uptime_s":10519},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.9,"restarts":0,"service":"autoheal","state":"running","uptime_s":464053},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.9,"restarts":0,"service":"db","state":"running","uptime_s":378040},{"commit":null,"cpu_pct":9.43,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":565.3,"restarts":1,"service":"harvester","state":"running","uptime_s":17267},{"commit":null,"cpu_pct":4.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":55.6,"restarts":9,"service":"lab-api","state":"running","uptime_s":10522},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.4,"restarts":9,"service":"lab-sync","state":"running","uptime_s":10523},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":540.6,"restarts":9,"service":"research","state":"running","uptime_s":10436},{"commit":"a21d6984b525","cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":85.5,"restarts":0,"service":"trader","state":"running","uptime_s":60834}],"cron":{"lab_ops":{"at":"2026-10-16T04:11:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T04:10:04+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-16T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T04:11:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c49a63923721","bundle_pending":null,"lab_bundle":"c49a63923721","last_ok":"2026-10-16T04:12:00+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
