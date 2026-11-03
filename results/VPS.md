# VPS · 2026-11-03 02:53 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 10h · restarts 2 · CPU 0.0% · mem 206 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 15d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 10h · restarts 53 · CPU 0.3% · mem 155 MiB of 256 MiB (60%)
- **db** running (healthy) · up 15d 10h · restarts 0 · CPU 5.2% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 8h 9m · restarts 22 · CPU 2.5% · mem 455 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 1d 10h · restarts 2 · CPU 0.4% · mem 61 MiB of 192 MiB (32%)
- **lab-sync** running · up 1d 10h · restarts 2 · CPU 0.0% · mem 186 MiB of 512 MiB (36%)
- **research** running · up 1d 10h · restarts 2 · CPU 0.0% · mem 896 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 1d 10h · restarts 0 · CPU 3.0% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 45.1 of 95.8 GB used

## Checkout
- main @ a29c37b (code 5dc714a) · behind main 0 (as of the last fetch) · 8 changed tracked file(s)
- last fetch 11-03 02:52 UTC (0m ago) · HEAD last moved 11-03 02:43 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-03 02:52 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 11-03 02:50 UTC (3m ago), exit 0, 2.8 s
- trader_autodeploy: last 11-03 02:07 UTC (46m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-03 02:52 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b0cfaf8e27fe · Lab b0cfaf8e27fe · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-03 02:52 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (2×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-03T02:53:03+00:00","checkout":{"behind":0,"branch":"main","changed":8,"code_commit":"5dc714a","commit":"a29c37b","head_moved":"2026-11-03T02:43:15+00:00","last_fetch":"2026-11-03T02:52:43+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":205.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":123116},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1333659},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":154.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":123135},{"commit":null,"cpu_pct":5.24,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":1333659},{"commit":null,"cpu_pct":2.5,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":454.8,"restarts":22,"service":"harvester","state":"running","uptime_s":29370},{"commit":null,"cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.0,"restarts":2,"service":"lab-api","state":"running","uptime_s":123168},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":186.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":123132},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":895.7,"restarts":2,"service":"research","state":"running","uptime_s":123104},{"commit":"efc9857b8379","cpu_pct":2.97,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.3,"restarts":0,"service":"trader","state":"running","uptime_s":124325}],"cron":{"lab_ops":{"at":"2026-11-03T02:52:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-11-03T02:50:03+00:00","exit":0,"seconds":2.8},"trader_autodeploy":{"at":"2026-11-03T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":45.1},"errors":{"tradelab-harvester":{"count":2,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-03T02:52:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b0cfaf8e27fe","bundle_pending":null,"lab_bundle":"b0cfaf8e27fe","last_ok":"2026-11-03T02:52:41+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
