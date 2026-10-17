# VPS · 2026-10-17 01:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 39m · restarts 4 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 6d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 5h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 54m · restarts 1 · CPU 0.0% · mem 41 MiB of 1024 MiB (4%)
- **lab-api** running (healthy) · up 43m · restarts 4 · CPU 0.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 43m · restarts 4 · CPU 0.0% · mem 84 MiB of 256 MiB (33%)
- **research** running · up 42m · restarts 4 · CPU 106.3% · mem 1488 MiB of 4608 MiB (32%)
- **trader** running (healthy) · up 13h 31m · restarts 0 · CPU 7.8% · mem 182 MiB of 256 MiB (71%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ 3bc8fc6 (code ca6dac8) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 10-17 01:09 UTC (0m ago) · HEAD last moved 10-17 00:57 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer ca6dac8 · dashboard 7d3ab9f · lab-api ca6dac8 · lab-sync ca6dac8 · research ca6dac8 · trader a21d698 · main's code ca6dac8

## Cron
- lab_ops: last 10-17 01:09 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 01:10 UTC (0m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-17 01:07 UTC (2m ago), exit 0, 3.7 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 01:09 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 2de3e2634eda · Lab 2de3e2634eda · the same

## Research
- ON (default: default on) · queue 447 task(s), about 0.2 h · status 10-17 01:10 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T01:10:02+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"ca6dac8","commit":"3bc8fc6","head_moved":"2026-10-17T00:57:50+00:00","last_fetch":"2026-10-17T01:09:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ca6dac8","dashboard":"7d3ab9f","lab-api":"ca6dac8","lab-sync":"ca6dac8","research":"ca6dac8","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.8,"restarts":4,"service":"analyzer","state":"running","uptime_s":2355},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":539532},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.5,"restarts":0,"service":"db","state":"running","uptime_s":453518},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":41.2,"restarts":1,"service":"harvester","state":"running","uptime_s":3285},{"commit":null,"cpu_pct":0.5,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":4,"service":"lab-api","state":"running","uptime_s":2603},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":84.3,"restarts":4,"service":"lab-sync","state":"running","uptime_s":2628},{"commit":null,"cpu_pct":106.28,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1487.9,"restarts":4,"service":"research","state":"running","uptime_s":2555},{"commit":"a21d6984b525","cpu_pct":7.78,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":182.0,"restarts":0,"service":"trader","state":"running","uptime_s":48676}],"cron":{"lab_ops":{"at":"2026-10-17T01:09:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T01:10:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-17T01:07:05+00:00","exit":0,"seconds":3.7}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.2,"queue_tasks":447,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T01:10:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2de3e2634eda","bundle_pending":null,"lab_bundle":"2de3e2634eda","last_ok":"2026-10-17T01:09:24+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
