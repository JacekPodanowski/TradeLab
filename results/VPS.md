# VPS · 2026-10-28 17:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 17m · restarts 14 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 10d 1h · restarts 0 · CPU 125.7% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 7h 18m · restarts 49 · CPU 2.0% · mem 102 MiB of 256 MiB (40%)
- **db** running (healthy) · up 10d 1h · restarts 0 · CPU 0.0% · mem 27 MiB of 128 MiB (21%)
- **harvester** running · up 29m · restarts 5 · CPU 19.5% · mem 413 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 7h 18m · restarts 14 · CPU 1.9% · mem 18 MiB of 192 MiB (10%)
- **lab-sync** running · up 7h 19m · restarts 14 · CPU 0.0% · mem 145 MiB of 256 MiB (57%)
- **research** running · up 7h 18m · restarts 14 · CPU 17.6% · mem 1218 MiB of 4096 MiB (30%)
- **trader** running (healthy) · up 2d 4h · restarts 0 · CPU 6.5% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 36.5 of 95.8 GB used

## Checkout
- main @ 2fa5a76 (code 28893fa) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-28 17:38 UTC (0m ago) · HEAD last moved 10-28 17:25 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 17:38 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 17:35 UTC (4m ago), exit 0, 2.8 s
- trader_autodeploy: last 10-28 17:07 UTC (31m ago), exit 0, 4.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 17:38 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 17:39 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T17:39:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"28893fa","commit":"2fa5a76","head_moved":"2026-10-28T17:25:08+00:00","last_fetch":"2026-10-28T17:38:45+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":73.6,"restarts":14,"service":"analyzer","state":"running","uptime_s":26273},{"commit":null,"cpu_pct":125.68,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":868421},{"commit":null,"cpu_pct":1.98,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":101.9,"restarts":49,"service":"dashboard","state":"running","uptime_s":26322},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":27.2,"restarts":0,"service":"db","state":"running","uptime_s":868421},{"commit":null,"cpu_pct":19.5,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":413.4,"restarts":5,"service":"harvester","state":"running","uptime_s":1789},{"commit":null,"cpu_pct":1.86,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.4,"restarts":14,"service":"lab-api","state":"running","uptime_s":26306},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":145.1,"restarts":14,"service":"lab-sync","state":"running","uptime_s":26354},{"commit":null,"cpu_pct":17.6,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1217.5,"restarts":14,"service":"research","state":"running","uptime_s":26321},{"commit":"efc9857b8379","cpu_pct":6.46,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":194.5,"restarts":0,"service":"trader","state":"running","uptime_s":187887}],"cron":{"lab_ops":{"at":"2026-10-28T17:38:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T17:35:03+00:00","exit":0,"seconds":2.8},"trader_autodeploy":{"at":"2026-10-28T17:07:06+00:00","exit":0,"seconds":4.3}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":36.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T17:39:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-28T17:38:44+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
