# VPS · 2026-11-03 05:27 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 12h · restarts 2 · CPU 0.0% · mem 202 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 15d 13h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 12h · restarts 53 · CPU 0.3% · mem 75 MiB of 256 MiB (29%)
- **db** running (healthy) · up 15d 13h · restarts 0 · CPU 0.0% · mem 32 MiB of 128 MiB (25%)
- **harvester** running · up 10h 43m · restarts 22 · CPU 2.5% · mem 449 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 1d 12h · restarts 2 · CPU 0.3% · mem 20 MiB of 192 MiB (10%)
- **lab-sync** running · up 1d 12h · restarts 2 · CPU 0.0% · mem 195 MiB of 512 MiB (38%)
- **research** running · up 1d 12h · restarts 2 · CPU 92.3% · mem 918 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 1d 13h · restarts 0 · CPU 2.7% · mem 186 MiB of 512 MiB (36%)

## Disk
- data/: 6.59 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 46.2 of 95.8 GB used

## Checkout
- main @ 516f143 (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-03 05:26 UTC (0m ago) · HEAD last moved 11-03 05:19 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-03 05:26 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-03 05:25 UTC (2m ago), exit 0, 1.4 s
- trader_autodeploy: last 11-03 05:07 UTC (20m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-03 05:26 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 1fea7bd2bafd · Lab 1fea7bd2bafd · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-03 05:24 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (2×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-03T05:27:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"516f143","head_moved":"2026-11-03T05:19:48+00:00","last_fetch":"2026-11-03T05:26:14+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":202.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":132357},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1342900},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.7,"restarts":53,"service":"dashboard","state":"running","uptime_s":132375},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.9,"restarts":0,"service":"db","state":"running","uptime_s":1342900},{"commit":null,"cpu_pct":2.55,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":449.3,"restarts":22,"service":"harvester","state":"running","uptime_s":38610},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.8,"restarts":2,"service":"lab-api","state":"running","uptime_s":132409},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":195.0,"restarts":2,"service":"lab-sync","state":"running","uptime_s":132373},{"commit":null,"cpu_pct":92.28,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":918.0,"restarts":2,"service":"research","state":"running","uptime_s":132345},{"commit":"efc9857b8379","cpu_pct":2.72,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":186.2,"restarts":0,"service":"trader","state":"running","uptime_s":133566}],"cron":{"lab_ops":{"at":"2026-11-03T05:26:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-03T05:25:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-11-03T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.59,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":46.2},"errors":{"tradelab-harvester":{"count":2,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-03T05:24:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"1fea7bd2bafd","bundle_pending":null,"lab_bundle":"1fea7bd2bafd","last_ok":"2026-11-03T05:26:12+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
