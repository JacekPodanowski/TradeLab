# VPS · 2026-10-24 00:32 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 11m · restarts 5 · CPU 0.0% · mem 158 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 5d 8h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 10h 14m · restarts 27 · CPU 0.2% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 8h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 2h 11m · restarts 25 · CPU 1.8% · mem 449 MiB of 1024 MiB (44%)
- **lab-api** running (healthy) · up 10h 14m · restarts 5 · CPU 0.3% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 10h 14m · restarts 5 · CPU 0.0% · mem 119 MiB of 256 MiB (47%)
- **research** running · up 10h 14m · restarts 5 · CPU 9.4% · mem 350 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 1d 14h · restarts 0 · CPU 0.9% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ 0711d8e (code cd6072c) · behind main 0 (as of the last fetch) · 11 changed tracked file(s)
- last fetch 10-24 00:31 UTC (0m ago) · HEAD last moved 10-24 00:16 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer cd6072c · dashboard cd6072c · lab-api cd6072c · lab-sync cd6072c · research cd6072c · trader efc9857 · main's code cd6072c

## Cron
- lab_ops: last 10-24 00:31 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 00:30 UTC (2m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-24 00:07 UTC (24m ago), exit 0, 3.7 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 00:31 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 00:32 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T00:32:03+00:00","checkout":{"behind":0,"branch":"main","changed":11,"code_commit":"cd6072c","commit":"0711d8e","head_moved":"2026-10-24T00:16:30+00:00","last_fetch":"2026-10-24T00:31:09+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"cd6072c","dashboard":"cd6072c","lab-api":"cd6072c","lab-sync":"cd6072c","research":"cd6072c","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":158.1,"restarts":5,"service":"analyzer","state":"running","uptime_s":36664},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":461200},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.5,"restarts":27,"service":"dashboard","state":"running","uptime_s":36870},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.3,"restarts":0,"service":"db","state":"running","uptime_s":461200},{"commit":null,"cpu_pct":1.82,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":449.1,"restarts":25,"service":"harvester","state":"running","uptime_s":7903},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":5,"service":"lab-api","state":"running","uptime_s":36868},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":119.4,"restarts":5,"service":"lab-sync","state":"running","uptime_s":36874},{"commit":null,"cpu_pct":9.36,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":349.9,"restarts":5,"service":"research","state":"running","uptime_s":36864},{"commit":"efc9857b8379","cpu_pct":0.86,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.2,"restarts":0,"service":"trader","state":"running","uptime_s":137415}],"cron":{"lab_ops":{"at":"2026-10-24T00:31:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T00:30:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-24T00:07:04+00:00","exit":0,"seconds":3.7}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T00:32:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T00:31:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
