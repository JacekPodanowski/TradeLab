# VPS · 2026-10-24 16:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 46m · restarts 9 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 23h · restarts 0 · CPU 3.1% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 48m · restarts 31 · CPU 0.4% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 5d 23h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 35m · restarts 50 · CPU 2.5% · mem 377 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 1h 48m · restarts 9 · CPU 0.3% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 1h 49m · restarts 9 · CPU 0.0% · mem 114 MiB of 256 MiB (45%)
- **research** running · up 1h 48m · restarts 9 · CPU 0.0% · mem 257 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 2d 5h · restarts 0 · CPU 1.4% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.2 of 95.8 GB used

## Checkout
- main @ d5f77df (code c94e2b4) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-24 16:06 UTC (0m ago) · HEAD last moved 10-24 15:52 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer c94e2b4 · dashboard c94e2b4 · lab-api c94e2b4 · lab-sync c94e2b4 · research c94e2b4 · trader efc9857 · main's code c94e2b4

## Cron
- lab_ops: last 10-24 16:06 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 16:05 UTC (1m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-24 16:07 UTC (0m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 16:06 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 16:06 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T16:07:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"c94e2b4","commit":"d5f77df","head_moved":"2026-10-24T15:52:15+00:00","last_fetch":"2026-10-24T16:06:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c94e2b4","dashboard":"c94e2b4","lab-api":"c94e2b4","lab-sync":"c94e2b4","research":"c94e2b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":73.5,"restarts":9,"service":"analyzer","state":"running","uptime_s":6374},{"commit":null,"cpu_pct":3.11,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":517299},{"commit":null,"cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":31,"service":"dashboard","state":"running","uptime_s":6511},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.2,"restarts":0,"service":"db","state":"running","uptime_s":517299},{"commit":null,"cpu_pct":2.49,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":377.4,"restarts":50,"service":"harvester","state":"running","uptime_s":2152},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":9,"service":"lab-api","state":"running","uptime_s":6503},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":114.4,"restarts":9,"service":"lab-sync","state":"running","uptime_s":6544},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":257.1,"restarts":9,"service":"research","state":"running","uptime_s":6505},{"commit":"efc9857b8379","cpu_pct":1.45,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.3,"restarts":0,"service":"trader","state":"running","uptime_s":193515}],"cron":{"lab_ops":{"at":"2026-10-24T16:06:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T16:05:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-24T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T16:06:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T16:06:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
