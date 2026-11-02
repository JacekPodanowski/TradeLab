# VPS · 2026-11-02 19:55 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 3h · restarts 2 · CPU 0.0% · mem 189 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 15d 3h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 3h · restarts 53 · CPU 35.6% · mem 169 MiB of 256 MiB (66%)
- **db** running (healthy) · up 15d 3h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 11m · restarts 22 · CPU 5.1% · mem 392 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 1d 3h · restarts 2 · CPU 0.8% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 1d 3h · restarts 2 · CPU 0.0% · mem 177 MiB of 512 MiB (35%)
- **research** running · up 1d 3h · restarts 2 · CPU 0.1% · mem 863 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 1d 3h · restarts 0 · CPU 12.2% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.5 of 95.8 GB used

## Checkout
- main @ 50428cd (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-02 19:54 UTC (0m ago) · HEAD last moved 11-02 19:40 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 19:54 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 19:55 UTC (0m ago), exit 0, 1.9 s
- trader_autodeploy: last 11-02 19:07 UTC (48m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 19:54 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 19:55 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (2×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T19:55:04+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"50428cd","head_moved":"2026-11-02T19:40:36+00:00","last_fetch":"2026-11-02T19:54:12+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":189.1,"restarts":2,"service":"analyzer","state":"running","uptime_s":98037},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":1308580},{"commit":null,"cpu_pct":35.6,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":169.1,"restarts":53,"service":"dashboard","state":"running","uptime_s":98056},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.1,"restarts":0,"service":"db","state":"running","uptime_s":1308580},{"commit":null,"cpu_pct":5.11,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":391.5,"restarts":22,"service":"harvester","state":"running","uptime_s":4291},{"commit":null,"cpu_pct":0.75,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":98089},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":176.8,"restarts":2,"service":"lab-sync","state":"running","uptime_s":98053},{"commit":null,"cpu_pct":0.11,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":862.8,"restarts":2,"service":"research","state":"running","uptime_s":98025},{"commit":"efc9857b8379","cpu_pct":12.24,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.1,"restarts":0,"service":"trader","state":"running","uptime_s":99246}],"cron":{"lab_ops":{"at":"2026-11-02T19:54:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T19:55:04+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-11-02T19:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.5},"errors":{"tradelab-harvester":{"count":2,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T19:55:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T19:54:11+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
