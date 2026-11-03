# VPS · 2026-11-03 01:03 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 8h · restarts 2 · CPU 0.0% · mem 206 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 15d 8h · restarts 0 · CPU 3.8% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 8h · restarts 53 · CPU 0.8% · mem 155 MiB of 256 MiB (60%)
- **db** running (healthy) · up 15d 8h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 6h 19m · restarts 22 · CPU 6.1% · mem 468 MiB of 1152 MiB (41%)
- **lab-api** running (healthy) · up 1d 8h · restarts 2 · CPU 0.5% · mem 67 MiB of 192 MiB (35%)
- **lab-sync** running · up 1d 8h · restarts 2 · CPU 0.0% · mem 191 MiB of 512 MiB (37%)
- **research** running · up 1d 8h · restarts 2 · CPU 0.0% · mem 897 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 1d 8h · restarts 0 · CPU 4.7% · mem 197 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 45.0 of 95.8 GB used

## Checkout
- main @ ac57874 (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-03 01:02 UTC (0m ago) · HEAD last moved 11-03 00:54 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-03 01:02 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-03 01:00 UTC (3m ago), exit 0, 1.8 s
- trader_autodeploy: last 11-03 00:07 UTC (56m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-03 01:02 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader d5e944d6f62b · Lab d5e944d6f62b · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-03 01:03 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (2×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-03T01:03:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"ac57874","head_moved":"2026-11-03T00:54:52+00:00","last_fetch":"2026-11-03T01:02:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":205.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":116517},{"commit":null,"cpu_pct":3.78,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1327061},{"commit":null,"cpu_pct":0.81,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":154.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":116536},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.0,"restarts":0,"service":"db","state":"running","uptime_s":1327061},{"commit":null,"cpu_pct":6.08,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":467.5,"restarts":22,"service":"harvester","state":"running","uptime_s":22771},{"commit":null,"cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":67.3,"restarts":2,"service":"lab-api","state":"running","uptime_s":116569},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":190.8,"restarts":2,"service":"lab-sync","state":"running","uptime_s":116533},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":897.0,"restarts":2,"service":"research","state":"running","uptime_s":116505},{"commit":"efc9857b8379","cpu_pct":4.74,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.2,"restarts":0,"service":"trader","state":"running","uptime_s":117726}],"cron":{"lab_ops":{"at":"2026-11-03T01:02:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-03T01:00:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-11-03T00:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":45.0},"errors":{"tradelab-harvester":{"count":2,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-03T01:03:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d5e944d6f62b","bundle_pending":null,"lab_bundle":"d5e944d6f62b","last_ok":"2026-11-03T01:02:15+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
