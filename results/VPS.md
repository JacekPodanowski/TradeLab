# VPS · 2026-11-02 13:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 20h 48m · restarts 2 · CPU 0.0% · mem 184 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 21h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 20h 49m · restarts 53 · CPU 0.4% · mem 72 MiB of 256 MiB (28%)
- **db** running (healthy) · up 14d 21h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 7h 13m · restarts 21 · CPU 27.1% · mem 389 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 20h 49m · restarts 2 · CPU 0.3% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 20h 49m · restarts 2 · CPU 0.0% · mem 158 MiB of 512 MiB (31%)
- **research** running · up 20h 48m · restarts 2 · CPU 0.0% · mem 883 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 21h 9m · restarts 0 · CPU 134.9% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.3 of 95.8 GB used

## Checkout
- main @ b38f2f9 (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-02 13:30 UTC (-1m ago) · HEAD last moved 11-02 13:23 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 13:29 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 13:30 UTC (0m ago), exit 0, 2.0 s
- trader_autodeploy: last 11-02 13:07 UTC (23m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 13:30 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 13:30 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 06:16:07 UTC (1×): `2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T13:30:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"b38f2f9","head_moved":"2026-11-02T13:23:44+00:00","last_fetch":"2026-11-02T13:30:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":183.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":74937},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":1285480},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.5,"restarts":53,"service":"dashboard","state":"running","uptime_s":74956},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":1285480},{"commit":null,"cpu_pct":27.11,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":389.3,"restarts":21,"service":"harvester","state":"running","uptime_s":26035},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":74989},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":157.8,"restarts":2,"service":"lab-sync","state":"running","uptime_s":74953},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":882.8,"restarts":2,"service":"research","state":"running","uptime_s":74925},{"commit":"efc9857b8379","cpu_pct":134.92,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.0,"restarts":0,"service":"trader","state":"running","uptime_s":76146}],"cron":{"lab_ops":{"at":"2026-11-02T13:29:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T13:30:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-11-02T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.3},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 06:16:07","line":"2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T13:30:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T13:30:02+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
