# VPS · 2026-10-27 19:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 50m · restarts 8 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 2h · restarts 0 · CPU 24.0% · mem 4 MiB of 64 MiB (7%)
- **dashboard** running (healthy) · up 4h 54m · restarts 43 · CPU 2.7% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9d 2h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 10m · restarts 13 · CPU 5.4% · mem 388 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 4h 54m · restarts 8 · CPU 0.4% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 4h 54m · restarts 8 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 4h 53m · restarts 8 · CPU 0.3% · mem 677 MiB of 4096 MiB (17%)
- **trader** running (healthy) · up 1d 5h · restarts 0 · CPU 5.7% · mem 208 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.0 of 95.8 GB used

## Checkout
- main @ 55cf98e (code 647d902) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-27 19:16 UTC (0m ago) · HEAD last moved 10-27 19:07 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 647d902 · dashboard 647d902 · lab-api 647d902 · lab-sync 647d902 · research 647d902 · trader efc9857 · main's code 647d902

## Cron
- lab_ops: last 10-27 19:16 UTC (0m ago), exit 0, 3.7 s
- lab_watchdog: last 10-27 19:15 UTC (1m ago), exit 0, 3.7 s
- trader_autodeploy: last 10-27 19:07 UTC (10m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 19:16 UTC (0m ago)) · broker connected · 17 position(s), 0 order(s)
- bundle: Trader 4eeec225bd52 · Lab 4eeec225bd52 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 19:16 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T19:17:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"647d902","commit":"55cf98e","head_moved":"2026-10-27T19:07:59+00:00","last_fetch":"2026-10-27T19:16:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"647d902","dashboard":"647d902","lab-api":"647d902","lab-sync":"647d902","research":"647d902","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.1,"restarts":8,"service":"analyzer","state":"running","uptime_s":17444},{"commit":null,"cpu_pct":24.04,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":4.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":787898},{"commit":null,"cpu_pct":2.68,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.7,"restarts":43,"service":"dashboard","state":"running","uptime_s":17681},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.7,"restarts":0,"service":"db","state":"running","uptime_s":787898},{"commit":null,"cpu_pct":5.44,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":387.9,"restarts":13,"service":"harvester","state":"running","uptime_s":649},{"commit":null,"cpu_pct":0.42,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.0,"restarts":8,"service":"lab-api","state":"running","uptime_s":17676},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.0,"restarts":8,"service":"lab-sync","state":"running","uptime_s":17681},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":677.1,"restarts":8,"service":"research","state":"running","uptime_s":17597},{"commit":"efc9857b8379","cpu_pct":5.65,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":208.0,"restarts":0,"service":"trader","state":"running","uptime_s":107364}],"cron":{"lab_ops":{"at":"2026-10-27T19:16:05+00:00","exit":0,"seconds":3.7},"lab_watchdog":{"at":"2026-10-27T19:15:05+00:00","exit":0,"seconds":3.7},"trader_autodeploy":{"at":"2026-10-27T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T19:16:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4eeec225bd52","bundle_pending":null,"lab_bundle":"4eeec225bd52","last_ok":"2026-10-27T19:16:29+00:00","mode":"<hidden>","online":true,"orders":0,"positions":17,"role":"primary"}}
```
