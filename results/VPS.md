# VPS · 2026-10-23 16:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 56m · restarts 5 · CPU 0.0% · mem 75 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 4d 23h · restarts 0 · CPU 0.0% · mem 2 MiB of 64 MiB (2%)
- **dashboard** running (healthy) · up 1h 59m · restarts 27 · CPU 0.3% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 4d 23h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 1h 27m · restarts 22 · CPU 2.3% · mem 380 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 1h 59m · restarts 5 · CPU 0.6% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 59m · restarts 5 · CPU 0.0% · mem 98 MiB of 256 MiB (38%)
- **research** running · up 1h 59m · restarts 5 · CPU 0.0% · mem 210 MiB of 6144 MiB (3%)
- **trader** running (healthy) · up 1d 5h · restarts 0 · CPU 9.3% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ b7b73c2 (code cd6072c) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-23 16:16 UTC (0m ago) · HEAD last moved 10-23 16:08 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer cd6072c · dashboard cd6072c · lab-api cd6072c · lab-sync cd6072c · research cd6072c · trader efc9857 · main's code cd6072c

## Cron
- lab_ops: last 10-23 16:16 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 16:15 UTC (2m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-23 16:07 UTC (10m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 16:16 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 16:17 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T16:17:08+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"cd6072c","commit":"b7b73c2","head_moved":"2026-10-23T16:08:05+00:00","last_fetch":"2026-10-23T16:16:29+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"cd6072c","dashboard":"cd6072c","lab-api":"cd6072c","lab-sync":"cd6072c","research":"cd6072c","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":75.3,"restarts":5,"service":"analyzer","state":"running","uptime_s":6969},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":431505},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":27,"service":"dashboard","state":"running","uptime_s":7175},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.6,"restarts":0,"service":"db","state":"running","uptime_s":431505},{"commit":null,"cpu_pct":2.3,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":379.9,"restarts":22,"service":"harvester","state":"running","uptime_s":5228},{"commit":null,"cpu_pct":0.58,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":5,"service":"lab-api","state":"running","uptime_s":7173},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":97.8,"restarts":5,"service":"lab-sync","state":"running","uptime_s":7179},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":210.0,"restarts":5,"service":"research","state":"running","uptime_s":7169},{"commit":"efc9857b8379","cpu_pct":9.26,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.0,"restarts":0,"service":"trader","state":"running","uptime_s":107720}],"cron":{"lab_ops":{"at":"2026-10-23T16:16:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T16:15:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-23T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T16:17:08+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T16:16:27+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
