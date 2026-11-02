# VPS · 2026-11-02 13:19 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 20h 37m · restarts 2 · CPU 0.0% · mem 184 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 20h · restarts 0 · CPU 6.2% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 20h 38m · restarts 53 · CPU 0.3% · mem 72 MiB of 256 MiB (28%)
- **db** running (healthy) · up 14d 20h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 7h 2m · restarts 21 · CPU 4.3% · mem 385 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 20h 38m · restarts 2 · CPU 0.2% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 20h 38m · restarts 2 · CPU 0.0% · mem 154 MiB of 512 MiB (30%)
- **research** running · up 20h 37m · restarts 2 · CPU 0.0% · mem 882 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 20h 58m · restarts 0 · CPU 4.0% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.3 of 95.8 GB used

## Checkout
- main @ e137c0e (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-02 13:18 UTC (0m ago) · HEAD last moved 11-02 13:07 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 13:18 UTC (1m ago), exit 0, 2.0 s
- lab_watchdog: last 11-02 13:15 UTC (4m ago), exit 0, 2.2 s
- trader_autodeploy: last 11-02 13:07 UTC (12m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 13:18 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 13:18 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 06:16:07 UTC (1×): `2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T13:19:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"e137c0e","head_moved":"2026-11-02T13:07:51+00:00","last_fetch":"2026-11-02T13:18:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":183.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":74277},{"commit":null,"cpu_pct":6.23,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":1284820},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.5,"restarts":53,"service":"dashboard","state":"running","uptime_s":74296},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":1284820},{"commit":null,"cpu_pct":4.28,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":384.9,"restarts":21,"service":"harvester","state":"running","uptime_s":25375},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":74329},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":153.5,"restarts":2,"service":"lab-sync","state":"running","uptime_s":74293},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":881.5,"restarts":2,"service":"research","state":"running","uptime_s":74265},{"commit":"efc9857b8379","cpu_pct":3.97,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.9,"restarts":0,"service":"trader","state":"running","uptime_s":75486}],"cron":{"lab_ops":{"at":"2026-11-02T13:18:03+00:00","exit":0,"seconds":2.0},"lab_watchdog":{"at":"2026-11-02T13:15:03+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-11-02T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.3},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 06:16:07","line":"2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T13:18:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T13:18:23+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
