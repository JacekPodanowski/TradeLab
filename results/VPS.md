# VPS · 2026-11-03 09:29 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 16h · restarts 2 · CPU 0.0% · mem 203 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 15d 17h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 16h · restarts 53 · CPU 0.5% · mem 73 MiB of 256 MiB (29%)
- **db** running (healthy) · up 15d 17h · restarts 0 · CPU 0.0% · mem 35 MiB of 128 MiB (27%)
- **harvester** running · up 14h 45m · restarts 22 · CPU 4.5% · mem 435 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 1d 16h · restarts 2 · CPU 12.0% · mem 18 MiB of 192 MiB (9%)
- **lab-sync** running · up 1d 16h · restarts 2 · CPU 0.1% · mem 202 MiB of 512 MiB (39%)
- **research** running · up 1d 16h · restarts 2 · CPU 0.1% · mem 958 MiB of 4096 MiB (23%)
- **trader** running (healthy) · up 1d 17h · restarts 0 · CPU 10.8% · mem 192 MiB of 512 MiB (38%)

## Disk
- data/: 6.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 46.3 of 95.8 GB used

## Checkout
- main @ 932da45 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-03 09:28 UTC (0m ago) · HEAD last moved 11-03 09:14 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-03 09:28 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-03 09:25 UTC (4m ago), exit 0, 1.4 s
- trader_autodeploy: last 11-03 09:07 UTC (21m ago), exit 0, 8.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-03 09:28 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 2d8957d01014 · Lab 2d8957d01014 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-03 09:28 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (1×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-03T09:29:05+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"932da45","head_moved":"2026-11-03T09:14:42+00:00","last_fetch":"2026-11-03T09:28:38+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":203.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":146878},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":1357422},{"commit":null,"cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":73.0,"restarts":53,"service":"dashboard","state":"running","uptime_s":146897},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":34.9,"restarts":0,"service":"db","state":"running","uptime_s":1357422},{"commit":null,"cpu_pct":4.47,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":434.8,"restarts":22,"service":"harvester","state":"running","uptime_s":53132},{"commit":null,"cpu_pct":12.02,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":17.6,"restarts":2,"service":"lab-api","state":"running","uptime_s":146931},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":202.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":146895},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":957.5,"restarts":2,"service":"research","state":"running","uptime_s":146867},{"commit":"efc9857b8379","cpu_pct":10.83,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.0,"restarts":0,"service":"trader","state":"running","uptime_s":148088}],"cron":{"lab_ops":{"at":"2026-11-03T09:28:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-03T09:25:04+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-11-03T09:07:10+00:00","exit":0,"seconds":8.0}},"disk":{"data_gb":6.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":46.3},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-03T09:28:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2d8957d01014","bundle_pending":null,"lab_bundle":"2d8957d01014","last_ok":"2026-11-03T09:28:35+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
