# VPS · 2026-10-16 00:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7m · restarts 8 · CPU 0.0% · mem 47 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 5h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 14m · restarts 1 · CPU 129.4% · mem 544 MiB of 1024 MiB (53%)
- **lab-api** running (healthy) · up 9m · restarts 8 · CPU 0.4% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 9m · restarts 8 · CPU 0.0% · mem 82 MiB of 256 MiB (32%)
- **research** running · up 8m · restarts 8 · CPU 119.3% · mem 1156 MiB of 5632 MiB (21%)
- **trader** running (healthy) · up 13h 20m · restarts 0 · CPU 0.9% · mem 58 MiB of 256 MiB (23%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ 87c1571 (code c6893e2) · behind main 0 (as of the last fetch) · 13 changed tracked file(s)
- last fetch 10-16 00:38 UTC (0m ago) · HEAD last moved 10-16 00:29 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer c6893e2 · dashboard 7d3ab9f · lab-api c6893e2 · lab-sync c6893e2 · research c6893e2 · trader a21d698 · main's code c6893e2

## Cron
- lab_ops: last 10-16 00:38 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-16 00:35 UTC (3m ago), exit 0, 2.3 s
- trader_autodeploy: last 10-16 00:07 UTC (31m ago), exit 0, 5.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 00:38 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 84958348881c · Lab 84958348881c · the same

## Research
- ON (default: default on) · queue 143 task(s), about 0.1 h · status 10-16 00:39 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T00:39:02+00:00","checkout":{"behind":0,"branch":"main","changed":13,"code_commit":"c6893e2","commit":"87c1571","head_moved":"2026-10-16T00:29:15+00:00","last_fetch":"2026-10-16T00:38:40+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c6893e2","dashboard":"7d3ab9f","lab-api":"c6893e2","lab-sync":"c6893e2","research":"c6893e2","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.4,"restarts":8,"service":"analyzer","state":"running","uptime_s":442},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":451272},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.1,"restarts":0,"service":"db","state":"running","uptime_s":365259},{"commit":null,"cpu_pct":129.41,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":543.7,"restarts":1,"service":"harvester","state":"running","uptime_s":4486},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.8,"restarts":8,"service":"lab-api","state":"running","uptime_s":569},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":81.8,"restarts":8,"service":"lab-sync","state":"running","uptime_s":597},{"commit":null,"cpu_pct":119.33,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1156.1,"restarts":8,"service":"research","state":"running","uptime_s":517},{"commit":"a21d6984b525","cpu_pct":0.93,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":58.3,"restarts":0,"service":"trader","state":"running","uptime_s":48053}],"cron":{"lab_ops":{"at":"2026-10-16T00:38:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-16T00:35:04+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-10-16T00:07:07+00:00","exit":0,"seconds":5.1}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":143,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T00:39:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"84958348881c","bundle_pending":null,"lab_bundle":"84958348881c","last_ok":"2026-10-16T00:38:38+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
