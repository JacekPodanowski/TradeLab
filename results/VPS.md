# VPS · 2026-10-24 01:58 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 42m · restarts 6 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 43m · restarts 28 · CPU 0.4% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 9h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 13m · restarts 27 · CPU 2.5% · mem 409 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 43m · restarts 6 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 43m · restarts 6 · CPU 0.0% · mem 112 MiB of 256 MiB (44%)
- **research** running · up 43m · restarts 6 · CPU 0.0% · mem 240 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 1d 15h · restarts 0 · CPU 0.9% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.4 of 95.8 GB used

## Checkout
- main @ 5e6fcb5 (code 8174b23) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-24 01:57 UTC (0m ago) · HEAD last moved 10-24 01:45 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 8174b23 · dashboard 8174b23 · lab-api 8174b23 · lab-sync 8174b23 · research 8174b23 · trader efc9857 · main's code 8174b23

## Cron
- lab_ops: last 10-24 01:57 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 01:55 UTC (3m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-24 01:07 UTC (51m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 01:57 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 01:57 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T01:58:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8174b23","commit":"5e6fcb5","head_moved":"2026-10-24T01:45:51+00:00","last_fetch":"2026-10-24T01:57:24+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8174b23","dashboard":"8174b23","lab-api":"8174b23","lab-sync":"8174b23","research":"8174b23","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":6,"service":"analyzer","state":"running","uptime_s":2531},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":466360},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.8,"restarts":28,"service":"dashboard","state":"running","uptime_s":2588},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.0,"restarts":0,"service":"db","state":"running","uptime_s":466360},{"commit":null,"cpu_pct":2.48,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":409.2,"restarts":27,"service":"harvester","state":"running","uptime_s":830},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.3,"restarts":6,"service":"lab-api","state":"running","uptime_s":2585},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":112.0,"restarts":6,"service":"lab-sync","state":"running","uptime_s":2631},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":240.2,"restarts":6,"service":"research","state":"running","uptime_s":2614},{"commit":"efc9857b8379","cpu_pct":0.88,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.2,"restarts":0,"service":"trader","state":"running","uptime_s":142576}],"cron":{"lab_ops":{"at":"2026-10-24T01:57:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T01:55:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-24T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T01:57:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T01:57:22+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
