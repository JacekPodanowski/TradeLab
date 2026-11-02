# VPS · 2026-11-02 23:35 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 6h · restarts 2 · CPU 0.0% · mem 204 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 15d 7h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 6h · restarts 53 · CPU 2.6% · mem 158 MiB of 256 MiB (62%)
- **db** running (healthy) · up 15d 7h · restarts 0 · CPU 9.8% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 4h 51m · restarts 22 · CPU 7.2% · mem 397 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 1d 6h · restarts 2 · CPU 1.5% · mem 67 MiB of 192 MiB (35%)
- **lab-sync** running · up 1d 6h · restarts 2 · CPU 0.0% · mem 186 MiB of 512 MiB (36%)
- **research** running · up 1d 6h · restarts 2 · CPU 114.5% · mem 900 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 1d 7h · restarts 0 · CPU 111.4% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.6 of 95.8 GB used

## Checkout
- main @ 37e54a8 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-02 23:34 UTC (0m ago) · HEAD last moved 11-02 23:21 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 23:34 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 11-02 23:35 UTC (0m ago), exit 0, 1.2 s
- trader_autodeploy: last 11-02 23:07 UTC (27m ago), exit 0, 5.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 23:34 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 23:33 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (2×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T23:35:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"37e54a8","head_moved":"2026-11-02T23:21:41+00:00","last_fetch":"2026-11-02T23:34:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":204.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":111236},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1321779},{"commit":null,"cpu_pct":2.64,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":157.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":111255},{"commit":null,"cpu_pct":9.79,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.2,"restarts":0,"service":"db","state":"running","uptime_s":1321779},{"commit":null,"cpu_pct":7.15,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":397.2,"restarts":22,"service":"harvester","state":"running","uptime_s":17490},{"commit":null,"cpu_pct":1.54,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":67.1,"restarts":2,"service":"lab-api","state":"running","uptime_s":111288},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":186.1,"restarts":2,"service":"lab-sync","state":"running","uptime_s":111252},{"commit":null,"cpu_pct":114.46,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":899.7,"restarts":2,"service":"research","state":"running","uptime_s":111224},{"commit":"efc9857b8379","cpu_pct":111.39,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.1,"restarts":0,"service":"trader","state":"running","uptime_s":112445}],"cron":{"lab_ops":{"at":"2026-11-02T23:34:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-11-02T23:35:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-11-02T23:07:06+00:00","exit":0,"seconds":5.5}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.6},"errors":{"tradelab-harvester":{"count":2,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T23:33:12+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T23:34:15+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
