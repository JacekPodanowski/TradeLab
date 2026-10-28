# VPS · 2026-10-28 10:16 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 50m · restarts 13 · CPU 0.0% · mem 13 MiB of 3008 MiB (0%)
- **autoheal** running (healthy) · up 9d 17h · restarts 0 · CPU 0.0% · mem 2 MiB of 64 MiB (2%)
- **dashboard** running (healthy) · up 53m · restarts 48 · CPU 0.4% · mem 29 MiB of 256 MiB (11%)
- **db** running (healthy) · up 9d 17h · restarts 0 · CPU 0.0% · mem 31 MiB of 128 MiB (24%)
- **harvester** running · up 16m · restarts 2 · CPU 0.0% · mem 14 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 54m · restarts 13 · CPU 0.6% · mem 28 MiB of 192 MiB (15%)
- **lab-sync** running · up 54m · restarts 13 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 51m · restarts 13 · CPU 105.4% · mem 1787 MiB of 4096 MiB (44%)
- **trader** running (healthy) · up 1d 20h · restarts 0 · CPU 8.1% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 36.5 of 95.8 GB used

## Checkout
- main @ af55e38 (code 83dcee9) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-28 10:15 UTC (0m ago) · HEAD last moved 10-28 10:11 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 83dcee9 · dashboard 83dcee9 · lab-api 83dcee9 · lab-sync 83dcee9 · research 83dcee9 · trader efc9857 · main's code 83dcee9

## Cron
- lab_ops: last 10-28 10:15 UTC (1m ago), exit 0, 0.4 s
- lab_watchdog: last 10-28 10:15 UTC (1m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-28 10:07 UTC (9m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 10:15 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 84b4b781f7dd · Lab 84b4b781f7dd · the same

## Research
- ON (default: default on) · queue 296 task(s), about 0.1 h · status 10-28 10:15 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T10:16:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"83dcee9","commit":"af55e38","head_moved":"2026-10-28T10:11:21+00:00","last_fetch":"2026-10-28T10:15:34+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"83dcee9","dashboard":"83dcee9","lab-api":"83dcee9","lab-sync":"83dcee9","research":"83dcee9","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":13.4,"restarts":13,"service":"analyzer","state":"running","uptime_s":3001},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":841840},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":28.9,"restarts":48,"service":"dashboard","state":"running","uptime_s":3231},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.0,"restarts":0,"service":"db","state":"running","uptime_s":841840},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":14.4,"restarts":2,"service":"harvester","state":"running","uptime_s":1000},{"commit":null,"cpu_pct":0.57,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":27.9,"restarts":13,"service":"lab-api","state":"running","uptime_s":3281},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.4,"restarts":13,"service":"lab-sync","state":"running","uptime_s":3278},{"commit":null,"cpu_pct":105.43,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1786.9,"restarts":13,"service":"research","state":"running","uptime_s":3108},{"commit":"efc9857b8379","cpu_pct":8.11,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.0,"restarts":0,"service":"trader","state":"running","uptime_s":161306}],"cron":{"lab_ops":{"at":"2026-10-28T10:15:01+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-10-28T10:15:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-28T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":36.5},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":296,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T10:15:35+00:00"},"trader":{"broker_connected":true,"bundle_applied":"84b4b781f7dd","bundle_pending":null,"lab_bundle":"84b4b781f7dd","last_ok":"2026-10-28T10:15:32+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
