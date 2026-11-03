# VPS · 2026-11-03 00:52 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 8h · restarts 2 · CPU 0.0% · mem 206 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 15d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 8h · restarts 53 · CPU 1.3% · mem 155 MiB of 256 MiB (60%)
- **db** running (healthy) · up 15d 8h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 6h 8m · restarts 22 · CPU 6.1% · mem 474 MiB of 1152 MiB (41%)
- **lab-api** running (healthy) · up 1d 8h · restarts 2 · CPU 0.8% · mem 67 MiB of 192 MiB (35%)
- **lab-sync** running · up 1d 8h · restarts 2 · CPU 0.0% · mem 191 MiB of 512 MiB (37%)
- **research** running · up 1d 8h · restarts 2 · CPU 0.0% · mem 897 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 1d 8h · restarts 0 · CPU 49.2% · mem 210 MiB of 512 MiB (41%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 45.0 of 95.8 GB used

## Checkout
- main @ 1ffecdc (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-03 00:51 UTC (0m ago) · HEAD last moved 11-03 00:39 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-03 00:51 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-03 00:50 UTC (2m ago), exit 0, 1.9 s
- trader_autodeploy: last 11-03 00:07 UTC (45m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-03 00:51 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader d5e944d6f62b · Lab d5e944d6f62b · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-03 00:52 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (2×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-03T00:52:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"1ffecdc","head_moved":"2026-11-03T00:39:07+00:00","last_fetch":"2026-11-03T00:51:43+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":205.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":115858},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1326401},{"commit":null,"cpu_pct":1.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":154.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":115877},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.0,"restarts":0,"service":"db","state":"running","uptime_s":1326401},{"commit":null,"cpu_pct":6.12,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":474.5,"restarts":22,"service":"harvester","state":"running","uptime_s":22112},{"commit":null,"cpu_pct":0.77,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":67.3,"restarts":2,"service":"lab-api","state":"running","uptime_s":115910},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":190.6,"restarts":2,"service":"lab-sync","state":"running","uptime_s":115874},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":897.1,"restarts":2,"service":"research","state":"running","uptime_s":115846},{"commit":"efc9857b8379","cpu_pct":49.24,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.0,"restarts":0,"service":"trader","state":"running","uptime_s":117067}],"cron":{"lab_ops":{"at":"2026-11-03T00:51:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-03T00:50:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-11-03T00:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":45.0},"errors":{"tradelab-harvester":{"count":2,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-03T00:52:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d5e944d6f62b","bundle_pending":null,"lab_bundle":"d5e944d6f62b","last_ok":"2026-11-03T00:51:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
