# VPS · 2026-11-03 03:37 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 10h · restarts 2 · CPU 0.0% · mem 204 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 15d 11h · restarts 0 · CPU 9.1% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 10h · restarts 53 · CPU 0.4% · mem 150 MiB of 256 MiB (59%)
- **db** running (healthy) · up 15d 11h · restarts 0 · CPU 0.4% · mem 40 MiB of 128 MiB (31%)
- **harvester** running · up 8h 53m · restarts 22 · CPU 171.3% · mem 548 MiB of 1152 MiB (48%)
- **lab-api** running (healthy) · up 1d 10h · restarts 2 · CPU 0.4% · mem 58 MiB of 192 MiB (30%)
- **lab-sync** running · up 1d 10h · restarts 2 · CPU 0.0% · mem 202 MiB of 512 MiB (40%)
- **research** running · up 1d 10h · restarts 2 · CPU 0.0% · mem 978 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 1d 11h · restarts 0 · CPU 4.6% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.58 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 46.1 of 95.8 GB used

## Checkout
- main @ edc108c (code 5dc714a) · behind main 0 (as of the last fetch) · 14 changed tracked file(s)
- last fetch 11-03 03:36 UTC (0m ago) · HEAD last moved 11-03 03:30 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-03 03:36 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 11-03 03:35 UTC (1m ago), exit 0, 2.5 s
- trader_autodeploy: last 11-03 03:07 UTC (30m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-03 03:36 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader a695331e6bec · Lab a695331e6bec · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-03 03:36 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (2×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-03T03:37:03+00:00","checkout":{"behind":0,"branch":"main","changed":14,"code_commit":"5dc714a","commit":"edc108c","head_moved":"2026-11-03T03:30:48+00:00","last_fetch":"2026-11-03T03:36:24+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":203.9,"restarts":2,"service":"analyzer","state":"running","uptime_s":125756},{"commit":null,"cpu_pct":9.13,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":1336299},{"commit":null,"cpu_pct":0.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":150.2,"restarts":53,"service":"dashboard","state":"running","uptime_s":125775},{"commit":null,"cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.2,"restarts":0,"service":"db","state":"running","uptime_s":1336299},{"commit":null,"cpu_pct":171.34,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":548.4,"restarts":22,"service":"harvester","state":"running","uptime_s":32010},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":58.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":125808},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":202.5,"restarts":2,"service":"lab-sync","state":"running","uptime_s":125772},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":977.8,"restarts":2,"service":"research","state":"running","uptime_s":125744},{"commit":"efc9857b8379","cpu_pct":4.64,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.1,"restarts":0,"service":"trader","state":"running","uptime_s":126965}],"cron":{"lab_ops":{"at":"2026-11-03T03:36:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-11-03T03:35:04+00:00","exit":0,"seconds":2.5},"trader_autodeploy":{"at":"2026-11-03T03:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.58,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":46.1},"errors":{"tradelab-harvester":{"count":2,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-03T03:36:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a695331e6bec","bundle_pending":null,"lab_bundle":"a695331e6bec","last_ok":"2026-11-03T03:36:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
