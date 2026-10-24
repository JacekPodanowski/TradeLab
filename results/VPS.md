# VPS · 2026-10-24 23:22 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9h 1m · restarts 9 · CPU 0.0% · mem 161 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 6d 6h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9h 3m · restarts 31 · CPU 0.5% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 6d 6h · restarts 0 · CPU 3.8% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 19m · restarts 61 · CPU 0.0% · mem 16 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 9h 3m · restarts 9 · CPU 1.2% · mem 68 MiB of 256 MiB (26%)
- **lab-sync** running · up 9h 4m · restarts 9 · CPU 51.8% · mem 135 MiB of 256 MiB (53%)
- **research** running · up 9h 3m · restarts 9 · CPU 112.7% · mem 653 MiB of 6144 MiB (11%)
- **trader** running (healthy) · up 2d 13h · restarts 0 · CPU 0.6% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.3 of 95.8 GB used

## Checkout
- main @ 8f8b6cf (code c94e2b4) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-24 23:22 UTC (-1m ago) · HEAD last moved 10-24 23:16 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer c94e2b4 · dashboard c94e2b4 · lab-api c94e2b4 · lab-sync c94e2b4 · research c94e2b4 · trader efc9857 · main's code c94e2b4

## Cron
- lab_ops: last 10-24 23:21 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-24 23:20 UTC (1m ago), exit 0, 5.0 s
- trader_autodeploy: last 10-24 23:07 UTC (15m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 23:21 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 23:21 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T23:22:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"c94e2b4","commit":"8f8b6cf","head_moved":"2026-10-24T23:16:45+00:00","last_fetch":"2026-10-24T23:22:06+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c94e2b4","dashboard":"c94e2b4","lab-api":"c94e2b4","lab-sync":"c94e2b4","research":"c94e2b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":161.1,"restarts":9,"service":"analyzer","state":"running","uptime_s":32475},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":543400},{"commit":null,"cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":31,"service":"dashboard","state":"running","uptime_s":32612},{"commit":null,"cpu_pct":3.75,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.2,"restarts":0,"service":"db","state":"running","uptime_s":543400},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":15.6,"restarts":61,"service":"harvester","state":"running","uptime_s":1151},{"commit":null,"cpu_pct":1.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.5,"restarts":9,"service":"lab-api","state":"running","uptime_s":32604},{"commit":null,"cpu_pct":51.79,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":134.6,"restarts":9,"service":"lab-sync","state":"running","uptime_s":32644},{"commit":null,"cpu_pct":112.7,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":653.4,"restarts":9,"service":"research","state":"running","uptime_s":32606},{"commit":"efc9857b8379","cpu_pct":0.57,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.1,"restarts":0,"service":"trader","state":"running","uptime_s":219616}],"cron":{"lab_ops":{"at":"2026-10-24T23:21:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-24T23:20:06+00:00","exit":0,"seconds":5.0},"trader_autodeploy":{"at":"2026-10-24T23:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T23:21:34+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T23:21:58+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
