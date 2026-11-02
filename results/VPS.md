# VPS · 2026-11-02 12:02 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 19h 20m · restarts 2 · CPU 0.0% · mem 185 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 19h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 19h 21m · restarts 53 · CPU 0.2% · mem 70 MiB of 256 MiB (27%)
- **db** running (healthy) · up 14d 19h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 5h 45m · restarts 21 · CPU 6.2% · mem 394 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 19h 21m · restarts 2 · CPU 0.3% · mem 63 MiB of 192 MiB (33%)
- **lab-sync** running · up 19h 21m · restarts 2 · CPU 5.3% · mem 153 MiB of 512 MiB (30%)
- **research** running · up 19h 20m · restarts 2 · CPU 106.3% · mem 1108 MiB of 4096 MiB (27%)
- **trader** running (healthy) · up 19h 41m · restarts 0 · CPU 11.8% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.2 of 95.8 GB used

## Checkout
- main @ 9d331fc (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-02 12:02 UTC (-1m ago) · HEAD last moved 11-02 11:49 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 12:01 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 12:00 UTC (2m ago), exit 0, 1.3 s
- trader_autodeploy: last 11-02 11:07 UTC (54m ago), exit 0, 9.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 12:02 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 12:01 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 06:16:07 UTC (1×): `2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T12:02:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"9d331fc","head_moved":"2026-11-02T11:49:24+00:00","last_fetch":"2026-11-02T12:02:06+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":184.9,"restarts":2,"service":"analyzer","state":"running","uptime_s":69658},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1280201},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.5,"restarts":53,"service":"dashboard","state":"running","uptime_s":69676},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.9,"restarts":0,"service":"db","state":"running","uptime_s":1280201},{"commit":null,"cpu_pct":6.21,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":393.8,"restarts":21,"service":"harvester","state":"running","uptime_s":20756},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":63.0,"restarts":2,"service":"lab-api","state":"running","uptime_s":69710},{"commit":null,"cpu_pct":5.3,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":153.3,"restarts":2,"service":"lab-sync","state":"running","uptime_s":69674},{"commit":null,"cpu_pct":106.26,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1108.0,"restarts":2,"service":"research","state":"running","uptime_s":69646},{"commit":"efc9857b8379","cpu_pct":11.85,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.8,"restarts":0,"service":"trader","state":"running","uptime_s":70867}],"cron":{"lab_ops":{"at":"2026-11-02T12:01:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T12:00:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-11-02T11:07:10+00:00","exit":0,"seconds":9.1}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.2},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 06:16:07","line":"2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T12:01:32+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T12:02:01+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
