# VPS · 2026-11-03 13:09 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 20h · restarts 2 · CPU 0.0% · mem 206 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 15d 20h · restarts 0 · CPU 76.5% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 20h · restarts 53 · CPU 0.7% · mem 72 MiB of 256 MiB (28%)
- **db** running (healthy) · up 15d 20h · restarts 0 · CPU 0.0% · mem 35 MiB of 128 MiB (28%)
- **harvester** running · up 18h 25m · restarts 22 · CPU 20.9% · mem 397 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 1d 20h · restarts 2 · CPU 2.7% · mem 22 MiB of 192 MiB (12%)
- **lab-sync** running · up 1d 20h · restarts 2 · CPU 0.0% · mem 214 MiB of 512 MiB (42%)
- **research** running · up 1d 20h · restarts 2 · CPU 147.5% · mem 979 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 1d 20h · restarts 0 · CPU 10.1% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 46.3 of 95.8 GB used

## Checkout
- main @ ea62040 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-03 13:08 UTC (0m ago) · HEAD last moved 11-03 13:04 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-03 13:08 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 11-03 13:05 UTC (4m ago), exit 0, 1.9 s
- trader_autodeploy: last 11-03 13:07 UTC (2m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-03 13:08 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 2d8957d01014 · Lab 2d8957d01014 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-03 13:07 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (1×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-03T13:09:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"ea62040","head_moved":"2026-11-03T13:04:16+00:00","last_fetch":"2026-11-03T13:08:39+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":206.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":160078},{"commit":null,"cpu_pct":76.48,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":1370621},{"commit":null,"cpu_pct":0.67,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.0,"restarts":53,"service":"dashboard","state":"running","uptime_s":160097},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.3,"restarts":0,"service":"db","state":"running","uptime_s":1370621},{"commit":null,"cpu_pct":20.86,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":397.0,"restarts":22,"service":"harvester","state":"running","uptime_s":66331},{"commit":null,"cpu_pct":2.68,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":22.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":160130},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":214.3,"restarts":2,"service":"lab-sync","state":"running","uptime_s":160094},{"commit":null,"cpu_pct":147.47,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":979.3,"restarts":2,"service":"research","state":"running","uptime_s":160066},{"commit":"efc9857b8379","cpu_pct":10.12,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.9,"restarts":0,"service":"trader","state":"running","uptime_s":161287}],"cron":{"lab_ops":{"at":"2026-11-03T13:08:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-11-03T13:05:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-11-03T13:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":46.3},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-03T13:07:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2d8957d01014","bundle_pending":null,"lab_bundle":"2d8957d01014","last_ok":"2026-11-03T13:08:35+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
