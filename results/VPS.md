# VPS · 2026-10-31 03:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 5h · restarts 15 · CPU 0.0% · mem 205 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 12d 11h · restarts 0 · CPU 5.4% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 5h · restarts 50 · CPU 1.0% · mem 22 MiB of 256 MiB (9%)
- **db** running (healthy) · up 12d 11h · restarts 0 · CPU 16.5% · mem 36 MiB of 128 MiB (29%)
- **harvester** running · up 54m · restarts 27 · CPU 10.5% · mem 414 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 2d 5h · restarts 15 · CPU 0.3% · mem 18 MiB of 192 MiB (9%)
- **lab-sync** running · up 2d 5h · restarts 15 · CPU 0.1% · mem 215 MiB of 384 MiB (56%)
- **research** running · up 2d 5h · restarts 15 · CPU 0.0% · mem 889 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 4d 14h · restarts 0 · CPU 40.0% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.4 of 95.8 GB used

## Checkout
- main @ 9391fd4 (code 8e000b2) · behind main 0 (as of the last fetch) · 13 changed tracked file(s)
- last fetch 10-31 03:49 UTC (0m ago) · HEAD last moved 10-31 03:35 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 03:49 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 03:50 UTC (-1m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-31 03:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 03:49 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 03:49 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T03:50:01+00:00","checkout":{"behind":0,"branch":"main","changed":13,"code_commit":"8e000b2","commit":"9391fd4","head_moved":"2026-10-31T03:35:38+00:00","last_fetch":"2026-10-31T03:49:15+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":205.3,"restarts":15,"service":"analyzer","state":"running","uptime_s":192710},{"commit":null,"cpu_pct":5.44,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1077878},{"commit":null,"cpu_pct":1.03,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":22.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":192886},{"commit":null,"cpu_pct":16.53,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.5,"restarts":0,"service":"db","state":"running","uptime_s":1077877},{"commit":null,"cpu_pct":10.54,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":414.1,"restarts":27,"service":"harvester","state":"running","uptime_s":3273},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.1,"restarts":15,"service":"lab-api","state":"running","uptime_s":192925},{"commit":null,"cpu_pct":0.15,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":214.7,"restarts":15,"service":"lab-sync","state":"running","uptime_s":192939},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":888.8,"restarts":15,"service":"research","state":"running","uptime_s":192885},{"commit":"efc9857b8379","cpu_pct":40.02,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.6,"restarts":0,"service":"trader","state":"running","uptime_s":397343}],"cron":{"lab_ops":{"at":"2026-10-31T03:49:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T03:50:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-31T03:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T03:49:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-31T03:49:13+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
