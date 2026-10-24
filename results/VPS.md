# VPS · 2026-10-24 20:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 29m · restarts 9 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 6d 4h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 6h 31m · restarts 31 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 6d 4h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 31m · restarts 57 · CPU 2.4% · mem 388 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 6h 31m · restarts 9 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 6h 32m · restarts 9 · CPU 0.0% · mem 125 MiB of 256 MiB (49%)
- **research** running · up 6h 31m · restarts 9 · CPU 0.1% · mem 331 MiB of 6144 MiB (5%)
- **trader** running (healthy) · up 2d 10h · restarts 0 · CPU 1.7% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.3 of 95.8 GB used

## Checkout
- main @ 5fd8ee6 (code c94e2b4) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-24 20:49 UTC (0m ago) · HEAD last moved 10-24 20:38 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer c94e2b4 · dashboard c94e2b4 · lab-api c94e2b4 · lab-sync c94e2b4 · research c94e2b4 · trader efc9857 · main's code c94e2b4

## Cron
- lab_ops: last 10-24 20:49 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-24 20:50 UTC (0m ago), exit 0, 2.8 s
- trader_autodeploy: last 10-24 20:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 20:49 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 20:49 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T20:50:05+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"c94e2b4","commit":"5fd8ee6","head_moved":"2026-10-24T20:38:01+00:00","last_fetch":"2026-10-24T20:49:38+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c94e2b4","dashboard":"c94e2b4","lab-api":"c94e2b4","lab-sync":"c94e2b4","research":"c94e2b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.5,"restarts":9,"service":"analyzer","state":"running","uptime_s":23356},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":534281},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":31,"service":"dashboard","state":"running","uptime_s":23493},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.1,"restarts":0,"service":"db","state":"running","uptime_s":534281},{"commit":null,"cpu_pct":2.43,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":387.7,"restarts":57,"service":"harvester","state":"running","uptime_s":1888},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":9,"service":"lab-api","state":"running","uptime_s":23485},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":125.3,"restarts":9,"service":"lab-sync","state":"running","uptime_s":23526},{"commit":null,"cpu_pct":0.07,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":331.2,"restarts":9,"service":"research","state":"running","uptime_s":23487},{"commit":"efc9857b8379","cpu_pct":1.67,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.2,"restarts":0,"service":"trader","state":"running","uptime_s":210497}],"cron":{"lab_ops":{"at":"2026-10-24T20:49:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-24T20:50:04+00:00","exit":0,"seconds":2.8},"trader_autodeploy":{"at":"2026-10-24T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T20:49:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T20:49:36+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
