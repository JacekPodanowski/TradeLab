# VPS · 2026-11-02 20:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 4h · restarts 2 · CPU 0.0% · mem 188 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 15d 4h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 4h · restarts 53 · CPU 0.6% · mem 159 MiB of 256 MiB (62%)
- **db** running (healthy) · up 15d 4h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 2h 6m · restarts 22 · CPU 6.0% · mem 418 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 1d 4h · restarts 2 · CPU 0.7% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 1d 4h · restarts 2 · CPU 0.0% · mem 170 MiB of 512 MiB (33%)
- **research** running · up 1d 4h · restarts 2 · CPU 142.2% · mem 1085 MiB of 4096 MiB (26%)
- **trader** running (healthy) · up 1d 4h · restarts 0 · CPU 36.4% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.6 of 95.8 GB used

## Checkout
- main @ 5fc3868 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-02 20:49 UTC (0m ago) · HEAD last moved 11-02 20:43 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 20:49 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 11-02 20:50 UTC (-1m ago), exit 0, 2.5 s
- trader_autodeploy: last 11-02 20:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 20:49 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 20:48 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (2×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T20:50:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"5fc3868","head_moved":"2026-11-02T20:43:23+00:00","last_fetch":"2026-11-02T20:49:41+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":187.9,"restarts":2,"service":"analyzer","state":"running","uptime_s":101336},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":1311880},{"commit":null,"cpu_pct":0.59,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":159.3,"restarts":53,"service":"dashboard","state":"running","uptime_s":101355},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.1,"restarts":0,"service":"db","state":"running","uptime_s":1311880},{"commit":null,"cpu_pct":6.05,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":417.6,"restarts":22,"service":"harvester","state":"running","uptime_s":7590},{"commit":null,"cpu_pct":0.68,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":101388},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":169.9,"restarts":2,"service":"lab-sync","state":"running","uptime_s":101352},{"commit":null,"cpu_pct":142.18,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1085.4,"restarts":2,"service":"research","state":"running","uptime_s":101324},{"commit":"efc9857b8379","cpu_pct":36.4,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.3,"restarts":0,"service":"trader","state":"running","uptime_s":102545}],"cron":{"lab_ops":{"at":"2026-11-02T20:49:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-11-02T20:50:04+00:00","exit":0,"seconds":2.5},"trader_autodeploy":{"at":"2026-11-02T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.6},"errors":{"tradelab-harvester":{"count":2,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T20:48:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T20:49:39+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
