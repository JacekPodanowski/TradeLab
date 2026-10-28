# VPS · 2026-10-28 14:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 32m · restarts 14 · CPU 0.0% · mem 36 MiB of 3008 MiB (1%)
- **autoheal** running (healthy) · up 9d 22h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4h 33m · restarts 49 · CPU 0.6% · mem 103 MiB of 256 MiB (40%)
- **db** running (healthy) · up 9d 22h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 4h 13m · restarts 3 · CPU 2.8% · mem 611 MiB of 1152 MiB (53%)
- **lab-api** running (healthy) · up 4h 33m · restarts 14 · CPU 0.6% · mem 17 MiB of 192 MiB (9%)
- **lab-sync** running · up 4h 34m · restarts 14 · CPU 0.0% · mem 153 MiB of 256 MiB (60%)
- **research** running · up 4h 33m · restarts 14 · CPU 102.9% · mem 3213 MiB of 4096 MiB (78%)
- **trader** running (healthy) · up 2d 1h · restarts 0 · CPU 6.6% · mem 190 MiB of 512 MiB (37%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.9 of 95.8 GB used

## Checkout
- main @ 1f8deb5 (code 28893fa) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-28 14:53 UTC (0m ago) · HEAD last moved 10-28 14:48 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 14:53 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 14:50 UTC (4m ago), exit 0, 1.8 s
- trader_autodeploy: last 10-28 14:07 UTC (47m ago), exit 0, 0.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 14:53 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 37d3f96866b7 · Lab 37d3f96866b7 · the same

## Research
- ON (default: default on) · queue 1 task(s), about 0.0 h · status 10-28 14:54 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T14:54:04+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"28893fa","commit":"1f8deb5","head_moved":"2026-10-28T14:48:11+00:00","last_fetch":"2026-10-28T14:53:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":36.3,"restarts":14,"service":"analyzer","state":"running","uptime_s":16374},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":858521},{"commit":null,"cpu_pct":0.58,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":103.0,"restarts":49,"service":"dashboard","state":"running","uptime_s":16423},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.2,"restarts":0,"service":"db","state":"running","uptime_s":858521},{"commit":null,"cpu_pct":2.81,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":610.8,"restarts":3,"service":"harvester","state":"running","uptime_s":15215},{"commit":null,"cpu_pct":0.59,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":16.8,"restarts":14,"service":"lab-api","state":"running","uptime_s":16406},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":152.8,"restarts":14,"service":"lab-sync","state":"running","uptime_s":16454},{"commit":null,"cpu_pct":102.94,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":3213.3,"restarts":14,"service":"research","state":"running","uptime_s":16422},{"commit":"efc9857b8379","cpu_pct":6.57,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":190.4,"restarts":0,"service":"trader","state":"running","uptime_s":177987}],"cron":{"lab_ops":{"at":"2026-10-28T14:53:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T14:50:04+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-10-28T14:07:01+00:00","exit":0,"seconds":0.1}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.9},"errors":{},"research":{"cores_in_use":1,"next_change":null,"queue_eta_h":0.0,"queue_tasks":1,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T14:54:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"37d3f96866b7","bundle_pending":null,"lab_bundle":"37d3f96866b7","last_ok":"2026-10-28T14:53:24+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
