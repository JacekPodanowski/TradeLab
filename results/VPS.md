# VPS · 2026-10-31 22:18 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 11m · restarts 16 · CPU 105.3% · mem 368 MiB of 3008 MiB (12%)
- **autoheal** running (healthy) · up 13d 5h · restarts 0 · CPU 10.8% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 12m · restarts 51 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 13d 5h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (29%)
- **harvester** running · up 51m · restarts 10 · CPU 19.5% · mem 395 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 13m · restarts 16 · CPU 0.2% · mem 66 MiB of 192 MiB (34%)
- **lab-sync** running · up 13m · restarts 16 · CPU 0.0% · mem 114 MiB of 384 MiB (30%)
- **research** running · up 12m · restarts 16 · CPU 98.4% · mem 619 MiB of 4096 MiB (15%)
- **trader** running (healthy) · up 5d 8h · restarts 0 · CPU 14.9% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.0 of 95.8 GB used

## Checkout
- main @ 1d41df9 (code 00e5eba) · behind main 0 (as of the last fetch) · 29 changed tracked file(s)
- last fetch 10-31 22:17 UTC (0m ago) · HEAD last moved 10-31 22:04 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 10-31 22:17 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-31 22:15 UTC (3m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-31 22:07 UTC (11m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 22:17 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 39b887a26866 · Lab 39b887a26866 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 22:14 UTC (3m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T22:18:06+00:00","checkout":{"behind":0,"branch":"main","changed":29,"code_commit":"00e5eba","commit":"1d41df9","head_moved":"2026-10-31T22:04:49+00:00","last_fetch":"2026-10-31T22:17:38+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":105.27,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":368.0,"restarts":16,"service":"analyzer","state":"running","uptime_s":713},{"commit":null,"cpu_pct":10.82,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1144363},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.8,"restarts":51,"service":"dashboard","state":"running","uptime_s":757},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.7,"restarts":0,"service":"db","state":"running","uptime_s":1144363},{"commit":null,"cpu_pct":19.46,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":395.2,"restarts":10,"service":"harvester","state":"running","uptime_s":3078},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.6,"restarts":16,"service":"lab-api","state":"running","uptime_s":797},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":113.6,"restarts":16,"service":"lab-sync","state":"running","uptime_s":808},{"commit":null,"cpu_pct":98.4,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":618.9,"restarts":16,"service":"research","state":"running","uptime_s":779},{"commit":"efc9857b8379","cpu_pct":14.91,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":194.9,"restarts":0,"service":"trader","state":"running","uptime_s":463829}],"cron":{"lab_ops":{"at":"2026-10-31T22:17:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-31T22:15:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-31T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T22:14:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"39b887a26866","bundle_pending":null,"lab_bundle":"39b887a26866","last_ok":"2026-10-31T22:17:34+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
