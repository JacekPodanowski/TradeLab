# VPS · 2026-11-02 14:58 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 22h 16m · restarts 2 · CPU 0.0% · mem 183 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 22h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 22h 17m · restarts 53 · CPU 0.2% · mem 72 MiB of 256 MiB (28%)
- **db** running (healthy) · up 14d 22h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 8h 41m · restarts 21 · CPU 5.9% · mem 425 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 22h 17m · restarts 2 · CPU 0.5% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 22h 17m · restarts 2 · CPU 0.0% · mem 162 MiB of 512 MiB (32%)
- **research** running · up 22h 16m · restarts 2 · CPU 105.0% · mem 874 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 22h 37m · restarts 0 · CPU 3.5% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.4 of 95.8 GB used

## Checkout
- main @ cede54f (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-02 14:57 UTC (0m ago) · HEAD last moved 11-02 14:42 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 14:57 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 14:55 UTC (3m ago), exit 0, 1.2 s
- trader_autodeploy: last 11-02 14:07 UTC (51m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 14:57 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 14:56 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 06:16:07 UTC (1×): `2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T14:58:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"cede54f","head_moved":"2026-11-02T14:42:47+00:00","last_fetch":"2026-11-02T14:57:42+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":182.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":80216},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1290760},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.5,"restarts":53,"service":"dashboard","state":"running","uptime_s":80235},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":1290760},{"commit":null,"cpu_pct":5.93,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":424.6,"restarts":21,"service":"harvester","state":"running","uptime_s":31315},{"commit":null,"cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":80269},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":162.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":80232},{"commit":null,"cpu_pct":105.04,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":874.2,"restarts":2,"service":"research","state":"running","uptime_s":80204},{"commit":"efc9857b8379","cpu_pct":3.54,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.8,"restarts":0,"service":"trader","state":"running","uptime_s":81425}],"cron":{"lab_ops":{"at":"2026-11-02T14:57:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T14:55:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-11-02T14:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.4},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 06:16:07","line":"2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T14:56:17+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T14:57:40+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
