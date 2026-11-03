# VPS · 2026-11-03 04:32 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 11h · restarts 2 · CPU 0.0% · mem 204 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 15d 12h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 11h · restarts 53 · CPU 0.3% · mem 108 MiB of 256 MiB (42%)
- **db** running (healthy) · up 15d 12h · restarts 0 · CPU 6.4% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 9h 48m · restarts 22 · CPU 4.7% · mem 449 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 1d 11h · restarts 2 · CPU 0.3% · mem 19 MiB of 192 MiB (10%)
- **lab-sync** running · up 1d 11h · restarts 2 · CPU 0.0% · mem 192 MiB of 512 MiB (38%)
- **research** running · up 1d 11h · restarts 2 · CPU 0.0% · mem 986 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 1d 12h · restarts 0 · CPU 6.1% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.58 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 46.1 of 95.8 GB used

## Checkout
- main @ f404ce5 (code 5dc714a) · behind main 0 (as of the last fetch) · 13 changed tracked file(s)
- last fetch 11-03 04:31 UTC (0m ago) · HEAD last moved 11-03 04:17 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-03 04:31 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 11-03 04:30 UTC (2m ago), exit 0, 2.5 s
- trader_autodeploy: last 11-03 04:07 UTC (25m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-03 04:31 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader ca623a954171 · Lab ca623a954171 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-03 04:32 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (2×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-03T04:32:05+00:00","checkout":{"behind":0,"branch":"main","changed":13,"code_commit":"5dc714a","commit":"f404ce5","head_moved":"2026-11-03T04:17:43+00:00","last_fetch":"2026-11-03T04:31:30+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":204.5,"restarts":2,"service":"analyzer","state":"running","uptime_s":129059},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1339602},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":108.2,"restarts":53,"service":"dashboard","state":"running","uptime_s":129078},{"commit":null,"cpu_pct":6.37,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.2,"restarts":0,"service":"db","state":"running","uptime_s":1339602},{"commit":null,"cpu_pct":4.72,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":448.9,"restarts":22,"service":"harvester","state":"running","uptime_s":35313},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.7,"restarts":2,"service":"lab-api","state":"running","uptime_s":129111},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":192.3,"restarts":2,"service":"lab-sync","state":"running","uptime_s":129075},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":986.4,"restarts":2,"service":"research","state":"running","uptime_s":129047},{"commit":"efc9857b8379","cpu_pct":6.1,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.1,"restarts":0,"service":"trader","state":"running","uptime_s":130268}],"cron":{"lab_ops":{"at":"2026-11-03T04:31:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-11-03T04:30:04+00:00","exit":0,"seconds":2.5},"trader_autodeploy":{"at":"2026-11-03T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.58,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":46.1},"errors":{"tradelab-harvester":{"count":2,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-03T04:32:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ca623a954171","bundle_pending":null,"lab_bundle":"ca623a954171","last_ok":"2026-11-03T04:31:28+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
