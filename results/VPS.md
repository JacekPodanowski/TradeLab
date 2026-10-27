# VPS · 2026-10-27 20:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 12m · restarts 8 · CPU 0.0% · mem 80 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 4h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 6h 16m · restarts 43 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9d 4h · restarts 0 · CPU 0.0% · mem 50 MiB of 128 MiB (39%)
- **harvester** running · up 10m · restarts 15 · CPU 3.2% · mem 386 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 6h 16m · restarts 8 · CPU 1.3% · mem 66 MiB of 192 MiB (34%)
- **lab-sync** running · up 6h 16m · restarts 8 · CPU 0.0% · mem 128 MiB of 256 MiB (50%)
- **research** running · up 6h 15m · restarts 8 · CPU 0.0% · mem 697 MiB of 4096 MiB (17%)
- **trader** running (healthy) · up 1d 7h · restarts 0 · CPU 1.2% · mem 210 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.0 of 95.8 GB used

## Checkout
- main @ 0d43b23 (code 647d902) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-27 20:38 UTC (0m ago) · HEAD last moved 10-27 20:27 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 647d902 · dashboard 647d902 · lab-api 647d902 · lab-sync 647d902 · research 647d902 · trader efc9857 · main's code 647d902

## Cron
- lab_ops: last 10-27 20:38 UTC (0m ago), exit 0, 1.5 s
- lab_watchdog: last 10-27 20:35 UTC (3m ago), exit 0, 3.5 s
- trader_autodeploy: last 10-27 20:07 UTC (31m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 20:38 UTC (0m ago)) · broker connected · 17 position(s), 0 order(s)
- bundle: Trader 4eeec225bd52 · Lab 4eeec225bd52 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 20:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T20:39:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"647d902","commit":"0d43b23","head_moved":"2026-10-27T20:27:19+00:00","last_fetch":"2026-10-27T20:38:57+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"647d902","dashboard":"647d902","lab-api":"647d902","lab-sync":"647d902","research":"647d902","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":80.5,"restarts":8,"service":"analyzer","state":"running","uptime_s":22363},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":792818},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.7,"restarts":43,"service":"dashboard","state":"running","uptime_s":22601},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":50.3,"restarts":0,"service":"db","state":"running","uptime_s":792818},{"commit":null,"cpu_pct":3.2,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":386.0,"restarts":15,"service":"harvester","state":"running","uptime_s":637},{"commit":null,"cpu_pct":1.26,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":66.1,"restarts":8,"service":"lab-api","state":"running","uptime_s":22595},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":127.6,"restarts":8,"service":"lab-sync","state":"running","uptime_s":22601},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":697.3,"restarts":8,"service":"research","state":"running","uptime_s":22516},{"commit":"efc9857b8379","cpu_pct":1.23,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.1,"restarts":0,"service":"trader","state":"running","uptime_s":112284}],"cron":{"lab_ops":{"at":"2026-10-27T20:38:03+00:00","exit":0,"seconds":1.5},"lab_watchdog":{"at":"2026-10-27T20:35:05+00:00","exit":0,"seconds":3.5},"trader_autodeploy":{"at":"2026-10-27T20:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T20:38:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4eeec225bd52","bundle_pending":null,"lab_bundle":"4eeec225bd52","last_ok":"2026-10-27T20:38:52+00:00","mode":"<hidden>","online":true,"orders":0,"positions":17,"role":"primary"}}
```
