# VPS · 2026-11-02 20:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 3h · restarts 2 · CPU 0.0% · mem 189 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 15d 3h · restarts 0 · CPU 0.0% · mem 2 MiB of 64 MiB (3%)
- **dashboard** running (healthy) · up 1d 3h · restarts 53 · CPU 0.4% · mem 159 MiB of 256 MiB (62%)
- **db** running (healthy) · up 15d 3h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 33m · restarts 22 · CPU 16.3% · mem 383 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 1d 3h · restarts 2 · CPU 0.2% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 1d 3h · restarts 2 · CPU 0.0% · mem 152 MiB of 512 MiB (30%)
- **research** running · up 1d 3h · restarts 2 · CPU 0.1% · mem 861 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 1d 3h · restarts 0 · CPU 25.1% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.5 of 95.8 GB used

## Checkout
- main @ 1b89124 (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-02 20:16 UTC (0m ago) · HEAD last moved 11-02 20:11 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 20:16 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 11-02 20:15 UTC (2m ago), exit 0, 5.3 s
- trader_autodeploy: last 11-02 20:07 UTC (10m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 20:16 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 20:16 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (2×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T20:17:12+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"1b89124","head_moved":"2026-11-02T20:11:26+00:00","last_fetch":"2026-11-02T20:16:48+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":188.9,"restarts":2,"service":"analyzer","state":"running","uptime_s":99365},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":2.0,"restarts":0,"service":"autoheal","state":"running","uptime_s":1309909},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":159.3,"restarts":53,"service":"dashboard","state":"running","uptime_s":99384},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.1,"restarts":0,"service":"db","state":"running","uptime_s":1309909},{"commit":null,"cpu_pct":16.34,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":382.9,"restarts":22,"service":"harvester","state":"running","uptime_s":5619},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":99417},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":152.3,"restarts":2,"service":"lab-sync","state":"running","uptime_s":99381},{"commit":null,"cpu_pct":0.07,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":861.3,"restarts":2,"service":"research","state":"running","uptime_s":99353},{"commit":"efc9857b8379","cpu_pct":25.15,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.0,"restarts":0,"service":"trader","state":"running","uptime_s":100574}],"cron":{"lab_ops":{"at":"2026-11-02T20:16:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-11-02T20:15:06+00:00","exit":0,"seconds":5.3},"trader_autodeploy":{"at":"2026-11-02T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.5},"errors":{"tradelab-harvester":{"count":2,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T20:16:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T20:16:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
