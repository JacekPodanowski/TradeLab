# VPS · 2026-10-24 00:43 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 22m · restarts 5 · CPU 0.0% · mem 158 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 5d 8h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 10h 25m · restarts 27 · CPU 49.9% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 8h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 2h 22m · restarts 25 · CPU 3.0% · mem 449 MiB of 1024 MiB (44%)
- **lab-api** running (healthy) · up 10h 25m · restarts 5 · CPU 42.4% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 10h 25m · restarts 5 · CPU 0.0% · mem 123 MiB of 256 MiB (48%)
- **research** running · up 10h 25m · restarts 5 · CPU 0.1% · mem 352 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 1d 14h · restarts 0 · CPU 0.9% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ d4abade (code cd6072c) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-24 00:42 UTC (0m ago) · HEAD last moved 10-24 00:32 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer cd6072c · dashboard cd6072c · lab-api cd6072c · lab-sync cd6072c · research cd6072c · trader efc9857 · main's code cd6072c

## Cron
- lab_ops: last 10-24 00:42 UTC (0m ago), exit 0, 0.7 s
- lab_watchdog: last 10-24 00:40 UTC (2m ago), exit 0, 2.4 s
- trader_autodeploy: last 10-24 00:07 UTC (35m ago), exit 0, 3.7 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 00:42 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 00:42 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T00:43:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"cd6072c","commit":"d4abade","head_moved":"2026-10-24T00:32:14+00:00","last_fetch":"2026-10-24T00:42:42+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"cd6072c","dashboard":"cd6072c","lab-api":"cd6072c","lab-sync":"cd6072c","research":"cd6072c","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":158.1,"restarts":5,"service":"analyzer","state":"running","uptime_s":37322},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":461858},{"commit":null,"cpu_pct":49.88,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.5,"restarts":27,"service":"dashboard","state":"running","uptime_s":37528},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.3,"restarts":0,"service":"db","state":"running","uptime_s":461858},{"commit":null,"cpu_pct":3.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":449.2,"restarts":25,"service":"harvester","state":"running","uptime_s":8562},{"commit":null,"cpu_pct":42.4,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":5,"service":"lab-api","state":"running","uptime_s":37527},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":123.2,"restarts":5,"service":"lab-sync","state":"running","uptime_s":37533},{"commit":null,"cpu_pct":0.07,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":351.8,"restarts":5,"service":"research","state":"running","uptime_s":37522},{"commit":"efc9857b8379","cpu_pct":0.87,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.2,"restarts":0,"service":"trader","state":"running","uptime_s":138074}],"cron":{"lab_ops":{"at":"2026-10-24T00:42:03+00:00","exit":0,"seconds":0.7},"lab_watchdog":{"at":"2026-10-24T00:40:03+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-10-24T00:07:04+00:00","exit":0,"seconds":3.7}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T00:42:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T00:42:37+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
