# VPS · 2026-11-03 17:22 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 0h · restarts 2 · CPU 0.0% · mem 209 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 16d 0h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 0h · restarts 53 · CPU 0.3% · mem 75 MiB of 256 MiB (29%)
- **db** running (healthy) · up 16d 0h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 22h 38m · restarts 22 · CPU 2.5% · mem 416 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 2d 0h · restarts 2 · CPU 47.9% · mem 16 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 0h · restarts 2 · CPU 0.0% · mem 218 MiB of 512 MiB (42%)
- **research** running · up 2d 0h · restarts 2 · CPU 0.0% · mem 983 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 2d 1h · restarts 0 · CPU 6.8% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 46.4 of 95.8 GB used

## Checkout
- main @ 95f4fce (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-03 17:21 UTC (0m ago) · HEAD last moved 11-03 17:16 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-03 17:21 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-03 17:20 UTC (2m ago), exit 0, 3.0 s
- trader_autodeploy: last 11-03 17:07 UTC (14m ago), exit 0, 5.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-03 17:21 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 2d8957d01014 · Lab 2d8957d01014 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-03 17:21 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (1×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-03T17:22:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"95f4fce","head_moved":"2026-11-03T17:16:59+00:00","last_fetch":"2026-11-03T17:21:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":209.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":175257},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1385800},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":175276},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.8,"restarts":0,"service":"db","state":"running","uptime_s":1385800},{"commit":null,"cpu_pct":2.49,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":416.4,"restarts":22,"service":"harvester","state":"running","uptime_s":81511},{"commit":null,"cpu_pct":47.91,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.7,"restarts":2,"service":"lab-api","state":"running","uptime_s":175309},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":217.5,"restarts":2,"service":"lab-sync","state":"running","uptime_s":175273},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":983.1,"restarts":2,"service":"research","state":"running","uptime_s":175245},{"commit":"efc9857b8379","cpu_pct":6.78,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.5,"restarts":0,"service":"trader","state":"running","uptime_s":176466}],"cron":{"lab_ops":{"at":"2026-11-03T17:21:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-03T17:20:04+00:00","exit":0,"seconds":3.0},"trader_autodeploy":{"at":"2026-11-03T17:07:07+00:00","exit":0,"seconds":5.8}},"disk":{"data_gb":6.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":46.4},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-03T17:21:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2d8957d01014","bundle_pending":null,"lab_bundle":"2d8957d01014","last_ok":"2026-11-03T17:21:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
