# VPS · 2026-11-02 19:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 2h · restarts 2 · CPU 0.0% · mem 187 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 15d 2h · restarts 0 · CPU 4.3% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 2h · restarts 53 · CPU 0.4% · mem 158 MiB of 256 MiB (62%)
- **db** running (healthy) · up 15d 2h · restarts 0 · CPU 0.4% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 16m · restarts 22 · CPU 5.3% · mem 422 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 1d 2h · restarts 2 · CPU 0.2% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 1d 2h · restarts 2 · CPU 0.0% · mem 164 MiB of 512 MiB (32%)
- **research** running · up 1d 2h · restarts 2 · CPU 0.2% · mem 873 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 1d 2h · restarts 0 · CPU 107.7% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.5 of 95.8 GB used

## Checkout
- main @ a3ad656 (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-02 18:59 UTC (0m ago) · HEAD last moved 11-02 18:54 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 18:59 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 19:00 UTC (0m ago), exit 0, 1.8 s
- trader_autodeploy: last 11-02 18:07 UTC (53m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 18:59 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 18:59 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (2×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T19:00:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"a3ad656","head_moved":"2026-11-02T18:54:00+00:00","last_fetch":"2026-11-02T18:59:18+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":186.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":94738},{"commit":null,"cpu_pct":4.26,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":1305281},{"commit":null,"cpu_pct":0.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":158.0,"restarts":53,"service":"dashboard","state":"running","uptime_s":94756},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":1305281},{"commit":null,"cpu_pct":5.27,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":421.8,"restarts":22,"service":"harvester","state":"running","uptime_s":991},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":63.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":94790},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":164.3,"restarts":2,"service":"lab-sync","state":"running","uptime_s":94754},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":872.7,"restarts":2,"service":"research","state":"running","uptime_s":94726},{"commit":"efc9857b8379","cpu_pct":107.7,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.0,"restarts":0,"service":"trader","state":"running","uptime_s":95947}],"cron":{"lab_ops":{"at":"2026-11-02T18:59:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T19:00:04+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-11-02T18:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.5},"errors":{"tradelab-harvester":{"count":2,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T18:59:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T18:59:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
