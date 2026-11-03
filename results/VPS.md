# VPS · 2026-11-03 12:25 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 19h · restarts 2 · CPU 0.0% · mem 207 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 15d 19h · restarts 0 · CPU 8.1% · mem 9 MiB of 64 MiB (14%)
- **dashboard** running (healthy) · up 1d 19h · restarts 53 · CPU 15.7% · mem 72 MiB of 256 MiB (28%)
- **db** running (healthy) · up 15d 19h · restarts 0 · CPU 0.0% · mem 35 MiB of 128 MiB (28%)
- **harvester** running · up 17h 41m · restarts 22 · CPU 100.0% · mem 413 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 1d 19h · restarts 2 · CPU 2.0% · mem 22 MiB of 192 MiB (12%)
- **lab-sync** running · up 1d 19h · restarts 2 · CPU 0.0% · mem 212 MiB of 512 MiB (41%)
- **research** running · up 1d 19h · restarts 2 · CPU 0.0% · mem 979 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 1d 20h · restarts 0 · CPU 152.9% · mem 192 MiB of 512 MiB (38%)

## Disk
- data/: 6.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 46.3 of 95.8 GB used

## Checkout
- main @ ec7f4c8 (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-03 12:24 UTC (0m ago) · HEAD last moved 11-03 12:18 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-03 12:24 UTC (1m ago), exit 0, 0.5 s
- lab_watchdog: last 11-03 12:25 UTC (0m ago), exit 0, 3.0 s
- trader_autodeploy: last 11-03 12:07 UTC (18m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-03 12:24 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 2d8957d01014 · Lab 2d8957d01014 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-03 12:24 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (1×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-03T12:25:05+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"ec7f4c8","head_moved":"2026-11-03T12:18:34+00:00","last_fetch":"2026-11-03T12:24:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":207.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":157439},{"commit":null,"cpu_pct":8.13,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":9.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1367982},{"commit":null,"cpu_pct":15.69,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":157458},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.3,"restarts":0,"service":"db","state":"running","uptime_s":1367982},{"commit":null,"cpu_pct":99.96,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":413.0,"restarts":22,"service":"harvester","state":"running","uptime_s":63693},{"commit":null,"cpu_pct":1.97,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":22.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":157491},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":211.8,"restarts":2,"service":"lab-sync","state":"running","uptime_s":157455},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":978.6,"restarts":2,"service":"research","state":"running","uptime_s":157427},{"commit":"efc9857b8379","cpu_pct":152.93,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.5,"restarts":0,"service":"trader","state":"running","uptime_s":158648}],"cron":{"lab_ops":{"at":"2026-11-03T12:24:02+00:00","exit":0,"seconds":0.5},"lab_watchdog":{"at":"2026-11-03T12:25:05+00:00","exit":0,"seconds":3.0},"trader_autodeploy":{"at":"2026-11-03T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":46.3},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-03T12:24:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2d8957d01014","bundle_pending":null,"lab_bundle":"2d8957d01014","last_ok":"2026-11-03T12:24:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
