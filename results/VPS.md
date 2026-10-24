# VPS · 2026-10-24 17:33 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 12m · restarts 9 · CPU 0.0% · mem 73 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 6d 1h · restarts 0 · CPU 4.5% · mem 9 MiB of 64 MiB (14%)
- **dashboard** running (healthy) · up 3h 14m · restarts 31 · CPU 0.4% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 6d 1h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 39m · restarts 52 · CPU 3.0% · mem 540 MiB of 1152 MiB (47%)
- **lab-api** running (healthy) · up 3h 14m · restarts 9 · CPU 0.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 15m · restarts 9 · CPU 0.1% · mem 120 MiB of 256 MiB (47%)
- **research** running · up 3h 14m · restarts 9 · CPU 103.3% · mem 646 MiB of 6144 MiB (11%)
- **trader** running (healthy) · up 2d 7h · restarts 0 · CPU 1.3% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.2 of 95.8 GB used

## Checkout
- main @ b24872b (code c94e2b4) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-24 17:32 UTC (0m ago) · HEAD last moved 10-24 17:27 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer c94e2b4 · dashboard c94e2b4 · lab-api c94e2b4 · lab-sync c94e2b4 · research c94e2b4 · trader efc9857 · main's code c94e2b4

## Cron
- lab_ops: last 10-24 17:32 UTC (0m ago), exit 0, 1.9 s
- lab_watchdog: last 10-24 17:30 UTC (3m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-24 17:07 UTC (26m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 17:32 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 17:32 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T17:33:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"c94e2b4","commit":"b24872b","head_moved":"2026-10-24T17:27:10+00:00","last_fetch":"2026-10-24T17:32:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c94e2b4","dashboard":"c94e2b4","lab-api":"c94e2b4","lab-sync":"c94e2b4","research":"c94e2b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":73.2,"restarts":9,"service":"analyzer","state":"running","uptime_s":11533},{"commit":null,"cpu_pct":4.49,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":8.9,"restarts":0,"service":"autoheal","state":"running","uptime_s":522458},{"commit":null,"cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":31,"service":"dashboard","state":"running","uptime_s":11670},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.8,"restarts":0,"service":"db","state":"running","uptime_s":522458},{"commit":null,"cpu_pct":2.96,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":540.0,"restarts":52,"service":"harvester","state":"running","uptime_s":2386},{"commit":null,"cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":9,"service":"lab-api","state":"running","uptime_s":11662},{"commit":null,"cpu_pct":0.14,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":120.1,"restarts":9,"service":"lab-sync","state":"running","uptime_s":11703},{"commit":null,"cpu_pct":103.27,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":646.3,"restarts":9,"service":"research","state":"running","uptime_s":11664},{"commit":"efc9857b8379","cpu_pct":1.27,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.2,"restarts":0,"service":"trader","state":"running","uptime_s":198674}],"cron":{"lab_ops":{"at":"2026-10-24T17:32:04+00:00","exit":0,"seconds":1.9},"lab_watchdog":{"at":"2026-10-24T17:30:02+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-24T17:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T17:32:20+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T17:32:22+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
