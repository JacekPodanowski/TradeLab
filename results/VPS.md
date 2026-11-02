# VPS · 2026-11-02 23:13 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 6h · restarts 2 · CPU 0.0% · mem 206 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 15d 6h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 6h · restarts 53 · CPU 0.6% · mem 156 MiB of 256 MiB (61%)
- **db** running (healthy) · up 15d 6h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 4h 29m · restarts 22 · CPU 4.4% · mem 436 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 1d 6h · restarts 2 · CPU 0.2% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 1d 6h · restarts 2 · CPU 0.0% · mem 183 MiB of 512 MiB (36%)
- **research** running · up 1d 6h · restarts 2 · CPU 105.3% · mem 1078 MiB of 4096 MiB (26%)
- **trader** running (healthy) · up 1d 6h · restarts 0 · CPU 1.6% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.6 of 95.8 GB used

## Checkout
- main @ e2c0301 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-02 23:13 UTC (0m ago) · HEAD last moved 11-02 23:05 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 23:12 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 23:10 UTC (2m ago), exit 0, 2.3 s
- trader_autodeploy: last 11-02 23:07 UTC (5m ago), exit 0, 5.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 23:13 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 23:12 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (2×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T23:13:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"e2c0301","head_moved":"2026-11-02T23:05:39+00:00","last_fetch":"2026-11-02T23:13:03+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":206.4,"restarts":2,"service":"analyzer","state":"running","uptime_s":109917},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1320460},{"commit":null,"cpu_pct":0.63,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":156.3,"restarts":53,"service":"dashboard","state":"running","uptime_s":109936},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.1,"restarts":0,"service":"db","state":"running","uptime_s":1320460},{"commit":null,"cpu_pct":4.39,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":436.5,"restarts":22,"service":"harvester","state":"running","uptime_s":16170},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.3,"restarts":2,"service":"lab-api","state":"running","uptime_s":109969},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":183.4,"restarts":2,"service":"lab-sync","state":"running","uptime_s":109933},{"commit":null,"cpu_pct":105.3,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1078.3,"restarts":2,"service":"research","state":"running","uptime_s":109905},{"commit":"efc9857b8379","cpu_pct":1.56,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.4,"restarts":0,"service":"trader","state":"running","uptime_s":111126}],"cron":{"lab_ops":{"at":"2026-11-02T23:12:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T23:10:04+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-11-02T23:07:06+00:00","exit":0,"seconds":5.5}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.6},"errors":{"tradelab-harvester":{"count":2,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T23:12:31+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T23:13:00+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
