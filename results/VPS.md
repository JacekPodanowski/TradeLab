# VPS · 2026-11-03 08:56 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 16h · restarts 2 · CPU 0.0% · mem 203 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 15d 16h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 16h · restarts 53 · CPU 1.2% · mem 75 MiB of 256 MiB (29%)
- **db** running (healthy) · up 15d 16h · restarts 0 · CPU 0.0% · mem 35 MiB of 128 MiB (27%)
- **harvester** running · up 14h 12m · restarts 22 · CPU 11.1% · mem 465 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 1d 16h · restarts 2 · CPU 0.4% · mem 16 MiB of 192 MiB (8%)
- **lab-sync** running · up 1d 16h · restarts 2 · CPU 0.0% · mem 208 MiB of 512 MiB (41%)
- **research** running · up 1d 16h · restarts 2 · CPU 0.0% · mem 958 MiB of 4096 MiB (23%)
- **trader** running (healthy) · up 1d 16h · restarts 0 · CPU 86.0% · mem 192 MiB of 512 MiB (38%)

## Disk
- data/: 6.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 46.3 of 95.8 GB used

## Checkout
- main @ efd84d1 (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-03 08:55 UTC (0m ago) · HEAD last moved 11-03 08:42 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-03 08:55 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-03 08:55 UTC (1m ago), exit 0, 1.5 s
- trader_autodeploy: last 11-03 08:07 UTC (49m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-03 08:55 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 2d8957d01014 · Lab 2d8957d01014 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-03 08:55 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (1×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-03T08:56:04+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"efd84d1","head_moved":"2026-11-03T08:42:29+00:00","last_fetch":"2026-11-03T08:55:12+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":203.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":144898},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":1355441},{"commit":null,"cpu_pct":1.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":144916},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":34.9,"restarts":0,"service":"db","state":"running","uptime_s":1355441},{"commit":null,"cpu_pct":11.11,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":465.2,"restarts":22,"service":"harvester","state":"running","uptime_s":51151},{"commit":null,"cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.7,"restarts":2,"service":"lab-api","state":"running","uptime_s":144950},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":207.9,"restarts":2,"service":"lab-sync","state":"running","uptime_s":144914},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":958.0,"restarts":2,"service":"research","state":"running","uptime_s":144886},{"commit":"efc9857b8379","cpu_pct":85.98,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.1,"restarts":0,"service":"trader","state":"running","uptime_s":146107}],"cron":{"lab_ops":{"at":"2026-11-03T08:55:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-03T08:55:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-11-03T08:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":46.3},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-03T08:55:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2d8957d01014","bundle_pending":null,"lab_bundle":"2d8957d01014","last_ok":"2026-11-03T08:55:10+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
