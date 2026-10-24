# VPS · 2026-10-24 17:55 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 34m · restarts 9 · CPU 0.0% · mem 73 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 6d 1h · restarts 0 · CPU 3.6% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3h 36m · restarts 31 · CPU 1.5% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 6d 1h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 20m · restarts 53 · CPU 0.0% · mem 13 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 3h 36m · restarts 9 · CPU 37.4% · mem 71 MiB of 256 MiB (28%)
- **lab-sync** running · up 3h 37m · restarts 9 · CPU 0.0% · mem 117 MiB of 256 MiB (46%)
- **research** running · up 3h 36m · restarts 9 · CPU 10.7% · mem 290 MiB of 6144 MiB (5%)
- **trader** running (healthy) · up 2d 7h · restarts 0 · CPU 3.4% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.2 of 95.8 GB used

## Checkout
- main @ d7ad76f (code c94e2b4) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-24 17:54 UTC (0m ago) · HEAD last moved 10-24 17:42 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer c94e2b4 · dashboard c94e2b4 · lab-api c94e2b4 · lab-sync c94e2b4 · research c94e2b4 · trader efc9857 · main's code c94e2b4

## Cron
- lab_ops: last 10-24 17:54 UTC (0m ago), exit 0, 3.1 s
- lab_watchdog: last 10-24 17:55 UTC (-1m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-24 17:07 UTC (48m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 17:54 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 17:54 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T17:55:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"c94e2b4","commit":"d7ad76f","head_moved":"2026-10-24T17:42:59+00:00","last_fetch":"2026-10-24T17:54:34+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c94e2b4","dashboard":"c94e2b4","lab-api":"c94e2b4","lab-sync":"c94e2b4","research":"c94e2b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":73.2,"restarts":9,"service":"analyzer","state":"running","uptime_s":12853},{"commit":null,"cpu_pct":3.56,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":523778},{"commit":null,"cpu_pct":1.54,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":31,"service":"dashboard","state":"running","uptime_s":12990},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.8,"restarts":0,"service":"db","state":"running","uptime_s":523778},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":13.1,"restarts":53,"service":"harvester","state":"running","uptime_s":1243},{"commit":null,"cpu_pct":37.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.3,"restarts":9,"service":"lab-api","state":"running","uptime_s":12982},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":116.8,"restarts":9,"service":"lab-sync","state":"running","uptime_s":13023},{"commit":null,"cpu_pct":10.65,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":290.4,"restarts":9,"service":"research","state":"running","uptime_s":12984},{"commit":"efc9857b8379","cpu_pct":3.43,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.2,"restarts":0,"service":"trader","state":"running","uptime_s":199994}],"cron":{"lab_ops":{"at":"2026-10-24T17:54:04+00:00","exit":0,"seconds":3.1},"lab_watchdog":{"at":"2026-10-24T17:55:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-24T17:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T17:54:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T17:54:32+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
