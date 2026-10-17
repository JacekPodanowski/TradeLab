# VPS · 2026-10-17 00:48 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 17m · restarts 4 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 6d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 5h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 32m · restarts 1 · CPU 42.0% · mem 490 MiB of 1024 MiB (48%)
- **lab-api** running (healthy) · up 21m · restarts 4 · CPU 0.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 21m · restarts 4 · CPU 0.0% · mem 83 MiB of 256 MiB (32%)
- **research** running · up 20m · restarts 4 · CPU 210.8% · mem 1418 MiB of 4608 MiB (31%)
- **trader** running (healthy) · up 13h 9m · restarts 0 · CPU 1.4% · mem 169 MiB of 256 MiB (66%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ ff88539 (code ca6dac8) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-17 00:47 UTC (0m ago) · HEAD last moved 10-17 00:42 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer ca6dac8 · dashboard 7d3ab9f · lab-api ca6dac8 · lab-sync ca6dac8 · research ca6dac8 · trader a21d698 · main's code ca6dac8

## Cron
- lab_ops: last 10-17 00:47 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 00:45 UTC (3m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-17 00:07 UTC (40m ago), exit 0, 3.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 00:47 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 6d6761a5b547 · Lab 6252cd375fca · **DIFFERENT**

## Research
- ON (default: default on) · queue 431 task(s), about 0.3 h · status 10-17 00:48 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T00:48:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"ca6dac8","commit":"ff88539","head_moved":"2026-10-17T00:42:08+00:00","last_fetch":"2026-10-17T00:47:24+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ca6dac8","dashboard":"7d3ab9f","lab-api":"ca6dac8","lab-sync":"ca6dac8","research":"ca6dac8","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.8,"restarts":4,"service":"analyzer","state":"running","uptime_s":1035},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":538212},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.5,"restarts":0,"service":"db","state":"running","uptime_s":452199},{"commit":null,"cpu_pct":41.96,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":489.7,"restarts":1,"service":"harvester","state":"running","uptime_s":1966},{"commit":null,"cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":4,"service":"lab-api","state":"running","uptime_s":1284},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":82.8,"restarts":4,"service":"lab-sync","state":"running","uptime_s":1309},{"commit":null,"cpu_pct":210.75,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1418.2,"restarts":4,"service":"research","state":"running","uptime_s":1235},{"commit":"a21d6984b525","cpu_pct":1.41,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":169.1,"restarts":0,"service":"trader","state":"running","uptime_s":47357}],"cron":{"lab_ops":{"at":"2026-10-17T00:47:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T00:45:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-17T00:07:05+00:00","exit":0,"seconds":3.9}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.3,"queue_tasks":431,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T00:48:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"6d6761a5b547","bundle_pending":null,"lab_bundle":"6252cd375fca","last_ok":"2026-10-17T00:47:19+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
