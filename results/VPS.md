# VPS · 2026-11-03 04:43 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 12h · restarts 2 · CPU 0.0% · mem 204 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 15d 12h · restarts 0 · CPU 4.2% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 12h · restarts 53 · CPU 0.6% · mem 108 MiB of 256 MiB (42%)
- **db** running (healthy) · up 15d 12h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 9h 59m · restarts 22 · CPU 3.8% · mem 488 MiB of 1152 MiB (42%)
- **lab-api** running (healthy) · up 1d 12h · restarts 2 · CPU 0.3% · mem 19 MiB of 192 MiB (10%)
- **lab-sync** running · up 1d 12h · restarts 2 · CPU 0.1% · mem 194 MiB of 512 MiB (38%)
- **research** running · up 1d 12h · restarts 2 · CPU 119.9% · mem 1588 MiB of 4096 MiB (39%)
- **trader** running (healthy) · up 1d 12h · restarts 0 · CPU 7.6% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.58 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 46.1 of 95.8 GB used

## Checkout
- main @ c853433 (code 5dc714a) · behind main 0 (as of the last fetch) · 11 changed tracked file(s)
- last fetch 11-03 04:42 UTC (0m ago) · HEAD last moved 11-03 04:33 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-03 04:42 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-03 04:40 UTC (3m ago), exit 0, 1.2 s
- trader_autodeploy: last 11-03 04:07 UTC (36m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-03 04:42 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 597cd5551333 · Lab 597cd5551333 · the same

## Research
- ON (default: default on) · queue 9 task(s), about 0.0 h · status 11-03 04:42 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (2×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-03T04:43:03+00:00","checkout":{"behind":0,"branch":"main","changed":11,"code_commit":"5dc714a","commit":"c853433","head_moved":"2026-11-03T04:33:35+00:00","last_fetch":"2026-11-03T04:42:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":204.5,"restarts":2,"service":"analyzer","state":"running","uptime_s":129716},{"commit":null,"cpu_pct":4.17,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1340259},{"commit":null,"cpu_pct":0.57,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":108.2,"restarts":53,"service":"dashboard","state":"running","uptime_s":129735},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.2,"restarts":0,"service":"db","state":"running","uptime_s":1340259},{"commit":null,"cpu_pct":3.76,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":487.6,"restarts":22,"service":"harvester","state":"running","uptime_s":35970},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.7,"restarts":2,"service":"lab-api","state":"running","uptime_s":129768},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":193.8,"restarts":2,"service":"lab-sync","state":"running","uptime_s":129732},{"commit":null,"cpu_pct":119.92,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1588.2,"restarts":2,"service":"research","state":"running","uptime_s":129704},{"commit":"efc9857b8379","cpu_pct":7.61,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.1,"restarts":0,"service":"trader","state":"running","uptime_s":130925}],"cron":{"lab_ops":{"at":"2026-11-03T04:42:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-03T04:40:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-11-03T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.58,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":46.1},"errors":{"tradelab-harvester":{"count":2,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":9,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-03T04:42:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"597cd5551333","bundle_pending":null,"lab_bundle":"597cd5551333","last_ok":"2026-11-03T04:42:15+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
