# VPS · 2026-11-03 15:21 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 22h · restarts 2 · CPU 0.0% · mem 205 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 15d 22h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 22h · restarts 53 · CPU 0.4% · mem 74 MiB of 256 MiB (29%)
- **db** running (healthy) · up 15d 22h · restarts 0 · CPU 0.0% · mem 35 MiB of 128 MiB (28%)
- **harvester** running · up 20h 37m · restarts 22 · CPU 8.2% · mem 390 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 1d 22h · restarts 2 · CPU 0.3% · mem 16 MiB of 192 MiB (8%)
- **lab-sync** running · up 1d 22h · restarts 2 · CPU 0.0% · mem 209 MiB of 512 MiB (41%)
- **research** running · up 1d 22h · restarts 2 · CPU 119.7% · mem 1194 MiB of 4096 MiB (29%)
- **trader** running (healthy) · up 1d 23h · restarts 0 · CPU 7.2% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 46.4 of 95.8 GB used

## Checkout
- main @ f76138e (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-03 15:20 UTC (0m ago) · HEAD last moved 11-03 15:11 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-03 15:20 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-03 15:20 UTC (0m ago), exit 0, 3.5 s
- trader_autodeploy: last 11-03 15:07 UTC (14m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-03 15:20 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 2d8957d01014 · Lab 2d8957d01014 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-03 15:20 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (1×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-03T15:21:04+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"f76138e","head_moved":"2026-11-03T15:11:29+00:00","last_fetch":"2026-11-03T15:20:58+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":205.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":167997},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":1378541},{"commit":null,"cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":73.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":168016},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.3,"restarts":0,"service":"db","state":"running","uptime_s":1378541},{"commit":null,"cpu_pct":8.22,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":390.5,"restarts":22,"service":"harvester","state":"running","uptime_s":74251},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.7,"restarts":2,"service":"lab-api","state":"running","uptime_s":168050},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":209.4,"restarts":2,"service":"lab-sync","state":"running","uptime_s":168014},{"commit":null,"cpu_pct":119.69,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1194.0,"restarts":2,"service":"research","state":"running","uptime_s":167985},{"commit":"efc9857b8379","cpu_pct":7.19,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.9,"restarts":0,"service":"trader","state":"running","uptime_s":169207}],"cron":{"lab_ops":{"at":"2026-11-03T15:20:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-03T15:20:06+00:00","exit":0,"seconds":3.5},"trader_autodeploy":{"at":"2026-11-03T15:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":46.4},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-03T15:20:31+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2d8957d01014","bundle_pending":null,"lab_bundle":"2d8957d01014","last_ok":"2026-11-03T15:20:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
